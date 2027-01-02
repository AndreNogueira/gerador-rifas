import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, onTestFinished, vi } from "vitest";
import { App } from "./App";
import { DESENHOS } from "./Galeria";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso, TEXTOS } from "./servidor-falso";

let servidor: ServidorFalso;
const t = (id: string) => screen.getByTestId(id);

beforeEach(() => {
  localStorage.clear();
  window.history.pushState({}, "", "/criar"); // a ferramenta (desde o B5b; "/" passou a ser a landing)
  servidor = new ServidorFalso().instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
});
afterEach(() => {
  vi.unstubAllGlobals();
  vi.useRealTimers();
});

function abrir() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

const previas = () => servidor.chamadas("GET", /\/api\/galeria\/previa\.png/);

describe("chegar a /criar já com um desenho escolhido (#278)", () => {
  const deslizou = vi.fn();
  beforeEach(() => {
    deslizou.mockClear();
    HTMLElement.prototype.scrollIntoView = deslizou;
  });
  const escolhido = () => t("galeria-desenho").textContent;

  it("da página inicial, um bilhete abre a galeria com esse desenho, à vista, e o endereço fica limpo", async () => {
    window.history.pushState({}, "", "/");
    abrir();
    expect(await screen.findByTestId("landing-escolher-desenho")).toHaveAttribute(
      "href",
      "/criar?galeria=bosque",
    );
    await userEvent.click(screen.getByRole("link", { name: "Natal" }));
    await waitFor(() => expect(screen.getByTestId("galeria")).toHaveAttribute("open"));
    expect(escolhido()).toContain("Natal");
    expect(deslizou.mock.contexts).toEqual([t("galeria")]);
    await waitFor(() => expect(window.location.pathname + window.location.search).toBe("/criar"));
    await waitFor(() => expect(previas().some((p) => p.url.includes("desenho=natal"))).toBe(true));
  });

  it("aberto diretamente pelo endereço também", async () => {
    window.history.pushState({}, "", "/criar?galeria=cinema");
    abrir();
    await waitFor(() => expect(screen.getByTestId("galeria")).toHaveAttribute("open"));
    expect(escolhido()).toContain("Cinema");
    await waitFor(() => expect(window.location.search).toBe(""));
  });

  it.each(["", "?galeria=nao-existe"])("«/criar%s» fica como sempre: a galeria fechada", async (pesquisa) => {
    window.history.pushState({}, "", `/criar${pesquisa}`);
    abrir();
    expect(await screen.findByTestId("galeria")).not.toHaveAttribute("open");
    expect(escolhido()).toContain("Bosque");
    expect(deslizou).not.toHaveBeenCalled();
    await waitFor(() => expect(window.location.search).toBe(""));
  });

  it("o passo 1 mostra as duas vias antes do aviso da licença", async () => {
    abrir();
    const galeria = await screen.findByTestId("galeria");
    expect(t("estado-template")).toHaveTextContent("ou escolha um desenho pronto");
    expect(galeria.compareDocumentPosition(t("aviso-licenca"))).toBe(Node.DOCUMENT_POSITION_FOLLOWING);
  });
});

