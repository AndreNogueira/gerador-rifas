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
