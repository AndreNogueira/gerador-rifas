import { act, cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { lerGuardado, modeloComTalao, PADRAO_NUMERO, paraEnviar, problemas } from "./editor-modelo";
import { ProvedorI18n } from "./i18n";
import { MAX_ORIGINAL_MB } from "./imagem";
import { ServidorFalso, TEXTOS } from "./servidor-falso";

vi.mock("./imagem", async (original) => ({
  ...(await original<typeof import("./imagem")>()),
  prepararImagem: vi.fn(async (f: File) => {
    if (f.type !== "image/png") throw new Error("tipo");
    return { dados: "data:image/png;base64,iVBORw0KGgo=", largura: 200, altura: 100 };
  }),
}));

let servidor: ServidorFalso;
const pt = (chave: string) => TEXTOS.pt?.[chave] ?? chave;

beforeEach(() => {
  localStorage.clear();
  window.history.pushState({}, "", "/editor");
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

describe("o desenho (editor-modelo)", () => {
  it("o modelo é uma rifa com talão: o número duas vezes, sem texto que o motor confunda", () => {
    const d = modeloComTalao(pt);
    expect(d.elementos.filter((e) => e.tipo === "numero")).toHaveLength(2);
    expect(problemas(d)).toEqual({ numero: false, digitos: "", elementos: false });
  });

  it("o padrão dos algarismos é o do motor: 0 e, pelo menos, mais dois algarismos", () => {
    for (const s of ["0123", "Ref. 0001", "(007)", "a 00000 b"]) expect(PADRAO_NUMERO.test(s), s).toBe(true);
    for (const s of ["2026", "10/01", "910000000", "100€", "01", "Nº 5"])
      expect(PADRAO_NUMERO.test(s), s).toBe(false);
  });

  it("paraEnviar tira os ids e o contorno de um retângulo sem espessura", () => {
    const d = modeloComTalao(pt);
    const envio = paraEnviar({
      ...d,
      elementos: d.elementos.slice(0, 1).map((e) => ({ ...e, contorno: "#112233", espessura: 0 })),
    });
    expect(envio.elementos[0]).not.toHaveProperty("id");
    expect(envio.elementos[0]?.contorno).toBe("");
  });

  it("um rascunho estragado não é aceite", () => {
    expect(lerGuardado("não é json")).toBeNull();
    expect(lerGuardado(JSON.stringify({ fundo: "x", elementos: [] }))).toBeNull();
    expect(
      lerGuardado(
        JSON.stringify({ largura: 535, altura: 152, fundo: "#ffffff", elementos: [{ tipo: "foto" }] }),
      ),
    ).toBeNull();
    const bom = lerGuardado(JSON.stringify(paraEnviar(modeloComTalao(pt))));
    expect(bom?.elementos).toHaveLength(11);
  });
});

describe("página do editor", () => {
  it("arranca com o modelo, acrescenta e apaga elementos e avisa quando falta o número", async () => {
    abrir();
    const tela = await screen.findByTestId("editor-tela");
    expect(within(tela).getAllByTestId("el-numero")).toHaveLength(2);
    await userEvent.click(screen.getByTestId("add-retangulo"));
    expect(within(tela).getAllByTestId("el-retangulo")).toHaveLength(3);
    expect(screen.getByTestId("editor-inspetor")).toBeInTheDocument();
    await userEvent.click(screen.getByTestId("editor-apagar"));
    expect(within(tela).getAllByTestId("el-retangulo")).toHaveLength(2);
    for (const n of within(tela).getAllByTestId("el-numero")) {
      fireEvent.focus(n);
      await userEvent.click(screen.getByTestId("editor-apagar"));
    }
    expect(await screen.findByTestId("editor-erro-numero")).toHaveTextContent("0001");
    expect(screen.getByTestId("editor-usar")).toBeDisabled();
  });

  it("escrever a largura tecla a tecla dá o que se escreveu; fora dos limites só se corrige ao sair (#525)", async () => {
    abrir();
    await screen.findByTestId("editor-tela");
    const largura = screen.getByLabelText("W") as HTMLInputElement;
    await userEvent.clear(largura);
    await userEvent.type(largura, "300");
    expect(largura).toHaveValue(300);
    await userEvent.clear(largura);
    await userEvent.type(largura, "5000");
    expect(largura).toHaveValue(5000); // ainda a escrever
    await userEvent.tab();
    expect(largura).toHaveValue(800);
  });

  it("um texto com algo que parece o número é recusado já no ecrã", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("add-texto"));
    const campo = screen.getByTestId("editor-texto");
    await userEvent.clear(campo);
    await userEvent.type(campo, "Ref 0123");
    expect(await screen.findByTestId("editor-erro-digitos")).toHaveTextContent("Ref 0123");
    expect(screen.getByTestId("editor-usar")).toBeDisabled();
  });

  it("as setas movem o elemento escolhido e o rascunho fica guardado no browser", async () => {
    abrir();
    const tela = await screen.findByTestId("editor-tela");
    const texto = within(tela).getAllByTestId("el-texto")[0] as HTMLElement;
    const x = Number(texto.querySelector("text")?.getAttribute("x"));
    texto.focus();
    fireEvent.keyDown(texto, { key: "ArrowRight", shiftKey: true });
    await waitFor(() =>
      expect(
        Number(within(tela).getAllByTestId("el-texto")[0]?.querySelector("text")?.getAttribute("x")),
      ).toBe(x + 10),
    );
    const guardado = JSON.parse(localStorage.getItem("rifas.editor") ?? "{}") as {
      elementos: { x: number; tipo: string }[];
    };
    expect(guardado.elementos.find((e) => e.tipo === "texto")?.x).toBe(x + 10);
  });

  it("«Usar este template» envia o desenho, deixa o template na sessão e volta ao ecrã principal", async () => {
    abrir();
    await screen.findByTestId("editor-tela");
    await waitFor(() => expect(screen.getByTestId("editor-usar")).toBeEnabled());
    await userEvent.click(screen.getByTestId("editor-usar"));
    await waitFor(() => expect(window.location.pathname).toBe("/criar")); // a ferramenta (desde o B5b; "/" passou a ser a landing)
    const envio = servidor.chamadas("POST", /\/editor$/);
    expect(envio).toHaveLength(1);
    const corpo = envio[0]?.corpo as { elementos: { id?: string; tipo: string }[] };
    expect(corpo.elementos.some((e) => "id" in e)).toBe(false);
    expect(corpo.elementos.filter((e) => e.tipo === "numero")).toHaveLength(2);
    expect(await screen.findByTestId("estado-template")).toHaveTextContent("editor");
  });
});

const contar = (tipo: string) =>
  within(screen.getByTestId("editor-tela")).queryAllByTestId(`el-${tipo}`).length;

describe("a lista dos elementos", () => {
  it("escolhe qualquer elemento sem tocar no desenho, com a seleção igual à do desenho", async () => {
    abrir();
    const lista = await screen.findByRole("combobox", { name: "Elementos da rifa" });
    const opcoes = within(lista).getAllByRole("option").slice(1);
    const elementos = within(screen.getByTestId("editor-tela")).getAllByRole("button");
    expect(opcoes).toHaveLength(elementos.length);
    for (const [i, o] of opcoes.entries()) {
      await userEvent.selectOptions(lista, o);
      expect(elementos[i]).toHaveAttribute("aria-pressed", "true");
      expect(within(screen.getByTestId("editor-inspetor")).getByLabelText("X")).toBeInTheDocument();
    }
    await userEvent.selectOptions(lista, "4. Texto: TÍTULO DA RIFA");
    expect(screen.getByTestId("editor-texto")).toHaveValue("TÍTULO DA RIFA");
    fireEvent.focus(elementos[1] as Element); // escolher no desenho também muda a lista
    expect(lista).toHaveDisplayValue("2. Retângulo");
    await userEvent.click(screen.getByTestId("editor-apagar"));
    expect(lista).toHaveDisplayValue("—");
  });
});

describe("editor v2: histórico, duplicar, ordem, imagem e partilha", () => {
  it("desfazer e refazer repõem os elementos, e os botões só funcionam quando há o que desfazer", async () => {
    abrir();
    await screen.findByTestId("editor-tela");
    expect(screen.getByTestId("editor-desfazer")).toBeDisabled();
    expect(screen.getByTestId("editor-refazer")).toBeDisabled();
    await userEvent.click(screen.getByTestId("add-retangulo"));
    expect(contar("retangulo")).toBe(3);
    await userEvent.click(screen.getByTestId("editor-desfazer"));
    expect(contar("retangulo")).toBe(2);
    expect(screen.getByTestId("editor-refazer")).toBeEnabled();
    await userEvent.click(screen.getByTestId("editor-refazer"));
    expect(contar("retangulo")).toBe(3);
  });

  it("escrever num texto é um só passo do histórico; Ctrl+Z desfaz tudo o que se escreveu", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("add-texto"));
    const campo = screen.getByTestId("editor-texto");
    await userEvent.clear(campo);
    await userEvent.type(campo, "Novo texto");
    await userEvent.click(screen.getByTestId("editor-desfazer"));
    expect((screen.getByTestId("editor-texto") as HTMLInputElement).value).toBe("Texto"); // voltou ao valor de antes de começar a escrever
    await userEvent.click(screen.getByTestId("editor-desfazer"));
    expect(contar("texto")).toBe(6); // desfez o «+ Texto»
  });

  it("Ctrl+Z, Ctrl+Y e Ctrl+D funcionam fora dos campos de escrita", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("add-linha"));
    expect(contar("linha")).toBe(2);
    fireEvent.keyDown(document.body, { key: "d", ctrlKey: true });
    expect(contar("linha")).toBe(3);
    fireEvent.keyDown(document.body, { key: "z", ctrlKey: true });
    expect(contar("linha")).toBe(2);
    fireEvent.keyDown(document.body, { key: "y", ctrlKey: true });
    expect(contar("linha")).toBe(3);
  });

  it("duplicar copia o elemento um pouco ao lado; para a frente e para trás mudam a ordem de desenho", async () => {
    abrir();
    const tela = await screen.findByTestId("editor-tela");
    const primeiro = within(tela).getAllByTestId("el-texto")[0] as HTMLElement;
    fireEvent.focus(primeiro);
    const x = Number(primeiro.querySelector("text")?.getAttribute("x"));
    await userEvent.click(screen.getByTestId("editor-duplicar"));
    expect(contar("texto")).toBe(7);
    // a ordem de desenho é a dos filhos do SVG: a cópia (com x + 10) entra por último (por cima de tudo)
    const posicao = () =>
      Array.from(tela.querySelectorAll("g.editor-el")).findIndex(
        (g) =>
          Number(g.querySelector("text")?.getAttribute("x")) === x + 10 &&
          g.getAttribute("data-testid") === "el-texto",
      );
    const total = tela.querySelectorAll("g.editor-el").length;
    expect(posicao()).toBe(total - 1);
    await userEvent.click(screen.getByTestId("editor-tras"));
    expect(posicao()).toBe(total - 2);
    await userEvent.click(screen.getByTestId("editor-frente"));
    expect(posicao()).toBe(total - 1);
    await userEvent.click(screen.getByTestId("editor-frente")); // já está por cima de tudo: não muda
    expect(posicao()).toBe(total - 1);
  });

  it("junta uma imagem (o logótipo) e envia-a ao servidor; um ficheiro que não presta dá o aviso", async () => {
    abrir();
    await screen.findByTestId("editor-tela");
    const envio = new File(["x"], "logo.png", { type: "image/png" });
    await userEvent.upload(screen.getByTestId("editor-ficheiro"), envio);
    await waitFor(() => expect(contar("imagem")).toBe(1));
    const im = within(screen.getByTestId("editor-tela")).getByTestId("el-imagem").querySelector("image");
    expect(im).toHaveAttribute("href", "data:image/png;base64,iVBORw0KGgo=");
    expect(Number(im?.getAttribute("width"))).toBe(160); // 200 × 100 px cabe em 160 × 80 pt
    await userEvent.click(screen.getByTestId("editor-usar"));
    await waitFor(() => expect(servidor.chamadas("POST", /\/editor$/)).toHaveLength(1));
    const corpo = servidor.chamadas("POST", /\/editor$/)[0]?.corpo as {
      elementos: { tipo: string; dados?: string; id?: string }[];
    };
    expect(corpo.elementos.find((e) => e.tipo === "imagem")?.dados).toBe(
      "data:image/png;base64,iVBORw0KGgo=",
    );
    expect(corpo.elementos.filter((e) => e.tipo !== "imagem").every((e) => !("dados" in e))).toBe(true);
  });

  it("«Duplicar» e Ctrl+D também respeitam o limite de 5 imagens (#445)", async () => {
    abrir();
    await userEvent.upload(
      await screen.findByTestId("editor-ficheiro"),
      new File(["x"], "logo.png", { type: "image/png" }),
    );
    await waitFor(() => expect(contar("imagem")).toBe(1));
    for (let n = 2; n <= 5; n++) {
      await userEvent.click(screen.getByTestId("editor-duplicar"));
      expect(contar("imagem")).toBe(n);
    }
    fireEvent.keyDown(document.body, { key: "d", ctrlKey: true });
    expect(contar("imagem")).toBe(5);
    expect(screen.getByTestId("editor-duplicar")).toBeDisabled();
    expect(screen.getByTestId("editor-usar")).toBeEnabled();
    fireEvent.focus(screen.getAllByTestId("el-texto")[0] as HTMLElement); // o resto continua a poder duplicar-se
    expect(screen.getByTestId("editor-duplicar")).toBeEnabled();
  });

  it("com 4 imagens, duas escolhidas de seguida deixam 5 e o desenho continua a servir (#475)", async () => {
    abrir();
    const ficheiro = await screen.findByTestId("editor-ficheiro");
    const logo = new File(["x"], "logo.png", { type: "image/png" });
    await userEvent.upload(ficheiro, logo);
    await waitFor(() => expect(contar("imagem")).toBe(1));
    for (let n = 2; n <= 4; n++) await userEvent.click(screen.getByTestId("editor-duplicar"));
    expect(contar("imagem")).toBe(4);
    fireEvent.change(ficheiro, { target: { files: [logo] } });
    fireEvent.change(ficheiro, { target: { files: [logo] } });
    await waitFor(() => expect(contar("imagem")).toBeGreaterThan(4));
    await act(async () => undefined);
    expect(contar("imagem")).toBe(5);
    expect(screen.getByTestId("editor-usar")).toBeEnabled();
  });

  it("uma imagem inválida mostra o aviso e não entra no desenho", async () => {
    abrir();
    await screen.findByTestId("editor-tela");
    fireEvent.change(screen.getByTestId("editor-ficheiro"), {
      target: { files: [new File(["x"], "x.gif", { type: "image/gif" })] },
    });
    expect(await screen.findByTestId("editor-aviso")).toHaveTextContent(
      `PNG ou JPG até ${MAX_ORIGINAL_MB} MB`,
    );
    expect(contar("imagem")).toBe(0);
  });

  it("só mostra «Partilhar por ligação» com base de dados; partilha sem imagens e mostra a ligação", async () => {
    abrir();
    await screen.findByTestId("editor-tela");
    expect(screen.queryByTestId("editor-partilhar")).toBeNull();
    cleanup();
    servidor.partilhaEditor = true;
    abrir();
    await userEvent.upload(
      await screen.findByTestId("editor-ficheiro"),
      new File(["x"], "logo.png", { type: "image/png" }),
    );
    await waitFor(() => expect(contar("imagem")).toBe(1));
    await userEvent.click(await screen.findByTestId("editor-partilhar"));
    expect(await screen.findByTestId("editor-ligacao")).toHaveTextContent("/editor?d=abc0xyzxyz");
    const enviado = servidor.partilhados.get("abc0xyzxyz") as { elementos: { tipo: string }[] };
    expect(enviado.elementos.some((e) => e.tipo === "imagem")).toBe(false);
  });

  it("abrir um desenho partilhado não perde o que estava a meio: «Voltar ao meu» e «Desfazer» repõem-no", async () => {
    servidor.partilhaEditor = true;
    const base = paraEnviar(modeloComTalao(pt));
    servidor.partilhados.set("umidvalido1", { ...base, elementos: base.elementos.slice(-3) });
    const abrirLigacao = async () => {
      window.history.pushState({}, "", "/editor?d=umidvalido1");
      abrir();
      await waitFor(() => expect(contar("texto")).toBe(1));
      expect(window.location.search).toBe("");
    };
    await abrirLigacao();
    expect(screen.queryByTestId("rascunho-anterior")).toBeNull(); // não havia nada da pessoa
    await userEvent.click(screen.getByTestId("editor-modelo"));
    await userEvent.click(screen.getByTestId("add-texto"));
    expect(contar("texto")).toBe(7);
    cleanup();
    await abrirLigacao();
    await userEvent.click(screen.getByTestId("editor-desfazer"));
    expect(contar("texto")).toBe(7);
    await userEvent.click(screen.getByTestId("editor-refazer"));
    expect(contar("texto")).toBe(1);
    await userEvent.click(screen.getByTestId("rascunho-voltar"));
    expect(contar("texto")).toBe(7);
    expect(screen.queryByTestId("rascunho-anterior")).toBeNull();
  });

  it("abre um desenho partilhado a partir do endereço; um endereço que já não existe avisa", async () => {
    servidor.partilhaEditor = true;
    const base = modeloComTalao(pt);
    servidor.partilhados.set("umidvalido1", {
      ...paraEnviar(base),
      elementos: paraEnviar(base)
        .elementos.slice(0, 5)
        .concat(paraEnviar(base).elementos.filter((e) => e.tipo === "numero")),
    });
    window.history.pushState({}, "", "/editor?d=umidvalido1");
    render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
    await waitFor(() => expect(contar("texto")).toBe(2)); // o que veio da ligação (o modelo tem 6 textos)
    expect(contar("numero")).toBe(2);
    cleanup();
    window.history.pushState({}, "", "/editor?d=nao-existe-123");
    render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
    expect(await screen.findByTestId("editor-aviso")).toHaveTextContent("expirou");
  });
});

