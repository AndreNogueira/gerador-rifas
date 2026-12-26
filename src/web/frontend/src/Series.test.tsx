import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { Campos } from "./api";
import { camposDaLigacao, ligacaoDosCampos, PADRAO } from "./formulario";
import { camposDasOpcoes, opcoesDosCampos } from "./guardados";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";
import { chaveDaPrevia } from "./sessao";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);
const ficheiro = (nome: string, tipo = "application/pdf") => new File(["%PDF-1.4 x"], nome, { type: tipo });

beforeEach(() => {
  localStorage.clear();
  window.history.pushState({}, "", "/criar"); // a ferramenta (desde o B5b; "/" passou a ser a landing)
  servidor = new ServidorFalso().instalar();
});
afterEach(() => vi.unstubAllGlobals());

function abrir() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

describe("séries, prefixos e saltos (formulário)", () => {
  it("os campos vão no pedido de pré-visualização e de geração", async () => {
    abrir();
    await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("Rifa.pdf"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
    await userEvent.upload(t("upload-algarismos"), ficheiro("d.png", "image/png"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("d.png"));
    await userEvent.type(t("prefixos"), "A-, B-");
    await userEvent.type(t("saltar"), "13, 100-110");
    await userEvent.click(t("cor-serie"));
    await userEvent.type(t("nome"), "Rifa");
    await userEvent.click(t("previa"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/previa$/)).toHaveLength(1));
    const enviado = servidor.chamadas("POST", /\/previa$/)[0]?.corpo as Campos;
    expect(enviado).toMatchObject({ prefixos: "A-, B-", saltar: "13, 100-110", cor_serie: "1" });
    expect(t("cor-serie")).toBeChecked();
    await userEvent.click(t("cor-serie"));
    expect(t("cor-serie")).not.toBeChecked();
  });
});

describe("numerar por pilha (#498)", () => {
  it("a ordem escolhe-se nos números e vai no pedido", async () => {
    abrir();
    await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("Rifa.pdf"));
    await userEvent.upload(t("upload-algarismos"), ficheiro("d.png", "image/png"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("d.png"));
    const grupo = screen.getByRole("group", { name: "Ordem dos números" });
    expect(grupo).toHaveAccessibleDescription(/corte juntas todas as folhas de cada PDF/);
    expect(t("ordem-folha")).toBeChecked();
    await userEvent.click(screen.getByRole("radio", { name: "Por pilha" }));
    expect(t("ordem-folha")).not.toBeChecked();
    await userEvent.click(t("previa"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/previa$/)).toHaveLength(1));
    expect(servidor.chamadas("POST", /\/previa$/)[0]?.corpo).toMatchObject({ por_pilha: "1" });
  });

  it("por pilha, mudar o máximo por ficheiro muda a 1.ª folha: a pré-visualização refaz-se", () => {
    const pilha = { ...PADRAO, por_pilha: "1" };
    expect(chaveDaPrevia({ ...pilha, max_ficheiro: "50" })).not.toBe(chaveDaPrevia(pilha));
    expect(chaveDaPrevia({ ...PADRAO, max_ficheiro: "50" })).toBe(chaveDaPrevia(PADRAO));
    expect(chaveDaPrevia(pilha)).not.toBe(chaveDaPrevia(PADRAO));
  });

  it("vai na ligação partilhada; uma ligação antiga fica folha a folha", () => {
    const ligacao = ligacaoDosCampos({ ...PADRAO, por_pilha: "1" }, "https://rifas.exemplo/");
    expect(camposDaLigacao(new URL(ligacao).search).por_pilha).toBe("1");
    expect(ligacaoDosCampos(PADRAO, "https://x/")).not.toMatch(/pi=/);
    expect(camposDaLigacao("?pi=2")).toEqual({});
  });

  it("vai num guardado; um guardado antigo repõe folha a folha", () => {
    const o = opcoesDosCampos({ ...PADRAO, por_pilha: "1" });
    expect(camposDasOpcoes(o).por_pilha).toBe("1");
    delete o.por_pilha;
    expect(camposDasOpcoes(o).por_pilha).toBe("");
  });
});

describe("séries, prefixos e saltos (ligação)", () => {
  const campos: Campos = {
    ...PADRAO,
    nome: "Rifa",
    prefixos: "A-, B-",
    saltar: "13, 100-110",
    cor_serie: "1",
  };

  it("vão na ligação e lêem-se de volta", () => {
    const ligacao = ligacaoDosCampos(campos, "https://rifas.exemplo/");
    const p = new URL(ligacao).searchParams;
    expect(p.get("pre")).toBe("A-, B-");
    expect(p.get("saltar")).toBe("13, 100-110");
    expect(p.get("cor")).toBe("1");
    expect(camposDaLigacao(new URL(ligacao).search)).toMatchObject({
      prefixos: "A-, B-",
      saltar: "13, 100-110",
      cor_serie: "1",
    });
  });

  it("um campo vazio não vai na ligação e o que não se aceitaria ignora-se", () => {
    expect(ligacaoDosCampos(PADRAO, "https://x/")).not.toMatch(/pre=|saltar=|cor=/);
    expect(camposDaLigacao("?pre=A1&saltar=abc&cor=2")).toEqual({});
    expect(camposDaLigacao(`?pre=${"A".repeat(121)}`)).toEqual({});
    expect(camposDaLigacao("?pre=%3Cscript%3E")).toEqual({});
  });
});
