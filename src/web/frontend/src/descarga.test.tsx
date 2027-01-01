import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
let descargas: string[];
/** Os pedidos a `lento` ficam à espera até se chamar `soltar`. */
let lento: RegExp;
let soltar: () => void;

beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso().instalar();
  descargas = [];
  URL.createObjectURL = vi.fn(() => "blob:x");
  URL.revokeObjectURL = vi.fn();
  vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(function (this: HTMLAnchorElement) {
    descargas.push(this.download);
  });
  const rapido = globalThis.fetch;
  const espera = new Promise<void>((r) => {
    soltar = r;
  });
  vi.stubGlobal("fetch", async (...a: Parameters<typeof fetch>) => {
    if (lento.test(String(a[0]))) await espera;
    return rapido(...a);
  });
});
afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});

async function abrir(caminho: string) {
  window.history.pushState({}, "", caminho);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

const CASOS: [string, string, RegExp, string][] = [
  ["/precario", "precario-pdf", /precario\/pdf$/, "precario.pdf"],
  ["/precario", "precario-imagem", /precario\/imagem\.png$/, "precario.png"],
  ["/precario", "etiquetas-pdf", /etiquetas\.pdf$/, "etiquetas.pdf"],
  ["/cartaz", "cartaz-pdf", /cartaz\/pdf$/, "cartaz.pdf"],
  ["/cartela-de-rifa", "cartela-pdf", /cartela\/pdf$/, "cartela.pdf"],
  ["/crachas-e-certificados", "crachas-pdf", /crachas\/pdf$/, "crachas.pdf"],
  ["/folhas-de-organizacao", "org-pdf", /organizacao\/pdf$/, "presencas.pdf"],
  ["/cartoes-de-bingo", "bingo-pdf", /bingo\/pdf$/, "bingo.pdf"],
  ["/calendario-de-atividades", "calendario-pdf", /calendario\/pdf$/, "calendario.pdf"],
  ["/criar", "exportar-csv", /lista\.csv$/, "rifas.csv"],
  ["/criar", "exportar-controlo", /controlo\.pdf$/, "Controlo - rifas.pdf"],
];

describe("um pedido de cada vez por botão", () => {
  it.each(CASOS)(
    "%s: 3 toques em «%s» com a resposta lenta dão 1 pedido e 1 ficheiro",
    async (pagina, id, url, nome) => {
      lento = url;
      await abrir(pagina);
      if (pagina === "/cartaz") await userEvent.type(await screen.findByTestId("cartaz-titulo"), "Festa");
      if (pagina === "/crachas-e-certificados")
        await userEvent.type(await screen.findByTestId("crachas-nomes"), "Ana");
      const botao = await screen.findByTestId(id);
      await waitFor(() => expect(botao).toBeEnabled());
      for (let i = 0; i < 3; i++) await userEvent.click(botao);
      expect(botao).toHaveAttribute("aria-busy", "true");
      expect(botao).toHaveAttribute("aria-disabled", "true");
      expect(botao).toHaveFocus(); // `disabled` tirava-lho
      soltar();
      await waitFor(() => expect(botao).not.toHaveAttribute("aria-busy"));
      expect(botao).not.toHaveAttribute("aria-disabled");
      expect(descargas).toEqual([nome]);
      expect(servidor.pedidos.filter((p) => url.test(p.url))).toHaveLength(1);
    },
  );

  it("depois de um erro o botão volta a servir", async () => {
    lento = /nenhum/;
    servidor.exportarErro = "No máximo 30 000 números por pedido.";
    await abrir("/criar");
    const botao = await screen.findByTestId("exportar-csv");
    await userEvent.click(botao);
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    expect(botao).not.toHaveAttribute("aria-busy");
    servidor.exportarErro = "";
    await userEvent.click(botao);
    await waitFor(() => expect(descargas).toEqual(["rifas.csv"]));
  });
});
