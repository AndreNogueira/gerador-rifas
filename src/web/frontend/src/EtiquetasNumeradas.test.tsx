import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoNumeradas } from "./api";
import { lerMm } from "./EtiquetasNumeradas";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);
const previas = () => servidor.chamadas("POST", /\/api\/etiquetas\/previa\.png$/);
const ultimoPedido = () => previas().at(-1)?.corpo as PedidoNumeradas | undefined;

beforeEach(() => {
  localStorage.clear();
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

async function abrirCaixa() {
  await userEvent.click((await screen.findByTestId("numeradas")).querySelector("summary") as Element);
}

describe("o tamanho escrito à mão", () => {
  it("aceita vírgula e o que não é número fica 0 (o servidor responde com o aviso dos limites)", () => {
    expect(lerMm(" 30,5 ")).toBe(30.5);
    expect(lerMm("50")).toBe(50);
    expect(lerMm("abc")).toBe(0);
  });
});

describe("as etiquetas numeradas (B8), no passo 1", () => {
  it("só pedem a pré-visualização com a caixa aberta e mostram quantas cabem por folha", async () => {
    await screen.findByTestId("numeradas");
    expect(previas()).toHaveLength(0);
    await abrirCaixa();
    await waitFor(() => expect(previas()).toHaveLength(1));
    expect(ultimoPedido()).toEqual({
      formato: "65x35",
      largura_mm: 0,
      altura_mm: 0,
      estilo: "moldura",
      titulo: "",
      texto: "",
      cor: "#1f6fb2",
    });
    expect(await screen.findByTestId("numeradas-previa")).toHaveAttribute("src", "blob:previa");
    expect(t("numeradas-por-folha")).toHaveTextContent("Cabem 24 por folha A4");
  });

  it("o tamanho livre pede largura e altura, e «Usar» põe as etiquetas na sessão", async () => {
    await abrirCaixa();
    await userEvent.selectOptions(t("numeradas-formato"), "livre");
    await userEvent.clear(t("numeradas-largura"));
    await userEvent.type(t("numeradas-largura"), "40,5");
    await userEvent.selectOptions(t("numeradas-estilo"), "faixa");
    await userEvent.type(t("numeradas-titulo"), "Bengaleiro");
    await waitFor(() => {
      const p = ultimoPedido();
      expect(p?.formato).toBe("livre");
      expect(p?.largura_mm).toBe(40.5);
      expect(p?.altura_mm).toBe(30);
      expect(p?.estilo).toBe("faixa");
      expect(p?.titulo).toBe("Bengaleiro");
    });
    await screen.findByTestId("numeradas-previa");
    await userEvent.click(t("numeradas-usar"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("etiqueta"));
    const usar = servidor.chamadas("POST", /\/sessoes\/[^/]+\/etiquetas$/)[0]?.corpo as PedidoNumeradas;
    expect(usar.formato).toBe("livre");
    expect(usar.titulo).toBe("Bengaleiro");
  });

  it("a pulseira de papel explica a ponta da cola e vai para a sessão (#516)", async () => {
    await abrirCaixa();
    expect(screen.queryByTestId("numeradas-pulseira")).toBeNull();
    await userEvent.selectOptions(t("numeradas-formato"), "pulseira");
    expect(t("numeradas-pulseira")).toHaveTextContent("fica em branco, para a cola");
    expect(t("numeradas-formato")).toHaveAccessibleDescription(/para a cola/);
    await waitFor(() => expect(ultimoPedido()?.formato).toBe("pulseira"));
    await screen.findByTestId("numeradas-previa");
    await userEvent.click(t("numeradas-usar"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("etiqueta"));
    const usar = servidor.chamadas("POST", /\/sessoes\/[^/]+\/etiquetas$/)[0]?.corpo as PedidoNumeradas;
    expect(usar.formato).toBe("pulseira");
  });

  it("um aviso do servidor aparece e trava o botão", async () => {
    servidor.numeradasErro = "O texto «Associação» não cabe nesta etiqueta.";
    await abrirCaixa();
    expect(await screen.findByTestId("numeradas-erro")).toHaveTextContent("não cabe");
    expect(t("numeradas-usar")).toBeDisabled();
  });
});
