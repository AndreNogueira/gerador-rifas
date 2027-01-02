import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { Campos, PedidoTextos } from "./api";
import { ErroLista } from "./csv";
import { ESPERA_PREVIA_MS } from "./descarga";
import { ligacaoDosCampos, PADRAO } from "./formulario";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";
import { abrirLista, colunas, lerTabela, MAX_BILHETES, textosDaColuna } from "./textosBilhete";
import casos from "./textosBilhete.casos.json";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);
const ESPERA = { timeout: ESPERA_PREVIA_MS * 5 + 1000 };
const CSV = "Mesa;Nome\n1;Zulmira Silva\n2;Rui Costa\n3;\n";
const csv = (texto: string | Uint8Array<ArrayBuffer>, nome = "convidados.csv") =>
  new File([texto], nome, { type: "text/csv" });
const pedidos = (qual: string) => servidor.chamadas("POST", new RegExp(`/textos/${qual}$`));
const ultimo = (qual: string) => pedidos(qual).at(-1)?.corpo as (Campos & PedidoTextos) | undefined;
const soltos: string[] = [];

beforeEach(() => {
  localStorage.clear();
  sessionStorage.clear();
  soltos.length = 0;
  let n = 0;
  vi.stubGlobal(
    "URL",
    Object.assign(URL, {
      createObjectURL: () => `blob:${++n}`,
      revokeObjectURL: (u: string) => soltos.push(u),
    }),
  );
  window.history.pushState({}, "", "/criar");
  servidor = new ServidorFalso().instalar();
  servidor.respostaTemplate = (s, nome) => ({
    ...s,
    template: { nome, estado: "ok", texto: "✔ Template com 1 rifa", detalhe: "" },
    info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true, textos: [42, 79] },
  });
});
afterEach(() => vi.unstubAllGlobals());

async function abrirPronto() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  await userEvent.upload(
    await screen.findByTestId("upload-template"),
    new File(["%PDF-1.4 x"], "uma.pdf", { type: "application/pdf" }),
  );
  await waitFor(() => expect(t("estado-template")).toHaveTextContent("1 rifa"));
  await userEvent.upload(t("upload-algarismos"), new File(["x"], "d.png", { type: "image/png" }));
  await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("d.png"));
}

describe("ler a folha de cálculo (#507)", () => {
  it.each(casos.map((c) => [c.nome, c] as const))("%s: como em core/textos_bilhete.py", (_, c) => {
    const tabela = lerTabela(c.texto, c.cabecalho);
    expect(tabela.cabecalho).toBe(c.espera.cabecalho);
    expect(colunas(tabela).map((x) => [x.titulo, x.exemplo])).toEqual(c.espera.colunas);
    expect(textosDaColuna(tabela, c.espera.coluna)).toEqual(c.espera.linhas);
  });

  it("escolhe sozinha a primeira coluna com letras e recusa aspas por fechar", () => {
    expect(abrirLista("x.csv", lerTabela(CSV)).coluna).toBe(1);
    expect(() => lerTabela('Nome;Mesa\n"Ana;1')).toThrow(ErroLista);
  });
});

