import { act, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoBingo } from "./api";
import { CHAVE_BINGO, cartaoNumero, jaSairam, lerGuardado, sementeDe } from "./bingo";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const pedidos = () => servidor.pedidos.filter((p) => p.url === "/api/bingo/previa.png");
const ultimo = () => pedidos().at(-1)?.corpo as PedidoBingo;

function montar() {
  window.history.pushState({}, "", "/cartoes-de-bingo");
  return render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}
const saidos = () => within(screen.getByTestId("bingo-saidos")).getAllByRole("listitem");

beforeEach(() => {
  localStorage.clear();
  sessionStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
  window.scrollTo = vi.fn() as typeof window.scrollTo;
});
afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

describe("os cartões", () => {
  it("avisa da autorização e não tem nenhum campo de dinheiro", async () => {
    montar();
    expect(await screen.findByTestId("bingo-aviso")).toHaveTextContent("pode precisar de autorização");
    expect(screen.queryByLabelText(/preço|prémio|valor/i)).toBeNull();
  });

  it("o código acompanha o tipo e as palavras, e só muda de cartões a pedido", async () => {
    montar();
    const u = userEvent.setup();
    const campo = (await screen.findByTestId("bingo-codigo")) as HTMLInputElement;
    const antes = campo.value;
    expect(sementeDe("75", 5, [], antes)).not.toBeNull();
    await u.click(screen.getByTestId("bingo-tipo-palavras"));
    await u.type(screen.getByTestId("bingo-palavras"), "Sol\nLua");
    await u.selectOptions(screen.getByTestId("bingo-tamanho"), "3");
    expect(campo.value.slice(0, 6)).toBe(antes.slice(0, 6));
    expect(sementeDe("palavras", 3, ["Sol", "Lua"], campo.value)).not.toBeNull();
    await waitFor(() =>
      expect(ultimo()).toMatchObject({ tipo: "palavras", tamanho: 3, codigo: campo.value }),
    );
    await u.click(screen.getByTestId("bingo-outros"));
    expect(campo.value.slice(0, 6)).not.toBe(antes.slice(0, 6));
  });

  it("uma quantidade que não serve diz os limites e não pede nada ao servidor", async () => {
    montar();
    const u = userEvent.setup();
    const campo = await screen.findByTestId("bingo-quantos");
    await u.clear(campo);
    await u.type(campo, "601");
    expect(screen.getByTestId("bingo-total")).toHaveTextContent("entre 1 e 600");
    expect(screen.getByTestId("bingo-pdf")).toBeDisabled();
    await u.clear(campo);
    await u.type(campo, "31");
    expect(screen.getByTestId("bingo-total")).toHaveTextContent("Cartões: 31 · Páginas: 16");
    await waitFor(() => expect(ultimo()).toMatchObject({ quantos: 31, por_folha: 2 }));
  });

  it("descarregar guarda o código, mesmo sem se mexer em mais nada", async () => {
    montar();
    const codigo = ((await screen.findByTestId("bingo-codigo")) as HTMLInputElement).value;
    expect(localStorage.getItem(CHAVE_BINGO)).toBeNull();
    await userEvent.click(screen.getByTestId("bingo-pdf"));
    await waitFor(() => expect(lerGuardado()?.pedido.codigo).toBe(codigo));
  });
});

