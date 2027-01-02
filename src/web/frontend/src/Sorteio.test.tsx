import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

const t = (id: string) => screen.getByTestId(id);

let servidor: ServidorFalso;

beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  URL.createObjectURL = vi.fn(() => "blob:cartao");
  URL.revokeObjectURL = vi.fn();
});
afterEach(() => vi.unstubAllGlobals());

function abrir(url = "/sorteio") {
  window.history.pushState({}, "", url);
  return render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

const sorteados = () => Array.from(t("sorteio-resultado").querySelectorAll("li")).map((l) => l.textContent);

describe("página do sorteio (M7)", () => {
  it("sorteia com a semente e dá os números de referência; o título do separador é «Sorteio»", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("sorteio-semente"), "semente-um");
    await userEvent.clear(t("sorteio-n"));
    await userEvent.type(t("sorteio-n"), "3");
    await userEvent.click(t("sorteio-sortear"));
    expect(sorteados()).toEqual(["29", "38", "74"]); // os mesmos vetores de tests/test_sorteio.py
    await waitFor(() => expect(document.title).toBe("Sorteio | Gerador de Rifas"));
    expect(window.location.search).toContain("s=semente-um"); // o endereço repete o sorteio
  });

  it("o resultado entra numa região viva que já lá estava, e o foco fica no botão (#335)", async () => {
    abrir();
    const regiao = await screen.findByTestId("sorteio-anuncio");
    expect(regiao).toHaveAttribute("role", "status");
    expect(regiao).toBeEmptyDOMElement();
    await userEvent.type(t("sorteio-semente"), "abc");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-anuncio")).toBe(regiao);
    expect(regiao).toHaveTextContent(new RegExp(`^Números sorteados.*${sorteados()[0]}$`));
    expect(regiao.querySelector("button, input, select")).toBeNull(); // só o título e os números são lidos
    expect(t("sorteio-sortear")).toHaveFocus();
    const antes = t("sorteio-resultado");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-resultado")).not.toBe(antes); // sortear o mesmo outra vez volta a anunciar
  });

  it("com «De» vazio não há sorteio, nem com um prémio de cada vez (#399)", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("sorteio-semente"), "abc");
    await userEvent.clear(t("sorteio-de"));
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("Escolha um intervalo");
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
    await userEvent.click(t("sorteio-modo-premios"));
    await userEvent.type(t("sorteio-premio-0-semente"), "abc");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("Escolha um intervalo");
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
  });

  it("numa rifa numerada de 2 em 2 só saem números que existem, e a ligação repete-o (#503)", async () => {
    abrir("/sorteio?de=1&ate=1000&n=5&x=13");
    await userEvent.clear(await screen.findByRole("textbox", { name: "De quanto em quanto" }));
    await userEvent.type(t("sorteio-passo"), "2");
    await userEvent.type(t("sorteio-semente"), "semente-um");
    await userEvent.click(t("sorteio-sortear"));
    const certos = ["663", "443", "191", "207", "309"]; // o vetor de tests/test_passo_e_sufixo.py
    expect(sorteados()).toEqual(certos);
    const pesquisa = window.location.search;
    expect(pesquisa).toMatch(/^\?ps=2&/); // à frente: uma ligação cortada continua a dizê-lo
    cleanup();
    abrir(`/sorteio${pesquisa}`);
    await waitFor(() => expect(sorteados()).toEqual(certos));
    expect(t("sorteio-passo")).toHaveValue("2");
    await userEvent.clear(t("sorteio-passo"));
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull(); // mudou o que entra: o resultado já não vale
    await userEvent.click(t("sorteio-sortear"));
    expect(window.location.search).not.toContain("ps=");
  });

  it("os vários prémios também contam de 2 em 2, e um passo que não serve avisa em vez de sortear entre todos (#503)", async () => {
    abrir("/sorteio?ps=2&de=1&ate=5&p=a&p=b&p=c");
    await waitFor(() => expect([...sorteados()].sort()).toEqual(["1", "3", "5"]));
    cleanup();
    abrir("/sorteio?ps=0&de=1&ate=100&n=1&s=abc");
    expect(await screen.findByTestId("sorteio-erro")).toHaveTextContent(
      "escreva um número inteiro de 1 a 1000",
    );
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
  });

  it("os números a saltar não saem", async () => {
    abrir();
    await userEvent.clear(await screen.findByTestId("sorteio-ate"));
    await userEvent.type(t("sorteio-ate"), "7");
    await userEvent.type(t("sorteio-x"), "1-6");
    await userEvent.type(t("sorteio-semente"), "x");
    await userEvent.click(t("sorteio-sortear"));
    expect(sorteados()).toEqual(["7"]);
  });

  it("uma ligação partilhada repete logo o sorteio, e o resultado é o mesmo", async () => {
    abrir("/sorteio?de=1&ate=1000&n=5&s=drand%3A5000000%3Aabcdef");
    await screen.findByTestId("sorteio-resultado");
    expect(sorteados()).toEqual(["401", "161", "907", "932", "644"]);
    expect(t("sorteio-semente")).toHaveValue("drand:5000000:abcdef");
  });

  it("avisa o que falta ou não serve, sem sortear", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("código público do sorteio");
    await userEvent.type(t("sorteio-semente"), "s");
    await userEvent.clear(t("sorteio-n"));
    await userEvent.type(t("sorteio-n"), "500");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("intervalo válido");
    await userEvent.clear(t("sorteio-n"));
    await userEvent.type(t("sorteio-n"), "1");
    await userEvent.type(t("sorteio-x"), "abc");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("«Saltar»");
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
  });

  it.each([
    ["/sorteio", "até 1 000 000 números"],
    ["/en/sorteio", "até 1,000,000 números"],
  ])("em %s, o limite de números escreve-se como nessa língua (#337)", async (url, texto) => {
    abrir(url);
    await userEvent.type(await screen.findByTestId("sorteio-semente"), "s");
    await userEvent.clear(t("sorteio-n"));
    await userEvent.type(t("sorteio-n"), "500");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent(texto);
  });

  it("a semente do drand preenche o campo; se falhar avisa", async () => {
    abrir();
    const fetchOriginal = globalThis.fetch;
    vi.stubGlobal("fetch", (url: string, init?: RequestInit) =>
      url === "https://api.drand.sh/public/latest"
        ? Promise.resolve(new Response(JSON.stringify({ round: 123, randomness: "abc123" }), { status: 200 }))
        : fetchOriginal(url, init),
    );
    await userEvent.click(await screen.findByTestId("sorteio-drand"));
    await waitFor(() => expect(t("sorteio-semente")).toHaveValue("drand:123:abc123"));
    vi.stubGlobal("fetch", () => Promise.reject(new TypeError("sem rede")));
    await userEvent.click(t("sorteio-drand"));
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("código do drand");
  });

  it("ir buscar o código ao drand é o caminho principal: vem antes do campo, em destaque até haver código (#375)", async () => {
    abrir();
    const botao = await screen.findByTestId("sorteio-drand");
    expect(screen.getByLabelText("Código público do sorteio")).toBe(t("sorteio-semente"));
    expect(botao.compareDocumentPosition(t("sorteio-semente"))).toBe(Node.DOCUMENT_POSITION_FOLLOWING);
    expect(t("sorteio-semente")).toHaveAccessibleDescription(/Um código que ninguém escolhe/);
    expect(botao).not.toHaveClass("secundario");
    await userEvent.type(t("sorteio-semente"), "abc");
    expect(botao).toHaveClass("secundario");
  });

  it("com uma ronda anunciada pede essa, e o resultado diz a ronda e a hora (#615)", async () => {
    const pedidos: string[] = [];
    abrir("/sorteio");
    const botao = await screen.findByTestId("sorteio-drand");
    const real = window.fetch;
    vi.stubGlobal("fetch", async (url: string, init?: RequestInit) => {
      if (!String(url).startsWith("https://api.drand.sh")) return real(url, init);
      pedidos.push(String(url));
      return new Response(JSON.stringify({ round: 12345, randomness: "abc" }));
    });
    await userEvent.type(t("drand-ronda"), "12345");
    await userEvent.click(botao);
    await waitFor(() => expect(t("sorteio-semente")).toHaveValue("drand:12345:abc"));
    expect(pedidos).toEqual(["https://api.drand.sh/public/12345"]);
    await userEvent.click(t("sorteio-sortear"));
    expect(await screen.findByTestId("sorteio-ronda")).toHaveTextContent("Ronda 12345 do drand, publicada a");
  });

  it("uma ronda que ainda não saiu não se pede, e diz-se quando voltar (#615)", async () => {
    abrir("/sorteio");
    const botao = await screen.findByTestId("sorteio-drand");
    await userEvent.type(t("drand-ronda"), "999999999");
    await userEvent.click(botao);
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("ainda não saiu");
    expect(t("sorteio-semente")).toHaveValue("");
  });

  it("junto ao botão do drand avisa-se que liga a um serviço externo, que recebe o IP (#382)", async () => {
    abrir("/sorteio");
    const botao = await screen.findByTestId("sorteio-drand");
    expect(botao).toHaveAccessibleDescription(
      /api\.drand\.sh, um serviço externo, que recebe o seu endereço IP/,
    );
    expect(t("sorteio-drand-aviso").compareDocumentPosition(botao)).toBe(Node.DOCUMENT_POSITION_FOLLOWING);
    await userEvent.click(t("sorteio-modo-premios"));
    expect(t("sorteio-premio-0-drand")).toHaveAccessibleDescription(/api\.drand\.sh/);
  });

  it("remover um prémio enquanto o código de outro está a chegar não o põe no prémio errado (#461)", async () => {
    let chegar = () => {};
    const espera = new Promise<void>((ok) => {
      chegar = ok;
    });
    const original = globalThis.fetch;
    vi.stubGlobal("fetch", async (url: string, init?: RequestInit) => {
      if (url !== "https://api.drand.sh/public/latest") return original(url, init);
      await espera;
      return new Response(JSON.stringify({ round: 7, randomness: "ff" }));
    });
    abrir();
    await userEvent.click(await screen.findByTestId("sorteio-modo-premios"));
    await userEvent.click(t("sorteio-premio-mais"));
    await userEvent.click(t("sorteio-premio-mais"));
    for (const [i, v] of ["um", "dois", "três"].entries())
      await userEvent.type(t(`sorteio-premio-${i}-semente`), v);
    await userEvent.click(t("sorteio-premio-1-drand"));
    await userEvent.click(t("sorteio-premio-0-remover"));
    chegar();
    await waitFor(() => expect(t("sorteio-premio-0-semente")).toHaveValue("drand:7:ff"));
    expect(t("sorteio-premio-1-semente")).toHaveValue("três");
  });

  it("com vários prémios, cada um vai buscar o seu código ao drand (#375)", async () => {
    abrir("/sorteio?de=1&ate=100");
    await userEvent.click(await screen.findByTestId("sorteio-modo-premios"));
    await userEvent.click(t("sorteio-premio-mais"));
    const fetchOriginal = globalThis.fetch;
    vi.stubGlobal("fetch", (url: string, init?: RequestInit) =>
      url === "https://api.drand.sh/public/latest"
        ? Promise.resolve(new Response(JSON.stringify({ round: 9, randomness: "ff" }), { status: 200 }))
        : fetchOriginal(url, init),
    );
    await userEvent.click(t("sorteio-premio-1-drand"));
    await waitFor(() => expect(t("sorteio-premio-1-semente")).toHaveValue("drand:9:ff"));
    expect(t("sorteio-premio-0-semente")).toHaveValue("");
  });

  it("«Copiar ligação» copia o endereço que repete o sorteio", async () => {
    const escrever = vi.fn().mockResolvedValue(undefined);
    Object.defineProperty(navigator, "clipboard", { value: { writeText: escrever }, configurable: true });
    abrir("/sorteio?de=1&ate=100&n=2&s=abc&x=13");
    await userEvent.click(await screen.findByTestId("sorteio-copiar"));
    await waitFor(() => expect(escrever).toHaveBeenCalledTimes(1));
    const ligacao = new URL(escrever.mock.calls[0]?.[0] as string);
    expect(ligacao.pathname).toBe("/sorteio");
    expect(Object.fromEntries(ligacao.searchParams)).toEqual({
      de: "1",
      ate: "100",
      n: "2",
      s: "abc",
      x: "13",
    });
  });

  // #330: a ligação sai dos valores que deram o resultado; mudar os dados tira o resultado do ecrã
  const abrirACopiar = (url: string) => {
    const escrever = vi.fn().mockResolvedValue(undefined);
    Object.defineProperty(navigator, "clipboard", { value: { writeText: escrever }, configurable: true });
    const vista = abrir(url);
    return { escrever, fechar: vista.unmount };
  };

  it.each([
    ["mudar «até»", () => userEvent.type(t("sorteio-ate"), "7")],
    ["mudar quantos", () => userEvent.type(t("sorteio-n"), "0")],
    ["mudar os que se saltam", () => userEvent.type(t("sorteio-x"), "1")],
    ["mudar a semente", () => userEvent.type(t("sorteio-semente"), "z")],
    ["ligar «vários prémios»", () => userEvent.click(t("sorteio-modo-premios"))],
  ])("%s sem sortear outra vez tira o resultado e o cartão do vencedor", async (_nome, mexer) => {
    abrir("/sorteio?de=1&ate=500&n=1&s=loto");
    await screen.findByTestId("sorteio-resultado");
    await mexer();
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
    expect(screen.queryByTestId("sorteio-copiar")).toBeNull();
    expect(screen.queryByTestId("sorteio-cartao")).toBeNull();
  });

  it.each([
    ["mudar a semente de um prémio", () => userEvent.type(t("sorteio-premio-0-semente"), "z")],
    ["remover um prémio", () => userEvent.click(t("sorteio-premio-0-remover"))],
    ["acrescentar um prémio", () => userEvent.click(t("sorteio-premio-mais"))],
    ["voltar a uma só semente", () => userEvent.click(t("sorteio-modo-premios"))],
  ])("com vários prémios, %s tira o resultado", async (_nome, mexer) => {
    abrir("/sorteio?de=1&ate=100&p=a&p=b");
    await screen.findByTestId("sorteio-resultado");
    await mexer();
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
  });

  it.each([
    ["uma semente", "/sorteio?de=1&ate=500&n=3&s=loto+21%2F12+04+11+23&x=13"],
    ["vários prémios", "/sorteio?de=1&ate=100&x=13&p=a&p=b%26c&p=d"],
  ])("abrir a ligação copiada dá o resultado que estava no ecrã (%s)", async (_nome, url) => {
    const { escrever, fechar } = abrirACopiar(url);
    await screen.findByTestId("sorteio-resultado");
    // mexer nos campos e sortear outra vez: a ligação é a do sorteio novo, seja como for que os números se escreveram
    await userEvent.clear(t("sorteio-ate"));
    await userEvent.type(t("sorteio-ate"), " 1e3 ");
    await userEvent.clear(t("sorteio-x"));
    await userEvent.type(t("sorteio-x"), "13 , 100 - 110,");
    await userEvent.click(t("sorteio-sortear"));
    const noEcra = sorteados();
    await userEvent.click(t("sorteio-copiar"));
    await waitFor(() => expect(escrever).toHaveBeenCalledTimes(1));
    fechar();
    const ligacao = new URL(escrever.mock.calls[0]?.[0] as string);
    abrir(ligacao.pathname + ligacao.search);
    await screen.findByTestId("sorteio-resultado");
    expect(sorteados()).toEqual(noEcra);
  });

  it("«Partilhar resultado» só aparece com resultado e leva os números e a ligação que os repete (#352)", async () => {
    abrir("/sorteio?de=1&ate=100&n=3&x=13");
    await screen.findByTestId("sorteio-sortear");
    expect(screen.queryByTestId("partilhar-resultado")).toBeNull();
    // o do cabeçalho dá a página do sorteio, sem os dados escritos
    await userEvent.click(t("partilhar-abrir-topo"));
    const doTopo = document.querySelector("#partilhar-lista-topo [data-testid=partilhar-whatsapp]");
    expect(decodeURIComponent(doTopo?.getAttribute("href") ?? "")).toMatch(/\/sorteio$/);
    await userEvent.click(t("partilhar-abrir-topo"));
    await userEvent.type(t("sorteio-semente"), "semente-um");
    expect(screen.queryByTestId("partilhar-resultado")).toBeNull(); // escrita, mas ainda por sortear
    await userEvent.click(t("sorteio-sortear"));
    const numeros = sorteados();
    await userEvent.click(screen.getByRole("button", { name: "Partilhar resultado" }));
    const wa = decodeURIComponent(t("partilhar-whatsapp").getAttribute("href") ?? "");
    expect(wa).toContain(
      `Números sorteados: ${numeros.join(", ")}. Confirme aqui: ${window.location.origin}/sorteio?`,
    );
    const ligacao = new URL(wa.slice(wa.indexOf(window.location.origin)));
    cleanup();
    abrir(ligacao.pathname + ligacao.search);
    await screen.findByTestId("sorteio-resultado");
    expect(sorteados()).toEqual(numeros);
  });

  it("«Ler em voz alta» fala o resultado (Web Speech API); sem suporte, o botão nem aparece", async () => {
    const falar = vi.fn();
    const cancelar = vi.fn();
    vi.stubGlobal("speechSynthesis", { speak: falar, cancel: cancelar });
    vi.stubGlobal(
      "SpeechSynthesisUtterance",
      class {
        text: string;
        lang = "";
        constructor(texto: string) {
          this.text = texto;
        }
      },
    );
    abrir("/sorteio?de=1&ate=100&n=2&s=abc&x=13");
    await userEvent.click(await screen.findByTestId("sorteio-ler-voz"));
    expect(cancelar).toHaveBeenCalledTimes(1);
    expect(falar).toHaveBeenCalledTimes(1);
    const falado = falar.mock.calls[0]?.[0] as { text: string };
    expect(falado.text).toContain(sorteados().join(", "));
  });

  it("sem Web Speech API no browser, o botão «Ler em voz alta» não aparece", async () => {
    // o jsdom dos testes nao define speechSynthesis por omissao: e exatamente o caso sem suporte
    abrir("/sorteio?de=1&ate=100&n=2&s=abc&x=13");
    await screen.findByTestId("sorteio-resultado");
    expect(screen.queryByTestId("sorteio-ler-voz")).toBeNull();
  });

  it("liga ao guia, que traz a folha do método para juntar ao pedido de autorização (#310)", async () => {
    abrir();
    expect(await screen.findByTestId("sorteio-guia")).toHaveAttribute("href", "/sorteio-de-rifa-verificavel");
  });

  it("B11.4: faz o cartão do vencedor com o prémio e o número já escolhido; sem evento, não há campo de evento", async () => {
    abrir("/sorteio?de=1&ate=100&n=2&s=abc&x=13");
    await screen.findByTestId("sorteio-resultado");
    expect(screen.queryByTestId("cartao-evento")).toBeNull(); // sem VERIFICACAO_CHAVE no servidor (publico.qr = false)
    await userEvent.type(t("cartao-premio"), "Cabaz de Natal");
    await userEvent.click(t("sorteio-cartao-descarregar"));
    await waitFor(() =>
      expect(servidor.pedidos.some((p) => p.url === "/api/cartao-vencedor.pdf")).toBe(true),
    );
    const pedido = servidor.pedidos.find((p) => p.url === "/api/cartao-vencedor.pdf")?.corpo as {
      premio: string;
      numero: string;
    };
    expect(pedido.premio).toBe("Cabaz de Natal");
    expect(pedido.numero).toBe(sorteados()[0]);
  });

  it("B11.4: com mais de um número sorteado, pode escolher qual vai no cartão", async () => {
    abrir("/sorteio?de=1&ate=100&n=3&s=abc&x=13");
    await screen.findByTestId("sorteio-resultado");
    const [, segundo] = sorteados();
    await userEvent.selectOptions(t("cartao-numero"), segundo as string);
    await userEvent.click(t("sorteio-cartao-descarregar"));
    await waitFor(() =>
      expect(servidor.pedidos.some((p) => p.url === "/api/cartao-vencedor.pdf")).toBe(true),
    );
    const pedido = servidor.pedidos.find((p) => p.url === "/api/cartao-vencedor.pdf")?.corpo as {
      numero: string;
    };
    expect(pedido.numero).toBe(segundo);
  });

  it("B11.4: com o servidor a ter QR de verificação, aparece o campo do evento e vai no pedido", async () => {
    servidor.temQr = true;
    abrir("/sorteio?de=1&ate=100&n=1&s=abc");
    await screen.findByTestId("sorteio-resultado");
    await userEvent.type(await screen.findByTestId("cartao-evento"), "Festa da Escola");
    await userEvent.type(t("cartao-identificador"), "K7QM-2XWP");
    await userEvent.click(t("sorteio-cartao-descarregar"));
    await waitFor(() =>
      expect(servidor.pedidos.some((p) => p.url === "/api/cartao-vencedor.pdf")).toBe(true),
    );
    const pedido = servidor.pedidos.find((p) => p.url === "/api/cartao-vencedor.pdf")?.corpo as {
      evento: string;
      identificador: string;
    };
    expect(pedido.evento).toBe("Festa da Escola");
    expect(pedido.identificador).toBe("K7QM-2XWP");
  });

  it("B11.4: um erro do servidor aparece junto ao botão de descarregar", async () => {
    servidor.cartaoVencedorErro = "O número sorteado tem de ser só algarismos.";
    abrir("/sorteio?de=1&ate=100&n=1&s=abc");
    await screen.findByTestId("sorteio-resultado");
    await userEvent.click(t("sorteio-cartao-descarregar"));
    expect(await screen.findByTestId("sorteio-cartao-erro")).toHaveTextContent("só algarismos");
  });

  it("B11.5: vários prémios independentes, cada um com a sua semente; os números não se repetem", async () => {
    abrir("/sorteio?de=1&ate=100");
    await userEvent.click(await screen.findByTestId("sorteio-modo-premios"));
    expect(screen.queryByTestId("sorteio-n")).toBeNull();
    expect(screen.queryByTestId("sorteio-semente")).toBeNull();
    await userEvent.type(t("sorteio-premio-0-semente"), "a");
    await userEvent.click(t("sorteio-premio-mais"));
    await userEvent.type(t("sorteio-premio-1-semente"), "b");
    await userEvent.click(t("sorteio-premio-mais"));
    await userEvent.type(t("sorteio-premio-2-semente"), "c");
    await userEvent.click(t("sorteio-sortear"));
    expect(sorteados()).toEqual(["13", "81", "67"]); // os mesmos vetores de tests/test_sorteio.py::VETORES_PREMIOS
    expect(window.location.search).toContain("p=a");
    expect(window.location.search).toContain("p=b");
    expect(window.location.search).toContain("p=c");
  });

  it("B11.5: remover um prémio tira-lhe o campo; uma ligação partilhada repete logo os prémios", async () => {
    abrir("/sorteio?de=1&ate=100&x=&p=a&p=b");
    await screen.findByTestId("sorteio-resultado");
    expect(sorteados()).toEqual(["13", "81"]);
    expect(t("sorteio-modo-premios")).toBeChecked();
    await userEvent.click(t("sorteio-premio-0-remover"));
    expect(screen.queryByTestId("sorteio-premio-1-semente")).toBeNull();
  });

  it("B11.5: avisa se faltar a semente de algum prémio, sem sortear", async () => {
    abrir("/sorteio?de=1&ate=100");
    await userEvent.click(await screen.findByTestId("sorteio-modo-premios"));
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("código público de algum prémio");
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
  });

  // ---------------------------------------------------------------- #500: só entre os números de uma lista
  const CABECALHO = "Série;Número;Nome;Contacto;Pago";
  const VENDIDOS = `\ufeff${CABECALHO}\r\n;0003;Ana Exemplo;900000001;sim\r\n;0004;;;\r\n;0014;Rui Exemplo;rui@example.com;não\r\n;0014;Rui Exemplo;;\r\n;0015;Eva Exemplo;;\r\n;0500;Zé Exemplo;;\r\nx;abc;Mia Exemplo;;\r\n`;
  const colar = async (texto: string) => {
    await userEvent.click(t("sorteio-lista-texto"));
    await userEvent.paste(texto);
  };
  const abrirFicheiro = (conteudo: string | Uint8Array<ArrayBuffer>, nome = "vendidos.csv") =>
    userEvent.upload(t("sorteio-lista-ficheiro"), new File([conteudo], nome, { type: "text/csv" }));
  const deFora = () => window.location.pathname + window.location.search + window.location.hash;

  it("#500: abre a nossa lista, diz quantos entram e o que ficou de fora, e sorteia só entre os vendidos", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("sorteio-usa-lista"));
    await userEvent.type(t("sorteio-semente"), "s");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("Ainda não há números da lista"); // sem lista nunca entram todos
    await abrirFicheiro(VENDIDOS);
    await waitFor(() =>
      expect(t("sorteio-lista-prova")).toHaveTextContent("Números que entram no sorteio: 3"),
    );
    expect(t("sorteio-lista-linhas")).toHaveDisplayValue("Com a coluna «Nome» preenchida (6)");
    expect(t("sorteio-lista-repetidos")).toHaveTextContent("(1): 14");
    expect(t("sorteio-lista-fora")).toHaveTextContent("«Saltar números», não entram (1): 500");
    expect(t("sorteio-lista-ilegiveis")).toHaveTextContent("(1): abc");
    expect(t("sorteio-lista-numeros")).toHaveTextContent(/^3, 14-15$/);
    await userEvent.clear(t("sorteio-n"));
    await userEvent.type(t("sorteio-n"), "4");
    await userEvent.click(t("sorteio-sortear"));
    expect(t("sorteio-erro")).toHaveTextContent("menos números (3) do que os que quer sortear (4)");
    await userEvent.clear(t("sorteio-n"));
    await userEvent.type(t("sorteio-n"), "3");
    await userEvent.click(t("sorteio-sortear"));
    expect(sorteados().toSorted()).toEqual(["14", "15", "3"]);
    // escolher outras linhas muda a lista: o resultado sai do ecrã
    await userEvent.selectOptions(t("sorteio-lista-linhas"), "");
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
    expect(t("sorteio-lista-prova")).toHaveTextContent("sorteio: 4");
  });

  it("#500: uma tabela que não se conhece obriga a escolher a coluna; várias séries não se juntam", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("sorteio-usa-lista"));
    await colar("0001;900000001\n0002;900000002\n");
    expect(screen.queryByTestId("sorteio-lista-prova")).toBeNull();
    expect(t("sorteio-lista-coluna")).toHaveDisplayValue("Escolher…");
    await userEvent.selectOptions(t("sorteio-lista-coluna"), "Coluna 1: 0001");
    expect(t("sorteio-lista-prova")).toHaveTextContent("sorteio: 2");
    await userEvent.clear(t("sorteio-lista-texto"));
    await colar("A-0001\nB-0001\n");
    expect(t("sorteio-lista-resumo")).toHaveTextContent("mais de uma série (A-, B-)");
    expect(screen.queryByTestId("sorteio-lista-prova")).toBeNull();
    await abrirFicheiro(Uint8Array.of(0x50, 0x4b, 3, 4, 0, 0));
    await waitFor(() =>
      expect(t("sorteio-lista-resumo")).toHaveTextContent("Não foi possível ler esta lista"),
    );
  });

  it("#500: a ligação leva só números, e quem a abre vê o mesmo resultado e a mesma impressão digital", async () => {
    const enviados: string[] = [];
    const original = globalThis.fetch;
    vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
      enviados.push(String(url), typeof init?.body === "string" ? init.body : "");
      return original(url, init);
    });
    const vista = abrir();
    await userEvent.click(await screen.findByTestId("sorteio-usa-lista"));
    await userEvent.type(t("sorteio-semente"), "codigo");
    await colar(VENDIDOS);
    await userEvent.click(t("sorteio-sortear"));
    const numeros = sorteados();
    const prova = t("sorteio-prova").textContent;
    await userEvent.type(t("cartao-premio"), "Cabaz");
    await userEvent.click(t("sorteio-cartao-descarregar"));
    await waitFor(() => expect(enviados).toContain("/api/cartao-vencedor.pdf"));
    await userEvent.click(screen.getByRole("button", { name: "Partilhar resultado" }));
    const partilha = decodeURIComponent(t("partilhar-whatsapp").getAttribute("href") ?? "");
    const endereco = deFora();
    expect(partilha).toContain(endereco);
    expect(endereco).toMatch(
      /^\/sorteio\?l=3-[0-9a-f]{64}&de=1&ate=100&n=1&s=codigo#lista=i4\.b-1\.[0-9a-f]{8}$/,
    );
    // privacidade: nada do que a lista tem além dos números sai da página nem fica guardado
    const fora = JSON.stringify([enviados, partilha, endereco, window.history.state, servidor.pedidos]);
    const guardado = JSON.stringify([{ ...localStorage }, { ...sessionStorage }, document.cookie]);
    for (const segredo of ["Exemplo", "900000001", "example.com", "abc"]) {
      expect(fora).not.toContain(segredo);
      expect(guardado).not.toContain(segredo);
    }
    vista.unmount();
    abrir(endereco);
    await screen.findByTestId("sorteio-resultado");
    expect(sorteados()).toEqual(numeros);
    expect(t("sorteio-prova").textContent).toBe(prova);
    expect(t("sorteio-lista-numeros")).toHaveTextContent(/^3, 14-15$/);
  });

  it("#500: uma ligação cortada, sem o fragmento ou mexida avisa e nunca mostra outro vencedor", async () => {
    const vista = abrir();
    await userEvent.click(await screen.findByTestId("sorteio-usa-lista"));
    await userEvent.type(t("sorteio-semente"), "codigo");
    await colar("3\n14\n15\n");
    await userEvent.click(t("sorteio-sortear"));
    const boa = deFora();
    vista.unmount();
    for (const ma of [
      boa.slice(0, -1),
      boa.split("#")[0] ?? "",
      boa.slice(0, 40),
      boa.replace("s=codigo", "s=codig"),
      boa.replace("ate=100", "ate=90"),
      boa.replace(/l=[^&]*&/, ""),
      boa.replace("i4.b-1", "i4.b-2"),
    ]) {
      expect(ma).not.toBe(boa);
      const { unmount } = abrir(ma);
      expect(await screen.findByTestId("sorteio-erro")).toHaveTextContent("incompleta ou foi alterada");
      expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
      expect(t("sorteio-semente")).toHaveValue(""); // nada dela fica nos campos: carregar em «Sortear» não sorteia entre todos
      unmount();
    }
    // o que as apps acrescentam ou reescrevem não a estraga
    abrir(boa.replace("#", "&fbclid=abc#"));
    await screen.findByTestId("sorteio-resultado");
  });

  it("#500: uma lista que não cabe vai à parte: a ligação pede o ficheiro e só aceita o certo", async () => {
    const blobs: Blob[] = [];
    URL.createObjectURL = vi.fn((b: Blob) => {
      blobs.push(b);
      return "blob:x";
    }) as typeof URL.createObjectURL;
    // 20 000 números soltos entre 1 e 40 000
    const muitos = Array.from({ length: 40_000 }, (_, i) => i + 1).filter(
      (n) => Math.imul(n, 2654435761) >>> 0 < 2 ** 31,
    );
    const vista = abrir();
    await userEvent.click(await screen.findByTestId("sorteio-usa-lista"));
    await userEvent.clear(t("sorteio-ate"));
    await userEvent.type(t("sorteio-ate"), "40000");
    await userEvent.type(t("sorteio-semente"), "codigo");
    await abrirFicheiro(muitos.join("\n"));
    await waitFor(() => expect(t("sorteio-lista-prova")).toBeInTheDocument());
    await userEvent.click(t("sorteio-sortear"));
    const numeros = sorteados();
    expect(t("sorteio-nao-cabe")).toBeInTheDocument();
    await userEvent.click(t("sorteio-descarregar-lista"));
    const ficheiro = await (blobs.at(-1) as Blob).text();
    expect(ficheiro).toBe(muitos.map((n) => `${n}\n`).join(""));
    const endereco = deFora();
    expect(endereco).toMatch(/#lista=f\.[0-9a-f]{8}$/);
    vista.unmount();

    abrir(endereco);
    expect(await screen.findByTestId("sorteio-lista-pedida")).toHaveTextContent("uma lista de");
    expect(screen.queryByTestId("sorteio-sortear")).toBeNull();
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
    // falta-lhe um número
    await abrirFicheiro(ficheiro.slice(ficheiro.indexOf("\n") + 1));
    expect(await screen.findByTestId("sorteio-lista-outra")).toHaveTextContent(
      "Esta não é a lista deste sorteio",
    );
    expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
    await abrirFicheiro(ficheiro);
    await screen.findByTestId("sorteio-resultado");
    expect(sorteados()).toEqual(numeros);
    expect(deFora()).toBe(endereco);
  });

  it("#500: vários prémios só entre a lista, com a ligação que os repete; deixar o ficheiro pedido volta ao princípio", async () => {
    const vista = abrir("/sorteio?de=1&ate=100&p=a&p=b&p=c");
    await screen.findByTestId("sorteio-resultado");
    await userEvent.click(t("sorteio-usa-lista"));
    await colar("3, 14, 15, 92, 65, 35, 89, 79");
    await userEvent.click(t("sorteio-sortear"));
    expect(sorteados()).toEqual(["3", "14", "35"]); // o vetor de tests/test_sorteio_lista.py
    const endereco = deFora();
    vista.unmount();
    abrir(endereco);
    await screen.findByTestId("sorteio-resultado");
    expect(sorteados()).toEqual(["3", "14", "35"]);
    await userEvent.click(t("sorteio-usa-lista")); // desligada, entram todos e a ligação deixa de falar da lista
    await userEvent.click(t("sorteio-sortear"));
    expect(sorteados()).toEqual(["13", "81", "67"]);
    expect(deFora()).toBe("/sorteio?de=1&ate=100&p=a&p=b&p=c");
  });

  it("o menu leva à página do sorteio", async () => {
    window.history.pushState({}, "", "/");
    render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
    await userEvent.click(await screen.findByTestId("nav-ferramentas"));
    await userEvent.click(await screen.findByTestId("nav-ferramentas-sorteio"));
    expect(await screen.findByTestId("sorteio-sortear")).toBeInTheDocument();
  });
});
