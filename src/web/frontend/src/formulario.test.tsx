import { fireEvent, render, screen, waitFor } from "@testing-library/react";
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

describe("a sessão perde-se com a página aberta (issue #443)", () => {
  const HORA = 3_600_000; // a validade do servidor simulado
  const consultas = () => servidor.chamadas("GET", /^\/api\/sessoes\/\w+\?/);
  const voltarAoSeparador = () => document.dispatchEvent(new Event("visibilitychange"));
  const passar = (ms: number) => {
    const agora = Date.now() + ms;
    vi.spyOn(Date, "now").mockImplementation(() => agora);
  };
  afterEach(() => {
    vi.useRealTimers();
    vi.restoreAllMocks();
  });

  it("sem ficheiros: o resumo segue com uma sessão nova, sem avisos", async () => {
    abrir();
    await waitFor(() => expect(t("resumo")).toHaveTextContent("1000 números"));
    servidor.sessoes.clear();
    await escrever("ate", "50");
    await waitFor(() => expect(t("resumo")).toHaveTextContent("50 números"));
    expect(screen.queryByTestId("sessao-perdida")).toBeNull();
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
  });

  it("com ficheiros: mudar um campo basta para o passo 1 dizer que é preciso carregá-los outra vez", async () => {
    await preencher();
    servidor.sessoes.clear();
    await escrever("ate", "50");
    expect(await screen.findByTestId("sessao-perdida")).toHaveTextContent("A sessão expirou");
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
  });

  it("passado o prazo, voltar ao separador tira a ligação de descarga que já não funciona", async () => {
    await preencher();
    servidor.passos = [
      {
        estado: "ok",
        feitas: 1,
        total: 1,
        texto: "Pronto",
        cor: "ok",
        registo: [],
        proximo: 0,
        entrega: { tipo: "pdf", nome: "Rifa.pdf", url: "/x", ficheiros: ["Rifa.pdf"], total: 1 },
        erro: "",
      },
    ];
    await userEvent.upload(t("upload-algarismos"), ficheiro("digitos.pdf"));
    await waitFor(() => expect(t("gerar")).toBeEnabled());
    await userEvent.click(t("gerar"));
    await screen.findByTestId("descarregar");
    const antes = consultas().length;
    voltarAoSeparador(); // ainda dentro do prazo: não se pergunta, porque perguntar renovava a sessão
    expect(consultas()).toHaveLength(antes);
    servidor.sessoes.clear();
    passar(HORA + 5 * 60_000);
    voltarAoSeparador();
    await waitFor(() => expect(screen.queryByTestId("descarregar")).toBeNull());
    expect(t("sessao-perdida")).toBeInTheDocument();
    expect(consultas()).toHaveLength(antes + 1);
  });

  it("quem está a escrever não vê o aviso «vai expirar»; quem para, vê (issue #474)", async () => {
    vi.useFakeTimers({ toFake: ["setInterval", "clearInterval", "Date"] });
    abrir();
    await vi.waitFor(() => expect(t("resumo")).toHaveTextContent("1000 números"));
    for (const ate of ["50", "60", "70"]) {
      await vi.advanceTimersByTimeAsync(HORA / 2);
      expect(screen.queryByTestId("aviso-sessao")).toBeNull();
      fireEvent.change(t("ate"), { target: { value: ate } });
      await vi.waitFor(() => expect(t("resumo")).toHaveTextContent(`${ate} números`));
    }
    await vi.advanceTimersByTimeAsync(HORA - 4 * 60_000);
    expect(t("aviso-sessao")).toBeInTheDocument();
  });

  it("no fim do prazo pergunta sozinha, uma só vez, mesmo sem resposta; e só depois de o servidor a ter apagado", async () => {
    vi.useFakeTimers({ toFake: ["setInterval", "clearInterval", "Date"] });
    abrir();
    await vi.waitFor(() => expect(t("resumo")).toHaveTextContent("1000 números"));
    vi.stubGlobal(
      "fetch",
      vi.fn((url: string, init?: RequestInit) => {
        void servidor.manejar(url, init);
        return Promise.reject(new TypeError("Failed to fetch"));
      }),
    );
    const antes = consultas().length;
    await vi.advanceTimersByTimeAsync(HORA + 60_000); // a limpeza do servidor corre de minuto a minuto: antes dela, perguntar renovava
    expect(consultas()).toHaveLength(antes);
    await vi.advanceTimersByTimeAsync(10 * 60_000);
    expect(consultas()).toHaveLength(antes + 1);
  });

  it("carregar outra vez o mesmo ficheiro não troca o que se escreveu, nem depois de recarregar a página", async () => {
    const pagina = await preencher();
    servidor.sessoes.clear();
    await escrever("ate", "50");
    await screen.findByTestId("sessao-perdida");
    await waitFor(() => expect(sessionStorage.getItem("rifas.sessao")).toBe("sessao2"));
    pagina.unmount();
    abrir();
    await waitFor(() => expect(t("prefixos")).toHaveValue("A-"));
    await userEvent.upload(t("upload-template"), ficheiro("Rifa.pdf"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
    expect(t("algarismos")).toHaveValue("6");
    expect(t("prefixos")).toHaveValue("A-");
  });

  it("outro ficheiro continua a trazer os seus algarismos", async () => {
    await preencher();
    await userEvent.upload(t("upload-template"), ficheiro("Outra.pdf"));
    await waitFor(() => expect(t("algarismos")).toHaveValue("4"));
  });

  it("«Limpar tudo» seguido do mesmo ficheiro repõe os valores do modelo", async () => {
    await preencher();
    await userEvent.click(t("limpar"));
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(t("nome")).toHaveValue(""));
    await escrever("algarismos", "7");
    await userEvent.upload(t("upload-template"), ficheiro("Rifa.pdf"));
    await waitFor(() => expect(t("algarismos")).toHaveValue("4"));
  });
});
