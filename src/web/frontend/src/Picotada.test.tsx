import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { Campos } from "./api";
import { camposDaLigacao, ligacaoDosCampos, PADRAO, PICOTADAS } from "./formulario";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);

beforeEach(() => {
  localStorage.clear();
  window.history.pushState({}, "", "/criar");
  servidor = new ServidorFalso().instalar();
  servidor.respostaTemplate = (s, nome) => ({
    ...s,
    template: { nome, estado: "ok", texto: "✔ Template com 1 rifa", detalhe: "" },
    info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true },
  });
});
afterEach(() => vi.unstubAllGlobals());

async function abrirComModelo() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
  await userEvent.upload(
    t("upload-template"),
    new File(["%PDF-1.4 x"], "uma.pdf", { type: "application/pdf" }),
  );
  return screen.findByTestId("picotada");
}

const ultimo = () => {
  const pedidos = servidor.chamadas("POST", /\/calcular$/);
  return pedidos[pedidos.length - 1]?.corpo as Campos | undefined;
};

describe("folha picotada no formulário", () => {
  it("troca o papel e a margem pelo desvio, que vai no pedido e fica guardado", async () => {
    const lista = await abrirComModelo();
    expect(lista.querySelectorAll("option")).toHaveLength(PICOTADAS.length + 1);
    await userEvent.selectOptions(lista, "a4-85x54");
    expect(screen.queryByTestId("margem")).not.toBeInTheDocument();
    expect(screen.queryByTestId("marcas")).not.toBeInTheDocument();
    await userEvent.type(t("desvio_x"), "-1,5");
    await waitFor(() => expect(ultimo()).toMatchObject({ picotada: "a4-85x54", desvio_x: "-1,5" }));
    expect(JSON.parse(localStorage.getItem("rifas.campos") ?? "{}").desvio_x).toBe("-1,5");
  });

  it("descarrega a página de teste e mostra a recusa do servidor", async () => {
    vi.stubGlobal("URL", Object.assign(URL, { createObjectURL: () => "blob:x", revokeObjectURL: () => {} }));
    await userEvent.selectOptions(await abrirComModelo(), "a4-85x54");
    await userEvent.click(t("folha-de-teste"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/folha-de-teste\.pdf$/)).toHaveLength(1));
    servidor.testeErro = "Desvio a mais";
    await userEvent.click(t("folha-de-teste"));
    expect(await screen.findByText("Desvio a mais")).toBeInTheDocument();
  });
});

describe("folha picotada na ligação partilhada", () => {
  it("leva o formato e não o desvio", () => {
    const campos = { ...PADRAO, picotada: "a4-85x54", desvio_x: "2" } as Campos;
    const lido = camposDaLigacao(new URL(ligacaoDosCampos(campos, "https://x.test/")).search);
    expect(lido.picotada).toBe("a4-85x54");
    expect(lido.desvio_x).toBeUndefined();
  });

  it("ignora um formato que não existe", () => {
    expect(camposDaLigacao("?pc=outra").picotada).toBeUndefined();
  });
});
