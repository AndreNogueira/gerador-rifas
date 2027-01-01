import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoAgenda, PedidoCartaz } from "./api";
import { CHAVE_LIGACAO_PRECARIO } from "./Cartaz";
import { MAX_ORIGINAL_MB } from "./foto";
import { ProvedorI18n } from "./i18n";
import { MAX_ORIGINAL_MB as MAX_NO_EDITOR } from "./imagem";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const rascunho = {
  titulo: "Festa",
  desenho: "quermesse",
  formato: "A4",
  programa: [],
  linhas: [],
  cores: ["", "", ""],
  link: "",
  link_legenda: "",
};
const previas = () => servidor.pedidos.filter((p) => p.url === "/api/cartaz/previa.png");
const ultimo = () => previas().at(-1)?.corpo as PedidoCartaz;

function montar() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
  window.history.pushState({}, "", "/cartaz");
});

describe("o cartaz da festa", () => {
  it("abre sem programa nem linhas, e mostra logo a pré-visualização", async () => {
    montar();
    expect(await screen.findByTestId("cartaz-previa")).toBeInTheDocument();
    const p = ultimo();
    expect(p.programa).toHaveLength(0);
    expect(p.linhas).toHaveLength(0);
    await waitFor(() => expect(document.title).toContain("Cartaz da festa")); // vem de outro pedido (/api/titulos)
  });

  it("escrever o título, acrescentar uma linha do programa e uma linha livre vai no pedido", async () => {
    montar();
    const u = userEvent.setup();
    await screen.findByTestId("cartaz-previa");
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa de Verão");
    await u.click(screen.getByTestId("cartaz-mais-item"));
    await u.type(screen.getByTestId("cartaz-programa-0-hora"), "21h");
    await u.type(screen.getByTestId("cartaz-programa-0-atividade"), "Jantar");
    await u.click(screen.getByTestId("cartaz-mais-linha"));
    await u.type(screen.getByTestId("cartaz-linha-0-texto"), "Entrada livre");
    await waitFor(() =>
      expect(ultimo()).toMatchObject({
        titulo: "Festa de Verão",
        programa: [{ hora: "21h", atividade: "Jantar" }],
        linhas: ["Entrada livre"],
      }),
    );
  });

  it("remover uma linha do programa tira-a do pedido", async () => {
    montar();
    const u = userEvent.setup();
    await screen.findByTestId("cartaz-previa");
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa"); // sem título não se pede o desenho
    await u.click(screen.getByTestId("cartaz-mais-item"));
    await u.type(screen.getByTestId("cartaz-programa-0-atividade"), "Abertura");
    await waitFor(() => expect(ultimo().programa).toHaveLength(1));
    await u.click(screen.getByTestId("cartaz-programa-0-remover"));
    await waitFor(() => expect(ultimo().programa).toHaveLength(0));
  });

  it("sem uma ligação partilhada do preçário, o atalho não aparece; com ela, usa-a no campo da ligação", async () => {
    localStorage.setItem(CHAVE_LIGACAO_PRECARIO, "https://exemplo.pt/precario?p=abc");
    montar();
    await screen.findByTestId("cartaz-previa");
    const u = userEvent.setup();
    await u.click(screen.getByTestId("cartaz-usar-precario"));
    await waitFor(() => expect(ultimo().link).toBe("https://exemplo.pt/precario?p=abc"));
    expect(screen.getByTestId("cartaz-link-legenda")).toBeInTheDocument();
  });

  it("um cartaz que o servidor recusa mostra o aviso e desliga o PDF e o PNG", async () => {
    servidor.cartazErro = "«नमस्ते» não é um texto válido para o cartaz";
    montar();
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("cartaz-titulo"), "x");
    expect(await screen.findByTestId("cartaz-erro")).toHaveTextContent("नमस्ते");
    expect(screen.getByTestId("cartaz-pdf")).toBeDisabled();
    expect(screen.getByTestId("cartaz-png")).toBeDisabled();
  });

  it("sem título, pede-o junto ao campo sem ir ao servidor; escrito, tudo volta a funcionar", async () => {
    montar();
    const u = userEvent.setup();
    await screen.findByTestId("cartaz-previa");
    await u.type(screen.getByTestId("cartaz-local"), "Largo");
    expect(screen.getByTestId("cartaz-falta-titulo")).toHaveTextContent("Escreva o título do cartaz.");
    expect(screen.getByTestId("cartaz-titulo")).toHaveAccessibleDescription("Escreva o título do cartaz.");
    expect(screen.getByTestId("cartaz-erro")).toHaveTextContent("Escreva o título do cartaz.");
    expect(screen.getByTestId("cartaz-pdf")).toBeDisabled();
    await new Promise((r) => setTimeout(r, 500));
    expect(previas().some((p) => (p.corpo as PedidoCartaz).local !== "")).toBe(false);
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa");
    expect(screen.queryByTestId("cartaz-falta-titulo")).toBeNull();
    expect(screen.queryByTestId("cartaz-erro")).toBeNull();
    expect(screen.getByTestId("cartaz-pdf")).toBeEnabled();
    await waitFor(() => expect(ultimo()).toMatchObject({ titulo: "Festa", local: "Largo" }));
  });

  it("o formato vai no pedido e o PDF descarrega-se", async () => {
    montar();
    const u = userEvent.setup();
    await screen.findByTestId("cartaz-previa");
    await u.selectOptions(screen.getByTestId("cartaz-formato"), "A3");
    await waitFor(() => expect(ultimo()).toMatchObject({ formato: "A3" }));
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa");
    await u.click(screen.getByTestId("cartaz-pdf"));
    await waitFor(() => expect(servidor.pedidos.some((p) => p.url === "/api/cartaz/pdf")).toBe(true));
  });

  it("com tudo por escrever avisa que sai o exemplo, no PDF e na imagem; com um texto não avisa", async () => {
    montar();
    const u = userEvent.setup();
    const pediu = (qual: string) => servidor.pedidos.filter((p) => p.url === `/api/cartaz/${qual}`).length;
    expect(await screen.findByTestId("cartaz-exemplo-nota")).toHaveTextContent("Texto de exemplo");
    await u.click(screen.getByTestId("cartaz-mais-item")); // uma linha vazia não conta como escrita
    await u.click(screen.getByTestId("cartaz-pdf"));
    expect(screen.getByTestId("dialogo-texto")).toHaveTextContent(
      "Ainda não escreveu os dados da sua festa.",
    );
    await u.click(screen.getByTestId("dialogo-cancelar"));
    expect(pediu("pdf")).toBe(0);
    await u.click(screen.getByTestId("cartaz-png"));
    await u.click(screen.getByTestId("dialogo-ok"));
    await waitFor(() => expect(pediu("png")).toBe(1));
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa");
    expect(screen.queryByTestId("cartaz-exemplo-nota")).toBeNull();
    await u.click(screen.getByTestId("cartaz-pdf"));
    await waitFor(() => expect(pediu("pdf")).toBe(1));
  });

  it("a imagem de fundo escolhida vai no pedido, tira-se e nunca fica no rascunho", async () => {
    const png = new File([new Uint8Array([137, 80, 78, 71])], "f.png", { type: "image/png" });
    vi.stubGlobal("createImageBitmap", async () => ({ width: 1200, height: 1600, close: () => undefined }));
    vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue({
      drawImage: () => undefined,
    } as never);
    vi.spyOn(HTMLCanvasElement.prototype, "toDataURL").mockReturnValue("data:image/png;base64,FFFF");
    montar();
    await screen.findByTestId("cartaz-previa");
    await userEvent.upload(screen.getByTestId("cartaz-fundo"), png);
    expect(await screen.findByTestId("cartaz-fundo-mini")).toBeInTheDocument();
    await waitFor(() => expect(ultimo().fundo).toBe("data:image/png;base64,FFFF"));
    expect(localStorage.getItem("rifas.cartaz") ?? "").not.toContain("FFFF");
    await userEvent.click(screen.getByTestId("cartaz-fundo-tirar"));
    await waitFor(() => expect(ultimo().fundo).toBe(""));
    vi.unstubAllGlobals();
  });

  it.each([
    ["Cartaz", "/cartaz", "cartaz-fundo", MAX_ORIGINAL_MB],
    ["Editor", "/editor", "editor-ficheiro", MAX_NO_EDITOR],
  ])("%s: a imagem recusada diz o limite que a recusou (#484)", async (_, pagina, campo, mb) => {
    window.history.pushState({}, "", pagina);
    vi.stubGlobal("createImageBitmap", async () => ({ width: 10, height: 10, close: () => undefined }));
    vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue({
      drawImage: () => undefined,
    } as never);
    vi.spyOn(HTMLCanvasElement.prototype, "toDataURL").mockReturnValue("data:image/png;base64,FFFF");
    const ficheiro = (bytes: number) => {
      const f = new File(["x"], "f.png", { type: "image/png" });
      Object.defineProperty(f, "size", { value: bytes });
      return f;
    };
    montar();
    await userEvent.upload(await screen.findByTestId(campo), ficheiro(mb * 1024 * 1024 + 1));
    expect(await screen.findByText(new RegExp(`${mb} MB`))).toBeInTheDocument();
    expect(document.querySelector('[src$="FFFF"], [href$="FFFF"]')).toBeNull();
    await userEvent.upload(screen.getByTestId(campo), ficheiro(mb * 1024 * 1024)); // no limite ainda entra
    await waitFor(() => expect(document.querySelector('[src$="FFFF"], [href$="FFFF"]')).not.toBeNull());
    vi.unstubAllGlobals();
  });

  it("«Recomeçar» limpa o rascunho", async () => {
    montar();
    const u = userEvent.setup();
    await screen.findByTestId("cartaz-previa");
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa de Verão");
    await waitFor(() => expect(ultimo().titulo).toBe("Festa de Verão"));
    await u.click(screen.getByTestId("cartaz-recomecar"));
    expect(screen.getByTestId("dialogo-texto")).toHaveTextContent("apaga tudo");
    await u.click(screen.getByTestId("dialogo-cancelar"));
    expect(screen.getByTestId("cartaz-titulo")).toHaveValue("Festa de Verão");
    await u.click(screen.getByTestId("cartaz-recomecar"));
    await u.click(screen.getByTestId("dialogo-ok"));
    await waitFor(() => expect(ultimo().titulo).toBe(""));
    await u.click(screen.getByTestId("cartaz-recomecar")); // nada a perder: não pergunta
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
  });
});

