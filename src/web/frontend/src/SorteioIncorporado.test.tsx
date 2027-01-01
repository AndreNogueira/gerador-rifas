import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { SorteioIncorporado } from "./SorteioIncorporado";
import { ServidorFalso } from "./servidor-falso";

const t = (id: string) => screen.getByTestId(id);
const saidos = (id: string) => Array.from(t(id).querySelectorAll("li")).map((l) => l.textContent);

let servidor: ServidorFalso;
beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
});
afterEach(() => vi.unstubAllGlobals());

function incorporar(resto: string) {
  cleanup();
  window.history.pushState({}, "", `/sorteio-incorporado${resto}`);
  return render(
    <ProvedorI18n>
      <SorteioIncorporado />
    </ProvedorI18n>,
  );
}

/** Abre `/sorteio<resto>`, carrega em «Pôr no meu site» e devolve a `<iframe>` que o código dá, lida como HTML. */
async function codigoDaPagina(resto = "") {
  cleanup();
  window.history.pushState({}, "", `/sorteio${resto}`);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  await userEvent.click(await screen.findByTestId("sorteio-site"));
  const caixa = document.createElement("div");
  caixa.innerHTML = (t("sorteio-site-codigo") as HTMLTextAreaElement).value;
  expect(caixa.children).toHaveLength(1);
  return caixa.querySelector("iframe") as HTMLIFrameElement;
}

