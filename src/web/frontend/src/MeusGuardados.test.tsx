import "fake-indexeddb/auto";
import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { Campos, Sessao } from "./api";
import { PADRAO } from "./formulario";
import * as guardados from "./guardados";
import { ProvedorI18n } from "./i18n";
import { esquecerAlgarismos } from "./memoria";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);
const ficheiro = (nome: string, tipo = "application/pdf") => new File(["%PDF-1.4 x"], nome, { type: tipo });

/** A resposta a um template de uma rifa por página: tem o painel da folha. */
const umaRifa = (s: Sessao, nome: string): Sessao => ({
  ...s,
  tem_modelo: true,
  template: { nome, estado: "ok", texto: `✔ 1 bilhete\n${nome}`, detalhe: "" },
  info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true },
});

function abrir() {
  return render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

async function limparGuardados() {
  for (const g of await guardados.listar()) await guardados.apagar(g.nome);
}

beforeEach(async () => {
  localStorage.clear();
  window.history.pushState({}, "", "/criar");
  await esquecerAlgarismos();
  await limparGuardados();
  servidor = new ServidorFalso().instalar();
});
afterEach(() => vi.unstubAllGlobals());

async function carregarTemplate() {
  await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("Rifa Natal.pdf"));
  await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
}

describe('"Os meus guardados"', () => {
  it("guarda o template e os algarismos com um nome, e repõe-os numa sessão nova", async () => {
    const primeira = abrir();
    await carregarTemplate();
    await userEvent.upload(t("upload-algarismos"), ficheiro("digitos.png", "image/png"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("digitos.png"));

    await userEvent.click(t("guardados-guardar"));
    await userEvent.clear(t("dialogo-entrada"));
    await userEvent.type(t("dialogo-entrada"), "Rifa de Natal");
    await userEvent.click(t("dialogo-ok"));
    await waitFor(async () => expect(await guardados.listar()).toHaveLength(1));
    expect((await guardados.listar())[0]?.nome).toBe("Rifa de Natal");

    // outra sessão (outro dia, outro aparelho não - mesmo browser): os ficheiros vieram do IndexedDB, não do servidor anterior
    primeira.unmount();
    localStorage.removeItem("rifas.sessao");
    servidor = new ServidorFalso().instalar();
    abrir();
    await screen.findByTestId("upload-template");

    await userEvent.click(t("guardados-abrir"));
    await userEvent.click(await screen.findByTestId("guardados-usar-Rifa de Natal"));

    await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("digitos.png"));
    expect(servidor.chamadas("PUT", /\/template$/)).toHaveLength(1);
    expect(servidor.chamadas("PUT", /\/algarismos$/)).toHaveLength(1);
  });

  it("recusa um nome vazio e avisa ao atingir o limite", async () => {
    abrir();
    await carregarTemplate();

    await userEvent.click(t("guardados-guardar"));
    await userEvent.clear(t("dialogo-entrada"));
    await userEvent.click(t("dialogo-ok"));
    expect(await guardados.listar()).toHaveLength(0);

    for (let i = 0; i < guardados.MAX_GUARDADOS; i++)
      await guardados.guardar(
        `R${i}`,
        {
          nome_saida: "",
          inicio: "1",
          fim: "1",
          digitos: "4",
          modo: "varios",
          por_ficheiro: "300",
          papel: "A4",
          margem: "5",
          prefixos: "",
          saltar: "",
          cor_serie: "",
          cor_numeros: "",
        },
        null,
        null,
      );

    await userEvent.click(t("guardados-guardar"));
    await userEvent.clear(t("dialogo-entrada"));
    await userEvent.type(t("dialogo-entrada"), "Mais uma");
    await userEvent.click(t("dialogo-ok"));
    await waitFor(() =>
      expect(t("dialogo-texto")).toHaveTextContent(`Já tem ${guardados.MAX_GUARDADOS} guardados`),
    );
    expect(await guardados.listar()).toHaveLength(guardados.MAX_GUARDADOS);
  });

  it("apagar remove-o da lista", async () => {
    await guardados.guardar(
      "Para apagar",
      {
        nome_saida: "",
        inicio: "1",
        fim: "1",
        digitos: "4",
        modo: "varios",
        por_ficheiro: "300",
        papel: "A4",
        margem: "5",
        prefixos: "",
        saltar: "",
        cor_serie: "",
        cor_numeros: "",
      },
      null,
      null,
    );
    abrir();
    await screen.findByTestId("upload-template");
    await userEvent.click(t("guardados-abrir"));
    await userEvent.click(await screen.findByTestId("guardados-apagar-Para apagar"));
    await userEvent.click(t("dialogo-ok")); // confirmar
    await waitFor(async () => expect(await guardados.listar()).toHaveLength(0));
  });

  /** Guarda o que está no ecrã com este nome e espera que tenha ficado. */
  async function guardarComo(nome: string) {
    await userEvent.click(t("guardados-guardar"));
    await userEvent.clear(t("dialogo-entrada"));
    await userEvent.type(t("dialogo-entrada"), nome);
    await userEvent.click(t("dialogo-ok"));
    await waitFor(() => expect(t("dialogo-texto")).toHaveTextContent("Guardado."));
    await userEvent.click(t("dialogo-ok"));
  }

  /** Outro dia, no mesmo browser: a sessão de antes já não existe. */
  async function outroDia() {
    cleanup();
    localStorage.removeItem("rifas.sessao");
    sessionStorage.clear();
    servidor = new ServidorFalso().instalar();
    abrir();
    await screen.findByTestId("upload-template");
  }

  async function usar(nome: string) {
    await userEvent.click(t("guardados-abrir"));
    await userEvent.click(await screen.findByTestId(`guardados-usar-${nome}`));
    await waitFor(() => expect(screen.queryByTestId("guardados-codigo-colar")).toBeNull());
  }

  const escrever = async (id: string, valor: string) => {
    await userEvent.clear(t(id));
    await userEvent.type(t(id), valor);
  };

  it("depois de recarregar a página ainda guarda o template e os algarismos da sessão", async () => {
    abrir();
    await carregarTemplate();
    await userEvent.upload(t("upload-algarismos"), ficheiro("digitos.png", "image/png"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("digitos.png"));
    cleanup();
    abrir(); // recarregou: a mesma sessão, nenhum ficheiro escolhido nesta página
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("Rifa Natal.pdf"));
    await guardarComo("B");
    const g = await guardados.obter("B");
    expect([g?.template?.name, g?.algarismos?.name]).toEqual(["Rifa Natal.pdf", "digitos.png"]);
    expect(await g?.template?.text()).toBe("bytes de Rifa Natal.pdf");
  });

  it("um desenho da galeria guarda-se com os algarismos dele, não com os que se tinham escolhido antes", async () => {
    URL.createObjectURL = vi.fn(() => "blob:previa"); // a pré-visualização da galeria
    URL.revokeObjectURL = vi.fn();
    abrir();
    await userEvent.upload(await screen.findByTestId("upload-algarismos"), ficheiro("meus.png", "image/png"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("meus.png"));
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    await userEvent.type(t("galeria-titulo"), "Rifa");
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("galeria"));
    await guardarComo("C");
    const g = await guardados.obter("C");
    expect(g?.template?.name).toMatch(/^galeria-/);
    expect(g?.algarismos?.name).toBe("galeria.pdf");
  });

  it("se não consegue ir buscar os ficheiros diz porquê e não guarda nada", async () => {
    abrir();
    await carregarTemplate();
    servidor.ficheirosErro = "Tente daqui a pouco.";
    await userEvent.click(t("guardados-guardar"));
    await escrever("dialogo-entrada", "D");
    await userEvent.click(t("dialogo-ok"));
    await waitFor(() => expect(t("dialogo-texto")).toHaveTextContent("Tente daqui a pouco."));
    expect(await guardados.listar()).toEqual([]);
  });

  it("repõe a quantidade de algarismos, as rifas por folha e as marcas numa sessão nova", async () => {
    servidor.respostaTemplate = umaRifa;
    abrir();
    await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("Rifa.pdf"));
    await waitFor(() => expect(t("algarismos")).toHaveValue("4"));
    await escrever("algarismos", "6");
    await escrever("porfolha", "2");
    await userEvent.click(t("marcas"));
    await userEvent.upload(t("upload-algarismos"), ficheiro("digitos.png", "image/png"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("digitos.png"));
    await guardarComo("A");
    await outroDia();
    servidor.respostaTemplate = umaRifa;
    await usar("A");
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("digitos.png"));
    await waitFor(() => {
      const c = servidor.chamadas("POST", /\/calcular$/).at(-1)?.corpo as Campos;
      expect([c?.digitos, c?.porfolha, c?.marcas]).toEqual(["6", "2", "1"]);
    });
    expect(t("algarismos")).toHaveValue("6");
    expect(t("porfolha")).toHaveValue("2");
    expect(t("marcas")).toBeChecked();
    await userEvent.upload(t("upload-template"), ficheiro("Outra.pdf")); // e um template diferente continua a trazer os seus
    await waitFor(() => expect(t("algarismos")).toHaveValue("4"));
  });

  it("um guardado antigo, sem as opções novas, deixa-as como estão no formulário", async () => {
    const antigo = guardados.opcoesDosCampos({ ...PADRAO, fim: "50", digitos: "5" });
    for (const k of ["porfolha", "marcas", "qr", "assinatura"] as const) delete antigo[k];
    expect(guardados.camposDasOpcoes(antigo)).not.toHaveProperty("marcas");
    await guardados.guardar("Antigo", antigo, ficheiro("Rifa.pdf"), null);
    servidor.respostaTemplate = umaRifa;
    abrir();
    await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("Primeira.pdf"));
    await userEvent.click(await screen.findByTestId("marcas"));
    await usar("Antigo");
    expect(t("algarismos")).toHaveValue("5");
    expect(t("marcas")).toBeChecked();
    expect(t("dialogo-texto")).toHaveTextContent("Escolha um ficheiro com os algarismos"); // só faltava um: diz-se qual
  });

  it("um código usado antes de carregar o template não perde os algarismos quando ele chega", async () => {
    servidor.codigosGuardados.set("gcd", {
      ...guardados.opcoesDosCampos({ ...PADRAO, digitos: "6", porfolha: "2" }),
      nome: "X",
    });
    servidor.respostaTemplate = umaRifa;
    abrir();
    await userEvent.click(await screen.findByTestId("guardados-abrir"));
    await userEvent.type(t("guardados-codigo-colar"), "gcd");
    await userEvent.click(t("guardados-codigo-usar"));
    await waitFor(() => expect(t("dialogo-texto")).toHaveTextContent("repostas"));
    await userEvent.click(t("dialogo-ok"));
    await userEvent.upload(t("upload-template"), ficheiro("Rifa.pdf"));
    // primeiro o template: o código já tinha escrito «2» e «6», e conferi-los antes de ele chegar não provava nada (#604)
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("1 bilhete"));
    await waitFor(() => expect(t("porfolha")).toHaveValue("2"));
    expect(t("algarismos")).toHaveValue("6");
  });
});