describe("imagem para o telemóvel e agenda (#517)", () => {
  const pedido = (url: string) =>
    servidor.pedidos.find((p) => p.url === url)?.corpo as PedidoAgenda | undefined;

  it("os dois botões pedem a imagem quadrada e a vertical", async () => {
    montar();
    const u = userEvent.setup();
    await screen.findByTestId("cartaz-previa");
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa");
    await u.click(screen.getByTestId("cartaz-quadrada"));
    await u.click(screen.getByTestId("cartaz-vertical"));
    await waitFor(() => expect(pedido("/api/cartaz/png?forma=vertical")).toBeDefined());
    expect(pedido("/api/cartaz/png?forma=quadrada")).toMatchObject({ titulo: "Festa" });
  });

  it("sem dia, o botão da agenda diz o que falta e leva o foco ao campo, sem ir ao servidor", async () => {
    montar();
    const u = userEvent.setup();
    await screen.findByTestId("cartaz-previa");
    await u.click(screen.getByTestId("cartaz-agenda"));
    expect(screen.getByTestId("cartaz-agenda-falta")).toHaveTextContent("Escreva o título do cartaz.");
    await u.type(screen.getByTestId("cartaz-titulo"), "Festa");
    await u.click(screen.getByTestId("cartaz-agenda"));
    expect(screen.getByTestId("cartaz-agenda-falta")).toHaveTextContent("Falta o dia da festa");
    expect(screen.getByTestId("cartaz-data")).toHaveFocus();
    expect(pedido("/api/cartaz/agenda.ics")).toBeUndefined();
  });

  it("com o dia e as horas, pede o .ics com o fuso desse dia e sem as imagens", async () => {
    const antes = process.env.TZ;
    process.env.TZ = "Europe/Lisbon";
    try {
      localStorage.setItem("rifas.cartaz", JSON.stringify({ ...rascunho, data: "2027-07-10" }));
      montar();
      const u = userEvent.setup();
      await screen.findByTestId("cartaz-previa");
      fireEvent.change(screen.getByTestId("cartaz-hora-fim"), { target: { value: "02:00" } });
      await u.click(screen.getByTestId("cartaz-agenda"));
      expect(screen.getByTestId("cartaz-agenda-falta")).toHaveTextContent("Escreva a hora de início");
      fireEvent.change(screen.getByTestId("cartaz-hora-inicio"), { target: { value: "19:00" } });
      await u.click(screen.getByTestId("cartaz-agenda"));
      await waitFor(() => expect(pedido("/api/cartaz/agenda.ics")).toBeDefined());
      expect(pedido("/api/cartaz/agenda.ics")).toMatchObject({
        data: "2027-07-10",
        hora_inicio: "19:00",
        hora_fim: "02:00",
        desvio_inicio: 60,
        desvio_fim: 60,
      });
      expect(pedido("/api/cartaz/agenda.ics")?.logotipo).toBe("");
      expect(screen.queryByTestId("cartaz-agenda-falta")).not.toBeInTheDocument();
    } finally {
      process.env.TZ = antes;
    }
  });
});
