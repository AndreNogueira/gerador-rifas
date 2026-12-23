import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);
const ficheiro = (nome: string) => new File(["%PDF-1.4 x"], nome, { type: "application/pdf" });

function abrir() {
  return render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

async function escrever(id: string, valor: string) {
  await userEvent.clear(t(id));
  await userEvent.type(t(id), valor);
}

/** Um pedido com tudo o que se perdia ao recarregar. */
async function preencher() {
  const pagina = abrir();
  await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("Rifa.pdf"));
  await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
  await waitFor(() => expect(t("algarismos")).toHaveValue("4"));
  await escrever("nome", "Rifa Secreta");
  await escrever("prefixos", "A-");
  await escrever("saltar", "13");
  await escrever("algarismos", "6"); // mudado à mão: o template diz 4
  await waitFor(() => expect(t("resumo")).toHaveTextContent("999 números"));
  return pagina;
}

beforeEach(() => {
  localStorage.clear();
  window.history.pushState(null, "", "/criar");
  servidor = new ServidorFalso().instalar();
});
afterEach(() => vi.unstubAllGlobals());

describe("recarregar a página (issue #295)", () => {
  it("a mesma sessão fica com os campos todos e o mesmo resumo; o nome nunca vai para o localStorage", async () => {
    (await preencher()).unmount();
    abrir();
    await waitFor(() => expect(t("prefixos")).toHaveValue("A-"));
    expect(t("saltar")).toHaveValue("13");
    expect(t("nome")).toHaveValue("Rifa Secreta");
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("Rifa.pdf"));
    await waitFor(() => expect(t("resumo")).toHaveTextContent("999 números"));
    expect(t("algarismos")).toHaveValue("6"); // o template é o mesmo: não se repõe o 4
    expect(JSON.stringify({ ...localStorage })).not.toContain("Secreta");
  });

  it("uma sessão nova começa limpa", async () => {
    (await preencher()).unmount();
    servidor.sessoes.clear(); // o servidor perdeu-a
    abrir();
    await screen.findByTestId("sessao-perdida");
    await waitFor(() => expect(t("resumo")).toHaveTextContent("1000 números"));
    for (const campo of ["nome", "prefixos", "saltar"]) expect(t(campo)).toHaveValue("");
    expect(JSON.stringify({ ...sessionStorage })).not.toContain("Secreta");
  });

  it("uma ligação partilhada ganha a tudo o que lá estava", async () => {
    (await preencher()).unmount();
    window.history.pushState(null, "", "/criar?de=1&ate=20&pre=B-");
    abrir();
    await waitFor(() => expect(t("resumo")).toHaveTextContent("20 números"));
    expect(t("prefixos")).toHaveValue("B-");
    expect(t("saltar")).toHaveValue("");
    expect(t("nome")).toHaveValue("");
  });

  it("o que se escreve antes de a sessão chegar não é trocado pelo que estava guardado", async () => {
    (await preencher()).unmount();
    let soltar = () => {};
    const porta = new Promise<void>((r) => {
      soltar = r;
    });
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url: string, init?: RequestInit) => {
        if (url.startsWith("/api/sessoes")) await porta;
        return servidor.manejar(url, init);
      }),
    );
    abrir();
    await userEvent.type(await screen.findByTestId("nome"), "Outra");
    soltar();
    await waitFor(() => expect(t("prefixos")).toHaveValue("A-"));
    expect(t("nome")).toHaveValue("Outra");
  });

  it("«Limpar tudo» apaga também o que ficou para recarregar", async () => {
    const pagina = await preencher();
    await userEvent.click(t("limpar"));
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(t("nome")).toHaveValue(""));
    expect(JSON.stringify({ ...sessionStorage })).not.toContain("Secreta");
    pagina.unmount();
    abrir();
    await waitFor(() => expect(t("resumo")).toHaveTextContent("1000 números"));
    expect(t("prefixos")).toHaveValue("");
  });
});