describe("galeria de templates (M4)", () => {
  it("com a galeria aberta o passo 2 não diz «obrigatório»; ao fechá-la, ou com um modelo próprio, volta a dizer (#374)", async () => {
    // em pt os dois títulos são iguais (#280); distinguem-se aqui para se ver qual dos dois o cartão usa
    const pt = TEXTOS.pt as Record<string, string>;
    const original = pt.c2_titulo as string;
    pt.c2_titulo = "Letra dos números (obrigatório)";
    onTestFinished(() => {
      pt.c2_titulo = original;
    });
    abrir();
    const caixa = (await screen.findByTestId("galeria")).querySelector("summary") as Element;
    const passo2 = (nome: string) => screen.findByRole("region", { name: nome });
    await passo2("Letra dos números (obrigatório)");
    expect(t("estado-algarismos")).toHaveTextContent("Se escolher um desenho pronto, este passo fica feito");
    await userEvent.click(caixa);
    await passo2("Letra dos números (0 a 9)");
    expect(t("estado-algarismos")).toHaveTextContent("Se escolher um desenho pronto, este passo fica feito");
    await userEvent.click(caixa);
    await passo2("Letra dos números (obrigatório)");
    await userEvent.click(caixa);
    await passo2("Letra dos números (0 a 9)");
    await userEvent.upload(
      t("upload-template"),
      new File(["%PDF-1.4 x"], "meu.pdf", { type: "application/pdf" }),
    );
    await passo2("Letra dos números (obrigatório)"); // mesmo com a galeria aberta: o modelo próprio precisa deles
    expect(t("estado-algarismos")).not.toHaveTextContent("Se escolher um desenho pronto");
  });

  it("só pede a pré-visualização com a galeria aberta e com os textos escritos", async () => {
    abrir();
    const galeria = await screen.findByTestId("galeria");
    expect(previas()).toHaveLength(0);
    await userEvent.click(galeria.querySelector("summary") as Element);
    await waitFor(() => expect(previas()).toHaveLength(1));
    expect(previas()[0]?.url).toContain("desenho=bosque");
    await userEvent.type(t("galeria-titulo"), "Rifa de Natal");
    await userEvent.click(t("galeria-desenho"));
    await userEvent.click(within(screen.getByRole("listbox")).getByRole("option", { name: "Natal" }));
    await waitFor(() =>
      expect(
        previas().some((p) => p.url.includes("desenho=natal") && p.url.includes("t=Rifa+de+Natal")),
      ).toBe(true),
    );
    expect(await screen.findByTestId("galeria-previa")).toHaveAttribute("src", "blob:previa");
  });

  it("«Usar este template» envia os textos e o template da galeria fica na sessão", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    await userEvent.click(t("galeria-desenho"));
    await userEvent.click(within(screen.getByRole("listbox")).getByRole("option", { name: "Gala" }));
    await userEvent.type(t("galeria-titulo"), "Rifa");
    await userEvent.type(t("galeria-premio-1"), "1.º Cabaz");
    await userEvent.type(t("galeria-premio-3"), "3.º Livro");
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("galeria"));
    const pedido = servidor.chamadas("POST", /\/galeria$/)[0]?.corpo;
    expect(pedido).toEqual({
      desenho: "gala",
      titulo: "Rifa",
      organizacao: "",
      premios: ["1.º Cabaz", "3.º Livro"],
      data: "",
      preco: "",
      autorizacao: "",
      tamanho: "grande",
    });
    expect(t("estado-algarismos")).toHaveTextContent("Vera");
    expect(await screen.findByTestId("papel")).toBeInTheDocument(); // uma rifa: aparece o painel da folha
  });

  it("com tudo por escrever avisa que sai o exemplo: só muda a sessão depois de confirmar", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    expect(await screen.findByTestId("galeria-exemplo-nota")).toHaveTextContent("Texto de exemplo");
    const usos = () => servidor.chamadas("POST", /\/galeria$/);
    await userEvent.type(t("galeria-titulo"), "   "); // só espaços continua a ser vazio, como no servidor
    await userEvent.click(t("galeria-usar"));
    expect(t("dialogo-texto")).toHaveTextContent("Ainda não escreveu os dados da sua rifa.");
    expect(t("dialogo-ok")).toHaveTextContent("Usar o exemplo");
    await userEvent.click(t("dialogo-cancelar"));
    expect(usos()).toHaveLength(0);
    expect(t("estado-template")).not.toHaveTextContent("galeria");
    await userEvent.click(t("galeria-usar"));
    await userEvent.click(t("dialogo-ok"));
    await waitFor(() => expect(usos()).toHaveLength(1));
  });

  it.each(["galeria-titulo", "galeria-premio-2"])(
    "com um campo preenchido (%s) não há aviso",
    async (campo) => {
      abrir();
      await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
      await userEvent.type(t(campo), "Rifa");
      expect(screen.queryByTestId("galeria-exemplo-nota")).toBeNull();
      await userEvent.click(t("galeria-usar"));
      await waitFor(() => expect(servidor.chamadas("POST", /\/galeria$/)).toHaveLength(1));
      expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    },
  );

  it("o desenho escolhe-se numa caixa de uma linha, com um mini desenho em cada opção", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    const botao = t("galeria-desenho");
    expect(botao).toHaveAttribute("role", "combobox");
    expect(botao).toHaveAttribute("aria-expanded", "false");
    expect(botao).toHaveTextContent("Bosque");
    expect(botao.querySelector("img")?.getAttribute("src")).toBe("/galeria/bosque-pt.webp");
    expect(screen.queryByRole("listbox")).toBeNull();
    await userEvent.click(botao);
    expect(botao).toHaveAttribute("aria-expanded", "true");
    const opcoes = within(screen.getByRole("listbox")).getAllByRole("option");
    expect(opcoes).toHaveLength(DESENHOS.length);
    expect(opcoes.map((o) => o.textContent)).toEqual(DESENHOS.map((d) => d.nome));
    for (const [i, d] of DESENHOS.entries()) {
      expect(opcoes[i]?.querySelector("img")?.getAttribute("src")).toBe(`/galeria/${d.id}-pt.webp`);
      expect(opcoes[i]).toHaveAttribute("aria-selected", String(d.id === "bosque"));
    }
    await userEvent.click(within(screen.getByRole("listbox")).getByRole("option", { name: "Praia" }));
    expect(screen.queryByRole("listbox")).toBeNull(); // fecha ao escolher
    expect(botao).toHaveTextContent("Praia");
    expect(botao.querySelector("img")?.getAttribute("src")).toBe("/galeria/praia-pt.webp");
    await waitFor(() => expect(previas().some((p) => p.url.includes("desenho=praia"))).toBe(true));
  });

  it("o seletor do desenho funciona só com o teclado: setas, Home/End, letra, Enter e Esc", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    const botao = t("galeria-desenho");
    botao.focus();
    await userEvent.keyboard("{ArrowDown}"); // abre
    expect(botao).toHaveAttribute("aria-expanded", "true");
    expect(botao).toHaveAttribute("aria-activedescendant", "galeria-desenho-bosque");
    await userEvent.keyboard("{ArrowDown}{ArrowDown}");
    expect(botao).toHaveAttribute("aria-activedescendant", "galeria-desenho-natal");
    await userEvent.keyboard("{End}");
    expect(botao).toHaveAttribute("aria-activedescendant", `galeria-desenho-${DESENHOS.at(-1)?.id}`);
    await userEvent.keyboard("{Home}{ArrowUp}"); // não passa do princípio
    expect(botao).toHaveAttribute("aria-activedescendant", "galeria-desenho-bosque");
    await userEvent.keyboard("m"); // o primeiro nome que começa por «m»
    expect(botao).toHaveAttribute("aria-activedescendant", "galeria-desenho-magusto");
    await userEvent.keyboard("{Enter}");
    expect(screen.queryByRole("listbox")).toBeNull();
    expect(botao).toHaveTextContent("Magusto");
    expect(botao).toHaveFocus();
    await userEvent.keyboard("{ArrowDown}{ArrowDown}{Escape}"); // Esc fecha sem escolher
    expect(screen.queryByRole("listbox")).toBeNull();
    expect(botao).toHaveTextContent("Magusto");
  });

  it("a pessoa escolhe quantos prémios quer: de 3 (o mínimo) a 10 (o máximo)", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    const escolha = t("galeria-n-premios") as HTMLSelectElement;
    expect([...escolha.options].map((o) => o.value)).toEqual(["3", "4", "5", "6", "7", "8", "9", "10"]);
    expect(escolha.value).toBe("3");
    expect(screen.queryByTestId("galeria-premio-4")).toBeNull();
    await userEvent.selectOptions(escolha, "10");
    for (let i = 1; i <= 10; i++) await userEvent.type(t(`galeria-premio-${i}`), `${i}.º Prémio`);
    expect(screen.queryByTestId("galeria-premio-11")).toBeNull();
    await waitFor(() => expect(previas().some((p) => p.url.includes("p=10.%C2%BA+Pr%C3%A9mio"))).toBe(true));
    await userEvent.selectOptions(escolha, "4"); // menos caixas: os prémios escondidos não vão na rifa
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/galeria$/)).toHaveLength(1));
    const corpo = servidor.chamadas("POST", /\/galeria$/)[0]?.corpo as { premios: string[] } | undefined;
    const premios = corpo?.premios;
    expect(premios).toEqual(["1.º Prémio", "2.º Prémio", "3.º Prémio", "4.º Prémio"]);
  });

  it("a data escolhe-se no calendário e depois escolhe-se como aparece na rifa", async () => {
    vi.useFakeTimers({ toFake: ["Date"] }); // «hoje» fixo, já antes de desenhar: o calendário abre em novembro de 2026
    vi.setSystemTime(new Date("2026-11-15T12:00:00Z"));
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    expect(t("galeria-data")).toHaveTextContent("Escolher a data"); // o calendário é do site (traduzido), não o «dd/mm/aaaa» do browser
    await userEvent.click(t("galeria-data"));
    await userEvent.click(t("galeria-data-seguinte"));
    await userEvent.click(screen.getByRole("dialog").querySelector('[data-iso="2026-12-31"]') as Element);
    expect(t("galeria-data")).toHaveTextContent("31/12/2026");
    await userEvent.type(t("galeria-data-antes"), "Sorteio:");
    const formato = t("galeria-data-formato") as HTMLSelectElement;
    expect([...formato.options].map((o) => o.value)).toEqual([
      "curto",
      "medio",
      "longo",
      "completo",
      "livre",
    ]);
    expect(formato.options[2]?.textContent).toBe("31 de dezembro de 2026"); // as opções mostram a data escolhida já escrita
    const pediu = (d: string) =>
      previas().some((p) => p.url.includes(`d=${encodeURIComponent(d).replaceAll("%20", "+")}`));
    await waitFor(() => expect(pediu("Sorteio: 31 de dezembro de 2026")).toBe(true));
    await userEvent.selectOptions(formato, "curto");
    await waitFor(() => expect(pediu("Sorteio: 31/12/2026")).toBe(true));
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/galeria$/)).toHaveLength(1));
    expect(servidor.chamadas("POST", /\/galeria$/)[0]?.corpo).toMatchObject({ data: "Sorteio: 31/12/2026" });
  });

  it("cada prémio tem o seu número e todas as caixas de texto mostram o limite de caracteres", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    const premios = screen.getByTestId("galeria").querySelector(".premios") as HTMLElement;
    expect([...premios.querySelectorAll(".premio-n")].map((n) => n.textContent)).toEqual(["1", "2", "3"]);
    const contagens = () =>
      [...screen.getByTestId("galeria").querySelectorAll(".contagem")].map((c) => c.textContent);
    expect(contagens()).toEqual(["0/40", "0/60", "0/50", "0/50", "0/50", "0/20", "0/20", "0/30"]); // título, organização, 3 prémios, texto antes da data, preço, autorização
    await userEvent.type(t("galeria-titulo"), "Rifa");
    await userEvent.type(t("galeria-data-antes"), "Sorteio:");
    expect(contagens()[0]).toBe("4/40");
    expect(contagens()[5]).toBe("8/20");
    await userEvent.selectOptions(t("galeria-data-formato"), "livre");
    expect(contagens()[5]).toBe("0/60"); // a data escrita à mão cabe 60 letras
  });

  it("o preço do bilhete vai na pré-visualização e na rifa, e sozinho já conta como escrito (#350)", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    expect(screen.getByLabelText(/^Preço do bilhete/)).toBe(t("galeria-preco"));
    await userEvent.type(t("galeria-preco"), "2 €");
    await waitFor(() => expect(previas().some((p) => p.url.includes("v=2+%E2%82%AC"))).toBe(true));
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/galeria$/)).toHaveLength(1));
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    expect(servidor.chamadas("POST", /\/galeria$/)[0]?.corpo).toMatchObject({ preco: "2 €" });
  });

  it.each([
    ["2 €", "", "2 €"],
    ["2 €", "3", "3"], // o que a pessoa já escreveu não se troca
    ["3 por 5 €", "", ""], // não é o preço de cada bilhete
  ])(
    "o preço «%s» passa para a conta de quanto se angaria, onde estava «%s» (#369)",
    async (preco, antes, depois) => {
      abrir();
      await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
      if (antes) await userEvent.type(t("preco"), antes);
      await userEvent.type(t("galeria-preco"), preco);
      await userEvent.click(t("galeria-usar"));
      await waitFor(() => expect(t("estado-template")).toHaveTextContent("galeria"));
      expect(t("preco")).toHaveValue(depois);
    },
  );

  it("o número da autorização vai na rifa, e a ajuda manda confirmar com quem dá a licença (#370)", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    expect(t("galeria-autorizacao")).toHaveAccessibleDescription(/confirme com quem dá a licença/);
    await userEvent.type(t("galeria-autorizacao"), "12/2026");
    await waitFor(() => expect(previas().some((p) => p.url.includes("a=12%2F2026"))).toBe(true));
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/galeria$/)).toHaveLength(1));
    expect(servidor.chamadas("POST", /\/galeria$/)[0]?.corpo).toMatchObject({ autorizacao: "12/2026" });
  });

  it("o tamanho do bilhete muda a pré-visualização, as folhas que se gastam e a rifa (#368)", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    const tamanho = screen.getByLabelText("Bilhetes por folha A4") as HTMLSelectElement;
    expect([...tamanho.options].map((o) => o.textContent)).toEqual([
      "5 (189 × 54 mm)",
      "8 (98 × 70 mm)",
      "10 (98 × 56 mm)",
    ]);
    await userEvent.clear(screen.getByLabelText("Até"));
    await userEvent.type(screen.getByLabelText("Até"), "500");
    expect(t("galeria-folhas")).toHaveTextContent("500 números · 2 PDFs · 100 folhas de papel A4 no total"); // 300 por ficheiro (#570)
    await userEvent.selectOptions(tamanho, "medio");
    expect(t("galeria-folhas")).toHaveTextContent("63 folhas"); // 38 + 25
    await waitFor(() => expect(previas().some((p) => p.url.includes("tamanho=medio"))).toBe(true));
    await userEvent.type(t("galeria-titulo"), "Rifa");
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/galeria$/)).toHaveLength(1));
    expect(servidor.chamadas("POST", /\/galeria$/)[0]?.corpo).toMatchObject({ tamanho: "medio" });
  });

  it("«Escrever à mão» troca o calendário por uma caixa de texto livre", async () => {
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    await userEvent.selectOptions(t("galeria-data-formato"), "livre");
    expect(screen.queryByTestId("galeria-data")).toBeNull();
    await userEvent.type(t("galeria-data-livre"), "No dia da festa");
    await userEvent.click(t("galeria-usar"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/galeria$/)).toHaveLength(1));
    expect(servidor.chamadas("POST", /\/galeria$/)[0]?.corpo).toMatchObject({ data: "No dia da festa" });
  });

  it("textos que a letra não tem dão um aviso em vez da imagem e desativam «Usar»", async () => {
    servidor.galeriaErro = "O texto não pode ser usado no template da galeria («系»).";
    abrir();
    await userEvent.click((await screen.findByTestId("galeria")).querySelector("summary") as Element);
    expect(await screen.findByTestId("galeria-erro")).toHaveTextContent("«系»");
    expect(screen.queryByTestId("galeria-previa")).toBeNull();
    expect(t("galeria-usar")).toBeDisabled();
  });
});
