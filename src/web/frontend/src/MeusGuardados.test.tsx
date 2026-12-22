import "fake-indexeddb/auto";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import * as guardados from "./guardados";
import { ProvedorI18n } from "./i18n";
import { esquecerAlgarismos } from "./memoria";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);
const ficheiro = (nome: string, tipo = "application/pdf") => new File(["%PDF-1.4 x"], nome, { type: tipo });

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
    // as chaves de i18n desta funcionalidade ainda não têm tradução (de propósito: entram no PR final, docs/PLANO_GUARDADOS.md
    // §10); o texto do aviso é por isso a própria chave (traduzir() cai nela quando não a encontra) - o que importa aqui é
    // que o limite recusou o guardado a mais, não o texto em si.
    await waitFor(() => expect(t("dialogo-texto")).toHaveTextContent("web_guardados_limite"));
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
});