describe("o sorteio para pôr noutros sites (#512)", () => {
  it.each([
    ["uma só semente", "?de=1&ate=100&n=3&s=semente-um", ["29", "38", "74"]],
    [
      "de 2 em 2, com saltos",
      "?ps=2&de=1&ate=1000&n=5&s=semente-um&x=13",
      ["663", "443", "191", "207", "309"],
    ],
    [
      "com aspas e sinais no código",
      `?de=1&ate=7&n=1&s=${encodeURIComponent(`"><b a='1'>&amp;`)}&x=1-6`,
      ["7"],
    ],
  ])("o código da página mostra o mesmo sorteio: %s", async (_, pesquisa, numeros) => {
    const iframe = await codigoDaPagina(pesquisa);
    await waitFor(() => expect(saidos("sorteio-resultado")).toEqual(numeros));
    const { origin, pathname, search, hash } = new URL(iframe.src);
    expect(origin + pathname).toBe(`${window.location.origin}/sorteio-incorporado`);
    expect(search).toMatch(/^\?lingua=pt&/);
    expect(iframe.title).toBe("Sorteio");
    incorporar(search + hash);
    await screen.findByTestId("incorporado-resultado");
    expect(saidos("incorporado-resultado")).toEqual(numeros);
    expect(screen.queryAllByRole("textbox")).toEqual([]); // já feito: só para ver
  });

  it("vários prémios, cada um com o seu código, e a ligação para os confirmar", async () => {
    const iframe = await codigoDaPagina("?ps=2&de=1&ate=5&p=a&p=b&p=c");
    const numeros = saidos("sorteio-resultado");
    incorporar(new URL(iframe.src).search);
    expect(saidos((await screen.findByTestId("incorporado-resultado")).dataset.testid as string)).toEqual(
      numeros,
    );
    expect(t("incorporado-dados")).toHaveTextContent("Código público do prémio 3c");
    expect(t("incorporado-conferir")).toHaveAttribute("href", "/sorteio?ps=2&de=1&ate=5&p=a&p=b&p=c");
  });

  it("com uma lista de vendidos mostra a impressão digital; se a lista não cabe, não há código", async () => {
    cleanup();
    window.history.pushState({}, "", "/sorteio");
    render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
    await userEvent.click(await screen.findByTestId("sorteio-usa-lista"));
    await userEvent.click(screen.getByLabelText("Ou cole aqui os números"));
    await userEvent.paste("3 14 15 35 65 79 89 92");
    await userEvent.clear(t("sorteio-n"));
    await userEvent.type(t("sorteio-n"), "3");
    await userEvent.type(t("sorteio-semente"), "semente-um");
    await userEvent.click(t("sorteio-sortear"));
    expect(saidos("sorteio-resultado")).toEqual(["65", "14", "79"]); // o vetor de docs/SORTEIO.md
    await userEvent.click(t("sorteio-site"));
    const codigo = (t("sorteio-site-codigo") as HTMLTextAreaElement).value;
    const endereco = new URL(codigo.match(/src="([^"]+)"/)?.[1]?.replaceAll("&amp;", "&") ?? "");
    incorporar(endereco.search + endereco.hash);
    await screen.findByTestId("incorporado-prova");
    expect(saidos("incorporado-resultado")).toEqual(["65", "14", "79"]);
    incorporar(endereco.search); // sem a lista, que ia depois do «#»
    expect(await screen.findByTestId("incorporado-erro")).toHaveTextContent("incompleta ou foi alterada");
    expect(screen.queryByTestId("incorporado-resultado")).toBeNull();
  });

  it.each([
    ["sem quantos", "?de=1&ate=100&s=abc"],
    ["saltos que não se leem", "?de=1&ate=100&n=1&s=abc&x=treze"],
    ["passo que não serve", "?ps=0&de=1&ate=100&n=1&s=abc"],
    ["código grande demais", `?de=1&ate=100&n=1&s=${"a".repeat(201)}`],
    ["intervalo ao contrário", "?de=100&ate=1&n=1&s=abc"],
    ["um prémio sem código", "?de=1&ate=100&p=a&p="],
  ])("um endereço cortado ou mexido nunca mostra um resultado: %s", async (_, pesquisa) => {
    incorporar(pesquisa);
    expect(await screen.findByTestId("incorporado-erro")).toBeInTheDocument();
    expect(screen.queryByTestId("incorporado-resultado")).toBeNull();
    expect(screen.queryByTestId("incorporado-conferir")).toBeNull();
  });

  it("sem sorteio feito, o código dá um sorteio por preencher que qualquer visitante usa", async () => {
    const iframe = await codigoDaPagina();
    const { search } = new URL(iframe.src);
    expect(search).toBe("?lingua=pt");
    incorporar(search);
    await userEvent.click(await screen.findByTestId("incorporado-sortear"));
    expect(t("incorporado-erro")).toHaveTextContent("código público do sorteio");
    await userEvent.type(t("incorporado-semente"), "semente-um");
    await userEvent.clear(t("incorporado-n"));
    await userEvent.type(t("incorporado-n"), "3");
    await userEvent.click(t("incorporado-sortear"));
    expect(saidos("incorporado-resultado")).toEqual(["29", "38", "74"]);
    expect(t("incorporado-conferir")).toHaveAttribute("href", "/sorteio?de=1&ate=100&n=3&s=semente-um");
    expect(window.location.search).toBe("?lingua=pt"); // o endereço não muda
    await userEvent.type(t("incorporado-x"), "29");
    expect(screen.queryByTestId("incorporado-resultado")).toBeNull(); // os dados já não são os do resultado
  });

  it("segue a língua de `?lingua=` sem mudar de endereço, e todas as ligações abrem noutro separador", async () => {
    incorporar("?lingua=en&de=1&ate=100&n=3&s=semente-um");
    await screen.findByTestId("incorporado-resultado");
    expect(document.documentElement.lang).toBe("en");
    expect(window.location.pathname).toBe("/sorteio-incorporado");
    const ligacoes = screen.getAllByRole("link");
    expect(ligacoes.map((a) => a.getAttribute("href"))).toEqual([
      "/en/sorteio?de=1&ate=100&n=3&s=semente-um",
      "/en",
    ]);
    for (const a of ligacoes) expect(a).toHaveAttribute("target", "_blank");
  });

  it("não lê nem guarda nada no aparelho, e só pede os textos ao servidor", async () => {
    const espiar = ["getItem", "setItem"].map((m) => vi.spyOn(Storage.prototype, m as "getItem"));
    const ler = vi.spyOn(Document.prototype, "cookie", "get");
    const escrever = vi.spyOn(Document.prototype, "cookie", "set");
    incorporar("?lingua=pt&de=1&ate=100&n=3&s=semente-um");
    await screen.findByTestId("incorporado-resultado");
    for (const e of [...espiar, ler, escrever]) {
      expect(e).not.toHaveBeenCalled();
      e.mockRestore();
    }
    expect([...new Set(servidor.pedidos.map((p) => `${p.metodo} ${p.url}`))].sort()).toEqual([
      "GET /api/linguas",
      "GET /api/textos/pt",
    ]);
  });
});
