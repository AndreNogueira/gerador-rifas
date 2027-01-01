import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoNumeradas } from "./api";
import { camposDaLigacao, ligacaoDosCampos, PADRAO } from "./formulario";
import { camposDasOpcoes, opcoesDosCampos } from "./guardados";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);

beforeEach(() => {
  localStorage.clear();
  sessionStorage.clear();
  window.history.pushState({}, "", "/criar");
  servidor = new ServidorFalso().instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
});

async function abrirEtiquetas() {
  await userEvent.click((await screen.findByTestId("numeradas")).querySelector("summary") as Element);
  await screen.findByTestId("numeradas-previa");
}

describe("o código de barras (#506)", () => {
  it("não se oferece nas etiquetas onde não cabe", async () => {
    await abrirEtiquetas();
    expect(screen.queryByTestId("numeradas-barras")).toBeNull();
  });

  it("nas etiquetas onde cabe, liga-se ao criar e fica ligado no gerador, com a diferença para o QR explicada", async () => {
    servidor.cabemBarras = true;
    await abrirEtiquetas();
    await userEvent.click(t("numeradas-barras"));
    expect(t("numeradas-barras")).toHaveAccessibleDescription(/Não é o QR/);
    await userEvent.click(t("numeradas-usar"));
    const caixa = await screen.findByTestId("barras");
    expect(caixa).toBeChecked();
    expect(caixa).toHaveAccessibleName("Código de barras com o número");
    const usar = servidor.chamadas("POST", /\/sessoes\/[^/]+\/etiquetas$/)[0]?.corpo as PedidoNumeradas;
    expect(usar.barras).toBe(true);
    await waitFor(() =>
      expect(servidor.chamadas("POST", /\/calcular$/).at(-1)?.corpo).toMatchObject({ barras: "1" }),
    );
    await userEvent.click(caixa);
    await waitFor(() =>
      expect(servidor.chamadas("POST", /\/calcular$/).at(-1)?.corpo).toMatchObject({ barras: "" }),
    );
  });

  it("vai na ligação partilhada e nos guardados", () => {
    const campos = { ...PADRAO, barras: "1" };
    const url = new URL(ligacaoDosCampos(campos, "https://exemplo.test/criar"));
    expect(camposDaLigacao(url.search).barras).toBe("1");
    expect(camposDasOpcoes(opcoesDosCampos(campos)).barras).toBe("1");
  });
});