describe("o sorteador", () => {
  it("não perde o estado quando a página recarrega, e o que falta sai pela mesma ordem", async () => {
    const pagina = montar();
    const u = userEvent.setup();
    const tirar = await screen.findByTestId("bingo-tirar");
    for (let i = 0; i < 4; i++) await u.click(tirar);
    const antes = saidos().map((x) => x.textContent);
    expect(antes).toHaveLength(4);
    expect(screen.getByTestId("bingo-tipo-90")).toBeDisabled(); // a meio do jogo não se troca de números
    pagina.unmount();
    montar();
    await screen.findByTestId("bingo-tirar");
    expect(saidos().map((x) => x.textContent)).toEqual(antes);
    expect(screen.getByTestId("bingo-ultimo")).toHaveTextContent(antes[3] as string);
    await u.click(screen.getByTestId("bingo-anular"));
    expect(saidos()).toHaveLength(3);
    await u.click(screen.getByTestId("bingo-tirar"));
    expect(saidos().map((x) => x.textContent)).toEqual(antes);
  });

  it("outro separador mostra o mesmo jogo", async () => {
    montar();
    await userEvent.click(await screen.findByTestId("bingo-tirar"));
    const e = lerGuardado();
    localStorage.setItem(CHAVE_BINGO, JSON.stringify({ ...e, jogo: { ...e?.jogo, saidos: 7 } }));
    act(() => void window.dispatchEvent(new StorageEvent("storage", { key: CHAVE_BINGO })));
    expect(saidos()).toHaveLength(7);
  });

  it("«Novo jogo» pergunta antes de apagar e mantém os cartões", async () => {
    montar();
    const u = userEvent.setup();
    await u.click(await screen.findByTestId("bingo-tirar"));
    const codigo = (screen.getByTestId("bingo-codigo") as HTMLInputElement).value;
    await u.click(screen.getByTestId("bingo-novo"));
    expect(saidos()).toHaveLength(1);
    await u.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(screen.queryByTestId("bingo-saidos")).toBeNull());
    expect(screen.getByTestId("bingo-codigo")).toHaveValue(codigo);
    expect(screen.getByTestId("bingo-tipo-90")).toBeEnabled();
  });

  it("diz o número em voz alta, com a letra, só se estiver ligado", async () => {
    const speak = vi.fn();
    vi.stubGlobal("speechSynthesis", { speak, cancel: vi.fn() });
    vi.stubGlobal(
      "SpeechSynthesisUtterance",
      class {
        constructor(public text: string) {}
      },
    );
    montar();
    const u = userEvent.setup();
    await u.click(await screen.findByTestId("bingo-tirar"));
    expect(speak).toHaveBeenCalledTimes(1);
    expect(speak.mock.calls[0]?.[0].text).toMatch(/^[BINGO] \d+$/);
    await u.click(screen.getByTestId("bingo-voz"));
    await u.click(screen.getByTestId("bingo-tirar"));
    expect(speak).toHaveBeenCalledTimes(1);
  });

  it("avisa quando o browser não deixa guardar, e o jogo continua nesta página", async () => {
    montar();
    await screen.findByTestId("bingo-tirar");
    vi.spyOn(Storage.prototype, "setItem").mockImplementation(() => {
      throw new DOMException("cheio", "QuotaExceededError");
    });
    await userEvent.click(screen.getByTestId("bingo-tirar"));
    expect(screen.getByTestId("bingo-por-guardar")).toBeInTheDocument();
    expect(saidos()).toHaveLength(1);
  });

  it("em ecrã inteiro tira, confere e fecha com Esc, sem perder nada", async () => {
    montar();
    const u = userEvent.setup();
    await u.click(await screen.findByTestId("bingo-abrir-palco"));
    const palco = screen.getByTestId("bingo-palco");
    expect(screen.getByTestId("bingo-palco-tirar")).toHaveFocus();
    await u.keyboard("{Enter}");
    await u.keyboard(" ");
    expect(saidos()).toHaveLength(2);
    await u.click(screen.getByTestId("bingo-palco-conferir"));
    expect(within(palco).getByTestId("bingo-conferir-n")).toBeInTheDocument();
    await u.keyboard("{Escape}");
    expect(screen.queryByTestId("bingo-palco")).toBeNull();
    expect(saidos()).toHaveLength(2);
    expect(screen.getByTestId("bingo-abrir-palco")).toHaveFocus();
  });
});

describe("conferir um cartão", () => {
  it("mostra o cartão impresso com esse número, o que já saiu e se está completo", async () => {
    montar();
    const u = userEvent.setup();
    await u.click(await screen.findByTestId("bingo-tirar"));
    await u.type(screen.getByTestId("bingo-conferir-n"), "12");
    const { pedido, jogo } = lerGuardado() as NonNullable<ReturnType<typeof lerGuardado>>;
    const cartao = cartaoNumero("75", 5, 0, sementeDe("75", 5, [], pedido.codigo) as string, 12)?.flat();
    const celas = within(screen.getByTestId("bingo-cartao")).getAllByRole("cell");
    expect(celas.map((c) => Number.parseInt(c.textContent ?? "", 10) || null)).toEqual(cartao);
    const saiu = jaSairam(jogo, 75).filter((n) => cartao?.includes(n)).length;
    expect(screen.getByTestId("bingo-conferido")).toHaveTextContent(`Por sair neste cartão: ${24 - saiu}`);
    act(() => {
      localStorage.setItem(CHAVE_BINGO, JSON.stringify({ ...lerGuardado(), jogo: { ...jogo, saidos: 75 } }));
      window.dispatchEvent(new StorageEvent("storage", { key: CHAVE_BINGO }));
    });
    expect(screen.getByTestId("bingo-conferido")).toHaveTextContent("Cartão n.º 12: Cartão completo!");
  });

  it("com um código que não é destes cartões não mostra nenhum", async () => {
    montar();
    const u = userEvent.setup();
    const campo = await screen.findByTestId("bingo-codigo");
    await u.clear(campo);
    await u.type(campo, "AAAA-AAAA");
    await u.type(screen.getByTestId("bingo-conferir-n"), "3");
    expect(screen.getByTestId("bingo-conferido")).toHaveTextContent("Este código não corresponde");
    expect(screen.queryByTestId("bingo-cartao")).toBeNull();
  });

  it("um número que não existe diz até onde vão", async () => {
    montar();
    await userEvent.type(await screen.findByTestId("bingo-conferir-n"), "601");
    expect(screen.getByTestId("bingo-conferido")).toHaveTextContent("entre 1 e 600");
  });
});