describe("o modelo na língua do site (issue #336)", () => {
  const EM_ALEMAO: Record<string, string> = {
    web_editor_ex_titulo: "TITEL DER TOMBOLA",
    web_editor_ex_local: "Verein · Veranstaltungsort",
    web_editor_ex_premio_1: "1. Preis: …",
    web_editor_ex_premio_2: "2. Preis: …",
    web_editor_ex_sorteio: "Ziehung: TT.MM.JJJJ",
    web_editor_ex_numero: "Nr.",
    web_editor_texto: "Text",
  };
  const textos = () =>
    within(screen.getByTestId("editor-tela"))
      .getAllByTestId("el-texto")
      .map((e) => e.textContent);
  const alemao = Object.values(EM_ALEMAO).slice(0, 6);
  const tPt = TEXTOS.pt as Record<string, string>;
  const emPortugues = Object.keys(EM_ALEMAO).map((c) => tPt[c]);

  beforeEach(() => {
    TEXTOS.de = { ...tPt, ...EM_ALEMAO };
  });
  afterEach(() => {
    delete TEXTOS.de;
  });

  it("/de/editor abre sem nenhum texto em português, e um texto novo também", async () => {
    window.history.pushState({}, "", "/de/editor");
    abrir();
    await screen.findByTestId("editor-tela");
    expect(textos()).toEqual(alemao);
    await userEvent.click(screen.getByTestId("add-texto"));
    expect(textos().at(-1)).toBe("Text");
    await userEvent.click(screen.getByTestId("editor-modelo"));
    expect(textos()).toEqual(alemao);
  });

  it("um rascunho guardado não muda; o modelo em que ninguém mexeu não fica guardado", async () => {
    abrir();
    await screen.findByTestId("editor-tela");
    expect(textos()).toEqual(emPortugues.slice(0, 6));
    expect(localStorage.getItem("rifas.editor")).toBeNull();
    cleanup();
    window.history.pushState({}, "", "/de/editor");
    abrir();
    await screen.findByTestId("editor-tela");
    expect(textos()).toEqual(alemao);
    cleanup();
    localStorage.setItem("rifas.editor", JSON.stringify(modeloComTalao(pt)));
    abrir();
    await screen.findByTestId("editor-tela");
    expect(textos()).toEqual(emPortugues.slice(0, 6));
  });
});