describe("um texto diferente em cada bilhete", () => {
  it("a coluna escolhida vai na pré-visualização e na geração, e em mais lado nenhum", async () => {
    await abrirPronto();
    await userEvent.upload(t("abrir-textos"), csv(CSV));
    expect(await screen.findByTestId("textos-lidos")).toHaveTextContent(
      "convidados.csv · Linhas na lista: 3 · Sem texto nesta coluna: 1",
    );
    await waitFor(() => expect(t("visor")).toHaveAttribute("src", expect.stringMatching(/^blob:/)), ESPERA);
    expect(t("visor").tagName).toBe("IMG");
    expect(t("titulo-visor")).toHaveTextContent("com nomes");
    expect(ultimo("previa")).toMatchObject({
      textos: [
        [2, "Zulmira Silva"],
        [3, "Rui Costa"],
        [4, ""],
      ],
      textos_x: 42,
      textos_y: 79,
      textos_tamanho: 14,
    });
    fireEvent.change(t("textos-x"), { target: { value: "80" } });
    await waitFor(() => expect(ultimo("previa")?.textos_x).toBe(80), ESPERA);
    await waitFor(() => expect(soltos.length).toBeGreaterThan(0), ESPERA); // a imagem anterior não fica na memória

    await userEvent.type(t("nome"), "Festa");
    servidor.confirmar = () => "";
    await userEvent.click(t("gerar"));
    await waitFor(() => expect(t("descarregar")).toHaveAttribute("download", "Festa - 0001.pdf"));
    expect(t("descarregar").getAttribute("href")).toMatch(/^blob:/);
    expect(ultimo("gerar")).toMatchObject({ nome: "Festa", textos_x: 80 });
    expect(servidor.chamadas("POST", /\/gerar$/)).toHaveLength(1); // só a rota que não guarda nada

    // nem no armazenamento do browser, nem na ligação, nem nos outros pedidos
    const guardado = JSON.stringify([{ ...localStorage }, { ...sessionStorage }]);
    expect(guardado).not.toContain("Zulmira");
    expect(guardado).not.toContain("convidados");
    const outros = servidor.chamadas("POST", /./).filter((p) => !/\/textos\//.test(p.url));
    expect(JSON.stringify(outros)).not.toContain("Zulmira");
    expect(servidor.chamadas("POST", /\/calcular$/).at(-1)?.corpo).toMatchObject({ textos_n: 3 });
    expect(ligacaoDosCampos({ ...PADRAO, nome: "Festa" }, "https://x.test/")).not.toContain("texto");

    await userEvent.click(t("retirar-textos"));
    expect(screen.queryByTestId("descarregar")).not.toBeInTheDocument();
    await waitFor(() => expect(t("visor").getAttribute("src")).toContain("/previa.pdf"), ESPERA);
  }, 20_000);

  it("avisa das linhas a mais ou a menos e acerta o «Até» com um toque", async () => {
    await abrirPronto();
    await userEvent.upload(t("abrir-textos"), csv(CSV));
    expect(await screen.findByTestId("textos-contagem")).toHaveTextContent("A lista tem 3 linhas.");
    await userEvent.click(t("textos-ajustar"));
    expect(t("ate")).toHaveValue("3");
    await waitFor(() => expect(screen.queryByTestId("textos-contagem")).not.toBeInTheDocument());
  });

  it("muda de coluna e de cabeçalho", async () => {
    await abrirPronto();
    await userEvent.upload(t("abrir-textos"), csv(CSV));
    await userEvent.selectOptions(await screen.findByTestId("textos-coluna"), "0");
    await userEvent.click(t("textos-cabecalho"));
    expect(t("textos-lidos")).toHaveTextContent("Linhas na lista: 4");
    await waitFor(() => expect(ultimo("previa")?.textos[0]).toEqual([1, "Mesa"]), ESPERA);
  });

  it("a recusa do servidor aparece junto da lista", async () => {
    servidor.textosErro = "Linhas da folha de cálculo: 7.";
    await abrirPronto();
    await userEvent.upload(t("abrir-textos"), csv(CSV));
    expect(await screen.findByTestId("textos-aviso", {}, ESPERA)).toHaveTextContent("7.");
  });

  it("recusa o que não é uma lista ou tem linhas a mais, sem perder a que lá estava", async () => {
    await abrirPronto();
    for (const mau of [csv("\n\n"), csv('a;b\n"x'), csv(new Uint8Array([0, 1, 2]))]) {
      await userEvent.upload(t("abrir-textos"), mau);
      expect(await screen.findByTestId("erro-textos")).toHaveTextContent("Não foi possível ler");
      expect(screen.queryByTestId("textos-lidos")).not.toBeInTheDocument();
    }
    await userEvent.upload(t("abrir-textos"), csv(CSV));
    await screen.findByTestId("textos-lidos");
    await userEvent.upload(t("abrir-textos"), csv("Ana\n".repeat(MAX_BILHETES + 1)));
    expect(await screen.findByTestId("erro-textos")).toHaveTextContent(String(MAX_BILHETES));
    expect(t("textos-lidos")).toHaveTextContent("Linhas na lista: 3");
  });

  it("«Limpar tudo» também deita fora a lista", async () => {
    await abrirPronto();
    await userEvent.upload(t("abrir-textos"), csv(CSV));
    await screen.findByTestId("textos-lidos");
    await userEvent.click(t("limpar"));
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(screen.queryByTestId("textos-lidos")).not.toBeInTheDocument());
  });
});
