import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { AdminChaves } from "./AdminChaves";
import type { ChaveApi, PedidoChaveApi } from "./admin-api";

// o diálogo verdadeiro precisa dos provedores da aplicação: aqui só interessa o que se responde
const confirmar = vi.fn(async () => true);
vi.mock("./dialogos", () => ({ useDialogos: () => ({ confirmar }) }));

let chaves: ChaveApi[];
let pedidos: PedidoChaveApi[];
/** Se definido, as respostas de «aprovar» esperam por esta promessa (um servidor lento). */
let espera: Promise<void> | null;
/** Um pedido feito antes de haver código de levantamento: aprovar devolve a chave. */
let pedidoAntigo: boolean;
let chamadas: { metodo: string; url: string; corpo?: string }[];

function json(corpo: unknown, estado = 200) {
  return Promise.resolve(new Response(estado === 204 ? null : JSON.stringify(corpo), { status: estado }));
}

beforeEach(() => {
  chamadas = [];
  espera = null;
  pedidoAntigo = false;
  chaves = [
    {
      id: "k1",
      nome: "Associação Flores",
      prefixo: "rifas_ab12",
      criada: 1_800_000_000,
      ativa: true,
      quota_dia: 5000,
      usados_hoje: 120,
      lotes_hoje: 2,
    },
  ];
  pedidos = [{ id: "p1", nome: "Gráfica Lusitana", criado: 1_800_100_000 }];
  vi.stubGlobal(
    "fetch",
    vi.fn(async (entrada: RequestInfo | URL, init?: RequestInit) => {
      const url = String(entrada);
      const metodo = init?.method ?? "GET";
      chamadas.push({ metodo, url, corpo: init?.body as string | undefined });
      if (espera && metodo === "POST") await espera;
      if (url === "/api/admin/chaves" && metodo === "GET") return json(chaves);
      if (url === "/api/admin/chaves" && metodo === "POST") {
        const { nome, quota_dia } = JSON.parse(init?.body as string) as { nome: string; quota_dia: number };
        const nova: ChaveApi = {
          id: "k2",
          nome,
          prefixo: "rifas_novaX",
          criada: 1_800_200_000,
          ativa: true,
          quota_dia,
          usados_hoje: 0,
          lotes_hoje: 0,
        };
        chaves = [...chaves, nova];
        return json({
          id: nova.id,
          nome: nova.nome,
          prefixo: nova.prefixo,
          quota_dia: nova.quota_dia,
          chave: "rifas_novaX_segredo",
        });
      }
      if (url.startsWith("/api/admin/chaves/") && metodo === "DELETE") {
        const id = decodeURIComponent(url.split("/").pop() as string);
        chaves = chaves.filter((c) => c.id !== id);
        return json(null, 204);
      }
      if (url === "/api/admin/pedidos-chave" && metodo === "GET") return json(pedidos);
      if (url.endsWith("/aprovar")) {
        const id = url.split("/").slice(-2)[0] as string;
        const { quota_dia } = JSON.parse(init?.body as string) as { quota_dia: number };
        const pedido = pedidos.find((p) => p.id === id);
        pedidos = pedidos.filter((p) => p.id !== id);
        const comum = { nome: pedido?.nome ?? "", quota_dia };
        return json(
          pedidoAntigo
            ? { ...comum, por_levantar: false, id: "k3", prefixo: "rk_apro", chave: "rk_aprovX_segredo" }
            : { ...comum, por_levantar: true },
        );
      }
      if (url.endsWith("/recusar")) {
        const id = url.split("/").slice(-2)[0] as string;
        pedidos = pedidos.filter((p) => p.id !== id);
        return json(null, 204);
      }
      return json({}, 404);
    }),
  );
});
afterEach(() => vi.unstubAllGlobals());

