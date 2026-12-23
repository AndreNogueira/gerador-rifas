import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { Campos } from "./api";
import { camposDaLigacao, ligacaoDosCampos, PADRAO } from "./formulario";
import { camposDasOpcoes, opcoesDosCampos } from "./guardados";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);

beforeEach(() => {
  localStorage.clear();
  window.history.pushState({}, "", "/criar"); // a ferramenta (desde o B5b; "/" passou a ser a landing)
  servidor = new ServidorFalso().instalar();
  servidor.respostaTemplate = (s, nome) => ({
    ...s,
    template: { nome, estado: "ok", texto: "✔ Template com 1 rifa", detalhe: "" },
    info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true },
  });
});
afterEach(() => vi.unstubAllGlobals());

function abrir() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

async function comTemplate() {
  await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
  await userEvent.upload(
    t("upload-template"),
    new File(["%PDF-1.4 x"], "uma.pdf", { type: "application/pdf" }),
  );
  await screen.findByTestId("papel");
}

describe("QR de verificação (M6)", () => {
  it("sem a chave no servidor a opção nem aparece", async () => {
    servidor.temQr = false;
    abrir();
    await comTemplate();
    await waitFor(() => expect(servidor.chamadas("GET", /\/api\/publico$/).length).toBeGreaterThan(0));
    expect(screen.queryByTestId("qr")).toBeNull();
  });

  it("com a chave aparece só num template de uma rifa; mostra o canto e o tamanho ao ligar e vai nos pedidos", async () => {
    servidor.temQr = true;
    abrir();
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    expect(screen.queryByTestId("qr")).toBeNull(); // ainda sem template de uma rifa
    await userEvent.upload(
      t("upload-template"),
      new File(["%PDF-1.4 x"], "uma.pdf", { type: "application/pdf" }),
    );
    const caixa = await screen.findByTestId("qr");
    expect(screen.queryByTestId("qr-posicao")).toBeNull();
    await userEvent.click(caixa);
    await userEvent.selectOptions(t("qr-posicao"), "sd");
    fireEvent.change(t("qr-tamanho"), { target: { value: "34" } });
    await waitFor(() => {
      const pedidos = servidor.chamadas("POST", /\/calcular$/);
      expect(pedidos[pedidos.length - 1]?.corpo).toMatchObject({
        qr: "1",
        qr_posicao: "sd",
        qr_tamanho: "34",
      });
    });
  });

  it("ao ligar cria um identificador da rifa, que se pode trocar, escrever e desligar sem o perder", async () => {
    servidor.temQr = true;
    abrir();
    await comTemplate();
    await userEvent.click(await screen.findByTestId("qr"));
    const id = () => (t("qr-id") as HTMLInputElement).value;
    const primeiro = id();
    expect(primeiro).toMatch(/^[A-Z2-7]{4}-[A-Z2-7]{4}$/);
    expect(t("qr-id")).toHaveAccessibleName("Identificador da rifa");
    expect(t("qr-id")).toHaveAccessibleDescription(/reimprimir a mesma rifa/);
    await userEvent.click(t("qr")); // desligar e voltar a ligar é a mesma rifa
    await userEvent.click(t("qr"));
    expect(id()).toBe(primeiro);
    await userEvent.click(t("qr-id-novo"));
    expect(id()).not.toBe(primeiro);
    await userEvent.clear(t("qr-id"));
    await userEvent.type(t("qr-id"), "K7QM-2XWP"); // o que se guardou, para reimprimir
    await waitFor(() =>
      expect(servidor.chamadas("POST", /\/calcular$/).at(-1)?.corpo).toMatchObject({
        qr: "1",
        qr_id: "K7QM-2XWP",
      }),
    );
  });

  it("os guardados levam o identificador; um anterior a ele repõe a rifa sem identificador", () => {
    const o = opcoesDosCampos({ ...PADRAO, qr: "1", qr_id: "K7QM-2XWP" });
    expect(camposDasOpcoes(o).qr_id).toBe("K7QM-2XWP");
    delete o.qr_id;
    expect(camposDasOpcoes(o).qr_id).toBe("");
    delete o.qr;
    expect(camposDasOpcoes(o)).not.toHaveProperty("qr_id");
  });

  it("a ligação leva o identificador, só com o QR ligado e só se for válido", () => {
    const ligacao = ligacaoDosCampos({ ...PADRAO, qr: "1", qr_id: "K7QM-2XWP" }, "https://x/");
    expect(camposDaLigacao(new URL(ligacao).search)).toMatchObject({ qr: "1", qr_id: "K7QM-2XWP" });
    expect(ligacaoDosCampos({ ...PADRAO, qr_id: "K7QM-2XWP" }, "https://x/")).not.toMatch(/qi=/);
    expect(camposDaLigacao("?qr=1&qi=mau")).toEqual({ qr: "1" });
    expect(camposDaLigacao("?qi=K7QM-2XWP")).toEqual({});
  });

  it("vai na ligação partilhada", () => {
    const ligacao = ligacaoDosCampos({ ...PADRAO, qr: "1" } as Campos, "https://x/");
    expect(new URL(ligacao).searchParams.get("qr")).toBe("1");
    expect(camposDaLigacao(new URL(ligacao).search).qr).toBe("1");
    expect(ligacaoDosCampos(PADRAO, "https://x/")).not.toMatch(/qr=/);
    expect(camposDaLigacao("?qr=2")).toEqual({});
  });
});
