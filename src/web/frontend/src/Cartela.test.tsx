import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoCartela } from "./api";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const ultimo = () =>
  servidor.pedidos.filter((p) => p.url === "/api/cartela/previa.png").at(-1)?.corpo as PedidoCartela;

function montar(caminho = "/cartela-de-rifa") {
  window.history.pushState({}, "", caminho);
  return render(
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
  window.scrollTo = vi.fn() as typeof window.scrollTo;
});
afterEach(() => vi.unstubAllGlobals());

describe("a cartela de 100 números (#371)", () => {
  it("abre em 00–99, sem nada escrito, e mostra logo a folha", async () => {
    montar();
    expect(await screen.findByTestId("cartela-previa")).toBeInTheDocument();
    expect(ultimo()).toEqual({ titulo: "", premio: "", preco: "", data: "", inicio: 0 });
    expect(screen.getByTestId("cartela-pdf")).toBeEnabled();
  });

  it("o que se escreve vai no pedido e fica no rascunho deste browser", async () => {
    const pagina = montar();
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("cartela-titulo"), "Rifa da Turma");
    await u.type(screen.getByTestId("cartela-preco"), "1,50");
    await u.click(screen.getByTestId("cartela-inicio-1"));
    await waitFor(() =>
      expect(ultimo()).toMatchObject({ titulo: "Rifa da Turma", preco: "1,50", inicio: 1 }),
    );
    pagina.unmount();
    montar();
    expect(await screen.findByTestId("cartela-titulo")).toHaveValue("Rifa da Turma");
    expect(screen.getByTestId("cartela-inicio-1")).toBeChecked();
  });

  it.each([
    [0, "0", "99"],
    [1, "1", "100"],
  ])("com o início em %i, o sorteio abre de %s a %s e aceita sortear", async (inicio, de, ate) => {
    montar();
    const u = userEvent.setup();
    await u.click(await screen.findByTestId(`cartela-inicio-${inicio}`));
    const ligacao = screen.getByTestId("cartela-sorteio");
    expect(ligacao).toHaveTextContent(`de ${de} a ${ate}`);
    await u.click(ligacao);
    expect(await screen.findByTestId("sorteio-de")).toHaveValue(de);
    expect(screen.getByTestId("sorteio-ate")).toHaveValue(ate);
    await u.clear(screen.getByTestId("sorteio-n"));
    await u.type(screen.getByTestId("sorteio-n"), "100"); // todos: o 0 (ou o 100) também sai
    await u.type(screen.getByTestId("sorteio-semente"), "codigo");
    await u.click(screen.getByTestId("sorteio-sortear"));
    const saidos = (await screen.findByTestId("sorteio-resultado")).querySelectorAll("li");
    expect([...saidos].map((li) => li.textContent)).toEqual(expect.arrayContaining([de, ate]));
  });

  it("um texto que não serve mostra o aviso e desativa a descarga", async () => {
    servidor.cartelaErro = "«x» não é um texto válido";
    montar();
    expect(await screen.findByTestId("cartela-erro")).toHaveTextContent("não é um texto válido");
    expect(screen.getByTestId("cartela-pdf")).toBeDisabled();
  });

  it("«Recomeçar» pergunta antes de apagar o que está escrito", async () => {
    montar();
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("cartela-titulo"), "Rifa");
    await u.click(screen.getByTestId("cartela-recomecar"));
    await u.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(screen.getByTestId("cartela-titulo")).toHaveValue(""));
  });
});