describe("as chaves da API pública no painel", () => {
  it("mostra as chaves ativas e os pedidos por decidir", async () => {
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    const lista = await screen.findByTestId("admin-chaves-lista");
    expect(lista).toHaveTextContent("Associação Flores");
    expect(lista).toHaveTextContent("120");
    const pedidosLista = screen.getByTestId("admin-chaves-pedidos");
    expect(pedidosLista).toHaveTextContent("Gráfica Lusitana");
  });

  it("criar uma chave à mão mostra-a uma vez e atualiza a lista", async () => {
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    await screen.findByTestId("admin-chaves-lista");
    const form = screen.getByTestId("admin-chaves-criar");
    await userEvent.type(within(form).getByLabelText(/Nome/), "Clube Desportivo");
    await userEvent.click(within(form).getByRole("button", { name: "Criar" }));
    const nova = await screen.findByTestId("admin-chaves-nova");
    expect(nova).toHaveTextContent("Clube Desportivo");
    expect(nova).toHaveTextContent("rifas_novaX_segredo");
    await waitFor(() =>
      expect(screen.getByTestId("admin-chaves-lista")).toHaveTextContent("Clube Desportivo"),
    );
    expect(
      chamadas.some(
        (c) => c.metodo === "POST" && c.url === "/api/admin/chaves" && c.corpo?.includes("Clube Desportivo"),
      ),
    ).toBe(true);
  });

  it("revogar uma chave tira-a da lista", async () => {
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    await userEvent.click(await screen.findByTestId("admin-chaves-revogar-k1"));
    await waitFor(() => expect(screen.queryByText("Associação Flores")).toBeNull());
    expect(screen.queryByTestId("admin-chaves-lista")).toBeNull();
    expect(chamadas.some((c) => c.metodo === "DELETE" && c.url === "/api/admin/chaves/k1")).toBe(true);
  });

  it("um duplo clique em «Criar» só cria uma chave", async () => {
    let responder = () => {};
    espera = new Promise((r) => {
      responder = r;
    });
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    const form = screen.getByTestId("admin-chaves-criar");
    await userEvent.type(within(form).getByLabelText(/Nome/), "Clube Desportivo");
    const criar = within(form).getByRole("button", { name: "Criar" });
    await userEvent.dblClick(criar);
    expect(criar).toHaveAttribute("aria-disabled", "true");
    responder();
    await screen.findByTestId("admin-chaves-nova");
    expect(chamadas.filter((c) => c.metodo === "POST")).toHaveLength(1);
  });

  it("revogar pede confirmação e sem ela não apaga nada", async () => {
    confirmar.mockResolvedValueOnce(false);
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    await userEvent.click(await screen.findByTestId("admin-chaves-revogar-k1"));
    expect(confirmar).toHaveBeenCalledWith(expect.stringContaining("Associação Flores"), "Revogar");
    expect(chamadas.some((c) => c.metodo === "DELETE")).toBe(false);
  });

  it("aprovar um pedido não mostra nenhuma chave: diz que quem pediu a levanta", async () => {
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    await userEvent.click(await screen.findByTestId("admin-chaves-aprovar-p1"));
    const aviso = await screen.findByTestId("admin-chaves-aprovado");
    expect(aviso).toHaveTextContent("Gráfica Lusitana");
    expect(aviso).toHaveTextContent("levanta a chave");
    expect(screen.queryByTestId("admin-chaves-nova")).toBeNull();
    await waitFor(() => expect(screen.queryByTestId("admin-chaves-pedidos")).toBeNull());
    expect(chamadas.some((c) => c.metodo === "POST" && c.url === "/api/admin/pedidos-chave/p1/aprovar")).toBe(
      true,
    );
  });

  it("aprovar um pedido antigo, sem código de levantamento, mostra a chave uma vez", async () => {
    pedidoAntigo = true;
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    await userEvent.click(await screen.findByTestId("admin-chaves-aprovar-p1"));
    expect(await screen.findByTestId("admin-chaves-nova")).toHaveTextContent("rk_aprovX_segredo");
    expect(screen.queryByTestId("admin-chaves-aprovado")).toBeNull();
  });

  it("um duplo clique em «Aprovar» só envia uma aprovação", async () => {
    let responder = () => {};
    espera = new Promise((r) => {
      responder = r;
    });
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    await userEvent.dblClick(await screen.findByTestId("admin-chaves-aprovar-p1"));
    expect(screen.getByTestId("admin-chaves-aprovar-p1")).toBeDisabled();
    expect(screen.getByTestId("admin-chaves-recusar-p1")).toBeDisabled();
    responder();
    await waitFor(() => expect(screen.queryByTestId("admin-chaves-pedidos")).toBeNull());
    expect(chamadas.filter((c) => c.url.endsWith("/aprovar"))).toHaveLength(1);
  });

  it("recusar um pedido não cria nenhuma chave", async () => {
    render(<AdminChaves leitura={false} aoSairDaSessao={() => {}} />);
    await screen.findByTestId("admin-chaves-pedidos");
    await userEvent.click(screen.getByTestId("admin-chaves-recusar-p1"));
    await waitFor(() => expect(screen.queryByTestId("admin-chaves-pedidos")).toBeNull());
    expect(screen.queryByTestId("admin-chaves-nova")).toBeNull();
    expect(chamadas.some((c) => c.metodo === "POST" && c.url === "/api/admin/pedidos-chave/p1/recusar")).toBe(
      true,
    );
  });

  it("quem só tem leitura não vê nenhum botão nem formulário", async () => {
    render(<AdminChaves leitura aoSairDaSessao={() => {}} />);
    await screen.findByTestId("admin-chaves-lista");
    expect(screen.queryByTestId("admin-chaves-revogar-k1")).toBeNull();
    expect(screen.queryByTestId("admin-chaves-aprovar-p1")).toBeNull();
    expect(screen.queryByTestId("admin-chaves-recusar-p1")).toBeNull();
    expect(screen.queryByTestId("admin-chaves-criar")).toBeNull();
  });

  it("sem sessão (404) avisa o painel", async () => {
    const sair = vi.fn();
    vi.stubGlobal(
      "fetch",
      vi.fn(() => json({}, 404)),
    );
    render(<AdminChaves leitura={false} aoSairDaSessao={sair} />);
    await waitFor(() => expect(sair).toHaveBeenCalled());
  });
});
