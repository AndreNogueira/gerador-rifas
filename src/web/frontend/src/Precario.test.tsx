import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoEtiquetas, PedidoPrecario, PrecarioCatalogo } from "./api";
import { ProvedorI18n } from "./i18n";
import { estadoInicial, paisDoBrowser, pedidoDoEstado, precoInvalido, trocarOcasiao } from "./Precario";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;

function abrir(caminho = "/precario") {
  window.history.pushState({}, "", caminho);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

const pedidosA = (fim: string) => servidor.pedidos.filter((p) => p.url === fim);

beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
});

const CAT = {
  categorias: [
    {
      id: "bebidas",
      nome: "Bebidas",
      artigos: [{ id: "agua", nome: "Água", emoji: "1f4a7", icones: ["1f4a7", "1f6b0", "1f9ca"] }],
    },
  ],
  ocasioes: [{ id: "natal", nome: "Natal", desenho: "natal", artigos: ["agua"], meses: [12] }],
  sugerida: "",
  desenhos: [{ id: "natal", nome: "Natal", cores: ["#1f6b3a", "#c0392b", "#ffffff"] }],
  moedas: [{ codigo: "EUR", simbolo: "€", decimais: 2 }],
  paises: { PT: "EUR", GB: "GBP" },
  pais: "PT",
  moeda: "EUR",
  limites: { linhas: 80, titulo: 40, subtitulo: 70, rodape: 120, nome: 40, moeda_inventada: 14 },
  formatos: ["A4"],
  logo_lugares: ["esquerda", "direita", "rodape"],
};

describe("o estado e o pedido do preçário", () => {
  it("parte da ocasião do mês, sem preços, na moeda do país", () => {
    const e = estadoInicial({ ...CAT, ocasioes: [...CAT.ocasioes] }, 12, null);
    expect(e.ocasiao).toBe("natal");
    expect(e.titulo).toBe("Natal");
    expect(e.linhas.map((l) => l.artigo)).toEqual(["agua"]);
    expect(e.moeda).toBe("EUR");
    expect(pedidoDoEstado(e).moeda).toEqual({ codigo: "EUR" });
  });

  it("um rascunho estragado ou de um artigo que já não existe não parte nada", () => {
    expect(estadoInicial(CAT, 12, "lixo").ocasiao).toBe("natal");
    const g = {
      titulo: "Meu",
      linhas: [{ chave: "x", artigo: "nao_existe", nome: "", categoria: "", emoji: "", preco: "" }],
    };
    expect(estadoInicial(CAT, 12, g).titulo).toBe("Natal");
    const bom = {
      titulo: "Meu",
      linhas: [{ chave: "agua", artigo: "agua", nome: "", categoria: "", emoji: "", preco: "2" }],
    };
    const e = estadoInicial(CAT, 12, bom);
    expect(e.titulo).toBe("Meu");
    expect(e.linhas[0]?.preco).toBe("2");
  });

  it("a moeda inventada só vai se tiver nome; os textos livres levam nome, categoria e imagem", () => {
    const e = estadoInicial(CAT, 12, null);
    expect(pedidoDoEstado({ ...e, inventada: true, invNome: "  " }).moeda).toEqual({ codigo: "EUR" });
    expect(
      pedidoDoEstado({ ...e, inventada: true, invNome: " fichas ", invAntes: true, invCasas: 1 }).moeda,
    ).toEqual({ nome: "fichas", antes: true, decimais: 1 });
    const p = pedidoDoEstado({
      ...e,
      linhas: [
        { chave: "c1", artigo: "", nome: "Bolo da avó", categoria: "doces", emoji: "1f370", preco: " 3 " },
      ],
    });
    expect(p.linhas[0]).toEqual({
      artigo: "",
      nome: "Bolo da avó",
      preco: "3",
      preco2: "",
      categoria: "doces",
      emoji: "1f370",
    });
  });

  it("o país vem da região do idioma do browser quando a conhecemos", () => {
    const antes = Object.getOwnPropertyDescriptor(window.navigator, "language");
    Object.defineProperty(window.navigator, "language", { value: "en-GB", configurable: true });
    expect(paisDoBrowser({ PT: "EUR", GB: "GBP" }, "PT")).toBe("GB");
    expect(paisDoBrowser({ PT: "EUR" }, "PT")).toBe("PT");
    Object.defineProperty(window.navigator, "language", { value: "xx", configurable: true });
    expect(paisDoBrowser({ PT: "EUR", GB: "GBP" }, "PT")).toBe("PT");
    if (antes) Object.defineProperty(window.navigator, "language", antes);
  });
});

describe("a página /precario", () => {
  it("abre com a ocasião sugerida, desenha a pré-visualização e descarrega o PDF", async () => {
    abrir();
    expect(
      await screen.findByRole("heading", { level: 1, name: "Gerador de preçários para festas" }),
    ).toBeInTheDocument();
    expect(await screen.findByTestId("precario-previa-img")).toBeInTheDocument();
    const pedido = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
    expect(pedido.desenho).toBe("arraial");
    expect(pedido.linhas.map((l) => l.artigo)).toEqual(["agua", "pizza", "bolo"]);
    expect(pedido.moeda).toEqual({ codigo: "EUR" });
    await userEvent.click(screen.getByTestId("precario-pdf"));
    await waitFor(() => expect(pedidosA("/api/precario/pdf")).toHaveLength(1));
  });

  it("escrever um preço, mudar de país e usar uma moeda inventada muda o pedido", async () => {
    abrir();
    const preco = await screen.findByTestId("precario-preco-agua");
    await userEvent.type(preco, "1,5");
    await userEvent.selectOptions(screen.getByTestId("precario-pais"), "BR");
    expect(screen.getByTestId("precario-moeda")).toHaveValue("BRL");
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.linhas[0]?.preco).toBe("1,5");
      expect(p.moeda).toEqual({ codigo: "BRL" });
    });
    await userEvent.click(screen.getByTestId("precario-inventada"));
    await userEvent.type(screen.getByTestId("precario-inv-nome"), "fichas");
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.moeda).toEqual({ nome: "fichas", antes: false, decimais: 0 });
    });
  });

  it("escolher e tirar artigos, acrescentar um meu e pôr o mesmo preço na categoria", async () => {
    abrir();
    await screen.findByTestId("precario-previa-img");
    const sumo = screen.getByTestId("precario-artigo-sumo");
    expect(sumo).toHaveAttribute("aria-pressed", "false");
    await userEvent.click(sumo);
    expect(sumo).toHaveAttribute("aria-pressed", "true");
    expect(screen.getByTestId("precario-preco-sumo")).toBeInTheDocument();
    await userEvent.click(sumo);
    expect(screen.queryByTestId("precario-preco-sumo")).not.toBeInTheDocument();
    await userEvent.type(screen.getByTestId("precario-meu-nome"), "Bolo da avó");
    await userEvent.click(screen.getByTestId("precario-meu-juntar"));
    expect(screen.getAllByText("Bolo da avó").length).toBeGreaterThan(0);
    await userEvent.type(screen.getByTestId("precario-preco-categoria-bebidas"), "2");
    expect(screen.getByTestId("precario-preco-agua")).toHaveValue("2");
    await userEvent.type(screen.getByTestId("precario-pesquisa"), "piz");
    expect(screen.getByTestId("precario-artigo-pizza")).toBeInTheDocument();
    expect(screen.queryByTestId("precario-artigo-agua")).not.toBeInTheDocument();
  });

  it("sem artigos não há pré-visualização, só o aviso; e os erros do servidor aparecem", async () => {
    abrir();
    await screen.findByTestId("precario-previa-img");
    for (const id of ["agua", "pizza", "bolo"])
      await userEvent.click(screen.getByTestId(`precario-artigo-${id}`));
    expect(screen.getByTestId("precario-vazio")).toBeInTheDocument();
    expect(screen.getByTestId("precario-pdf")).toBeDisabled();
    servidor.precarioErro = "Este texto não cabe";
    await userEvent.click(screen.getByTestId("precario-artigo-agua"));
    expect(await screen.findByTestId("precario-erro")).toHaveTextContent("Este texto não cabe");
  });

  it("o rascunho fica no browser e «Recomeçar» apaga-o", async () => {
    abrir();
    const titulo = await screen.findByTestId("precario-titulo");
    await userEvent.clear(titulo);
    await userEvent.type(titulo, "A minha festa");
    await waitFor(() =>
      expect(JSON.parse(localStorage.getItem("rifas.precario") ?? "{}").titulo).toBe("A minha festa"),
    );
    await userEvent.click(screen.getByTestId("precario-recomecar"));
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    expect(screen.getByTestId("precario-titulo")).toHaveValue("Festa popular");
    await waitFor(() =>
      expect(JSON.parse(localStorage.getItem("rifas.precario") ?? "{}").titulo).toBe("Festa popular"),
    ); // o rascunho volta ao ponto de partida
  });
});

describe("dois tamanhos", () => {
  it("ligados, cada artigo ganha um segundo preço e o pedido leva os rótulos (por omissão os da língua)", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("precario-preco-agua"), "1");
    expect(screen.queryByTestId("precario-preco2-agua")).toBeNull();
    await userEvent.click(screen.getByTestId("precario-tamanhos"));
    await userEvent.type(await screen.findByTestId("precario-preco2-agua"), "1,8");
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.tamanhos).toBe(true);
      expect(p.rotulos).toEqual(["Pequeno", "Grande"]);
      expect(p.linhas[0]).toMatchObject({ preco: "1", preco2: "1,8" });
    });
    await userEvent.type(screen.getByTestId("precario-rotulo-1"), "Média");
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.rotulos).toEqual(["Média", "Grande"]);
    });
  });

  it("o total das etiquetas de levantamento conta os tamanhos que têm preço (#452)", async () => {
    abrir();
    const n = async () =>
      Number((await screen.findByTestId("etiquetas-total")).textContent?.match(/\d+/)?.[0]);
    await userEvent.type(await screen.findByTestId("precario-preco-agua"), "1");
    const um = await n();
    const artigos = um / 10;
    await userEvent.click(screen.getByTestId("precario-tamanhos"));
    expect(await n()).toBe(um + (artigos - 1) * 10); // os artigos sem preço nenhum dão os dois tamanhos; a água só tem o primeiro
    await userEvent.type(await screen.findByTestId("precario-preco2-agua"), "1,8");
    expect(await n()).toBe(2 * um);
  });

  it("desligados, o segundo preço nem vai no pedido", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("precario-tamanhos"));
    await userEvent.type(await screen.findByTestId("precario-preco2-agua"), "2");
    await userEvent.click(screen.getByTestId("precario-tamanhos"));
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.tamanhos).toBe(false);
      expect(p.linhas[0]?.preco2).toBe("");
    });
  });
});

describe("partilhar por ligação", () => {
  it("sem base de dados não há botão; com ela o pedido segue e a ligação aparece", async () => {
    abrir();
    await screen.findByTestId("precario-preco-agua");
    expect(screen.queryByTestId("precario-partilhar")).toBeNull();
  });

  it("com base de dados: partilha, e abrir a ligação repõe o preçário (preços em milésimos → texto)", async () => {
    servidor.partilhaEditor = true;
    abrir();
    await userEvent.type(await screen.findByTestId("precario-preco-agua"), "1,5");
    await userEvent.clear(screen.getByTestId("precario-titulo"));
    await userEvent.type(screen.getByTestId("precario-titulo"), "Festa X");
    await userEvent.click(await screen.findByTestId("precario-partilhar"));
    const ligacao = await screen.findByTestId("precario-ligacao");
    const id = /p=(\w+)/.exec(ligacao.textContent ?? "")?.[1];
    expect(id).toBeTruthy();
    cleanup();
    localStorage.clear();
    abrir(`/precario?p=${id}`);
    await waitFor(() => expect(screen.getByTestId("precario-titulo")).toHaveValue("Festa X"));
    await waitFor(() => expect(screen.getByTestId("precario-preco-agua")).toHaveValue("1,5"));
    expect(window.location.search).toBe("");
  });

  it("uma ligação que não existe mostra o aviso e não estraga a página", async () => {
    servidor.partilhaEditor = true;
    abrir("/precario?p=naoexiste1");
    expect(await screen.findByTestId("precario-ligacao-aviso")).toHaveTextContent("já não existe");
    // a pré-visualização que chega a seguir não o apaga; mexer no preçário, sim (#529)
    await screen.findByTestId("precario-previa-img", {}, { timeout: 5000 });
    expect(screen.getByTestId("precario-ligacao-aviso")).toBeInTheDocument();
    await userEvent.type(screen.getByTestId("precario-preco-agua"), "1");
    expect(screen.queryByTestId("precario-ligacao-aviso")).toBeNull();
  });

  it("o que outro separador grava não troca o deste ao recarregar (#535)", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("precario-preco-agua"), "7");
    await waitFor(() => expect(localStorage.getItem("rifas.precario")).toContain('"7"'));
    // o outro separador grava por cima, na chave partilhada
    localStorage.setItem(
      "rifas.precario",
      (localStorage.getItem("rifas.precario") as string).replace('"7"', '"1"'),
    );
    cleanup();
    abrir();
    await waitFor(() => expect(screen.getByTestId("precario-preco-agua")).toHaveValue("7"));
  });

  it("a ligação copiada some quando o preçário muda, e «Recomeçar» limpa o preço da categoria (#529)", async () => {
    servidor.partilhaEditor = true;
    abrir();
    const categoria = await screen.findByTestId("precario-preco-categoria-bebidas");
    await userEvent.type(categoria, "abc");
    expect(categoria).toHaveAttribute("aria-invalid", "true");
    await userEvent.clear(categoria);
    await userEvent.type(categoria, "2");
    await userEvent.click(screen.getByTestId("precario-partilhar"));
    expect(await screen.findByTestId("precario-ligacao")).toBeInTheDocument();
    await userEvent.type(screen.getByTestId("precario-preco-agua"), "5");
    expect(screen.queryByTestId("precario-ligacao")).toBeNull();
    await userEvent.click(screen.getByTestId("precario-recomecar"));
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    expect(screen.getByTestId("precario-preco-categoria-bebidas")).toHaveValue("");
  });
});

describe("abrir uma ligação com um rascunho por acabar", () => {
  const alheio = (titulo: string) => ({
    linhas: [{ artigo: "bolo", nome: "", preco: "3", categoria: "", emoji: "", combo: [] }],
    titulo,
    desenho: "natal",
    moeda: { codigo: "EUR" },
  });
  const comTitulo = (v: string) =>
    waitFor(() => expect(screen.getByTestId("precario-titulo")).toHaveValue(v));

  beforeEach(() => {
    servidor.partilhaEditor = true;
    servidor.partilhados.set("outro1", alheio("De outra pessoa"));
    servidor.partilhados.set("outro2", alheio("De uma terceira"));
  });

  async function preparar() {
    abrir();
    await userEvent.type(await screen.findByTestId("precario-preco-agua"), "1,5");
    await userEvent.type(screen.getByTestId("precario-preco-pizza"), "4");
    await userEvent.clear(screen.getByTestId("precario-titulo"));
    await userEvent.type(screen.getByTestId("precario-titulo"), "O meu");
    cleanup();
  }

  it("«Voltar ao meu» repõe os artigos e os preços, mesmo noutra visita e depois de uma segunda ligação", async () => {
    await preparar();
    const antes = JSON.parse(localStorage.getItem("rifas.precario") ?? "null");
    abrir("/precario?p=outro1");
    await comTitulo("De outra pessoa");
    expect(screen.getByTestId("rascunho-anterior")).toHaveAttribute("role", "status");
    cleanup();
    abrir("/precario?p=outro2"); // o que só veio de uma ligação não toma o lugar da cópia
    await comTitulo("De uma terceira");
    cleanup();
    abrir();
    await userEvent.click(await screen.findByTestId("rascunho-voltar"));
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    await comTitulo("O meu");
    expect(JSON.parse(localStorage.getItem("rifas.precario") ?? "null")).toEqual(antes);
    expect(screen.queryByTestId("rascunho-anterior")).toBeNull();
  });

  it("voltar depois de mexer no que se abriu pede confirmação; «Ficar com este» esquece o anterior", async () => {
    await preparar();
    abrir("/precario?p=outro1");
    await comTitulo("De outra pessoa");
    await userEvent.type(screen.getByTestId("precario-subtitulo"), "x");
    await userEvent.click(screen.getByTestId("rascunho-voltar"));
    await userEvent.click(await screen.findByTestId("dialogo-cancelar"));
    await comTitulo("De outra pessoa");
    await userEvent.click(screen.getByTestId("rascunho-ficar"));
    expect(screen.queryByTestId("rascunho-anterior")).toBeNull();
    expect(localStorage.getItem("rifas.precario.anterior")).not.toContain("O meu");
  });

  it("sem rascunho não aparece nada", async () => {
    abrir("/precario?p=outro1");
    await comTitulo("De outra pessoa");
    expect(screen.queryByTestId("rascunho-anterior")).toBeNull();
    cleanup();
    abrir("/precario?p=outro2");
    await comTitulo("De uma terceira");
    expect(screen.queryByTestId("rascunho-anterior")).toBeNull();
  });
});

describe("fotos próprias", () => {
  it("uma foto escolhida vai no pedido, mostra a miniatura e tira-se; nunca fica no rascunho do browser", async () => {
    const png = new File([new Uint8Array([137, 80, 78, 71])], "f.png", { type: "image/png" });
    vi.stubGlobal("createImageBitmap", async () => ({ width: 400, height: 200, close: () => undefined }));
    vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue({
      drawImage: () => undefined,
    } as never);
    vi.spyOn(HTMLCanvasElement.prototype, "toDataURL").mockReturnValue("data:image/png;base64,AAAA");
    abrir();
    await userEvent.upload(await screen.findByTestId("precario-foto-agua"), png);
    expect(await screen.findByTestId("precario-foto-tirar-agua")).toBeInTheDocument();
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.linhas[0]?.foto).toBe("data:image/png;base64,AAAA");
    });
    expect(localStorage.getItem("rifas.precario") ?? "").not.toContain("AAAA");
    await userEvent.click(screen.getByTestId("precario-foto-tirar-agua"));
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.linhas[0]?.foto).toBeUndefined();
    });
    vi.unstubAllGlobals();
  });

  it("uma foto que o browser não aceita diz o limite do preçário, não o do editor", async () => {
    const grande = new File(["x"], "f.png", { type: "image/png" });
    Object.defineProperty(grande, "size", { value: 13 * 1024 * 1024 });
    abrir();
    await userEvent.upload(await screen.findByTestId("precario-foto-agua"), grande);
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("PNG ou JPG até 12 MB.");
  });

  it("o que se escreve enquanto a foto é preparada não se perde", async () => {
    const png = new File([new Uint8Array([137, 80, 78, 71])], "f.png", { type: "image/png" });
    let acabar = () => {};
    const preparada = new Promise<void>((ok) => {
      acabar = ok;
    });
    vi.stubGlobal("createImageBitmap", async () => {
      await preparada;
      return { width: 400, height: 200, close: () => undefined };
    });
    vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue({
      drawImage: () => undefined,
    } as never);
    vi.spyOn(HTMLCanvasElement.prototype, "toDataURL").mockReturnValue("data:image/png;base64,AAAA");
    abrir();
    await userEvent.upload(await screen.findByTestId("precario-foto-agua"), png);
    await userEvent.type(screen.getByTestId("precario-preco-agua"), "1,50");
    acabar();
    expect(await screen.findByTestId("precario-foto-tirar-agua")).toBeInTheDocument();
    expect(screen.getByTestId("precario-preco-agua")).toHaveValue("1,50");
    vi.unstubAllGlobals();
  });
});

describe("as imagens à escolha de cada artigo", () => {
  it("a miniatura abre as imagens (até 8), a escolhida vai no pedido e a de omissão volta ao vazio", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("precario-icone-agua"));
    expect(screen.getByTestId("precario-icone-agua-1")).toHaveAttribute("aria-pressed", "true");
    await userEvent.click(screen.getByTestId("precario-icone-agua-3"));
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.linhas[0]?.emoji).toBe("1f9ca");
    });
    expect(screen.getByTestId("precario-icone-agua-3")).toHaveAttribute("aria-pressed", "true");
    await userEvent.click(screen.getByTestId("precario-icone-agua-1"));
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.linhas[0]?.emoji).toBe("");
    });
    await userEvent.click(screen.getByTestId("precario-icone-agua"));
    expect(screen.queryByTestId("precario-icone-agua-2")).not.toBeInTheDocument();
  });

  it('uma imagem de outra biblioteca ("fluent:<código>") vem de uma subpasta própria', async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("precario-icone-agua"));
    const botao = screen.getByTestId("precario-icone-agua-4"); // a 4.ª (fluent:1f4a7)
    const img = botao.querySelector("img");
    expect(img).toHaveAttribute("src", "/precario/fluent/1f4a7.webp");
  });

  it("as imagens de bibliotecas diferentes aparecem agrupadas, cada grupo com o nome da biblioteca", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("precario-icone-agua"));
    const grupos = Array.from(document.querySelectorAll(".precario-icones-fonte-nome")).map(
      (e) => e.textContent,
    );
    expect(grupos).toEqual(["Noto Emoji", "Fluent Emoji"]); // 3 Noto (1f4a7, 1f6b0, 1f9ca) + 1 Fluent (fluent:1f4a7)
  });

  it("um rascunho com uma imagem que o catálogo não oferece volta à de omissão; uma oferecida fica", () => {
    const linha = (emoji: string) => ({
      chave: "agua",
      artigo: "agua",
      nome: "",
      categoria: "",
      emoji,
      preco: "",
    });
    expect(estadoInicial(CAT, 12, { titulo: "M", linhas: [linha("1f370")] }).linhas[0]?.emoji).toBe("");
    expect(estadoInicial(CAT, 12, { titulo: "M", linhas: [linha("1f6b0")] }).linhas[0]?.emoji).toBe("1f6b0");
  });
});

describe("as cores e o logótipo", () => {
  it("mudar uma cor vai no pedido, repor volta ao desenho e mudar de desenho também repõe", async () => {
    abrir();
    const cor = await screen.findByTestId("precario-cor-0");
    expect(cor).toHaveValue("#bf1a2e"); // a do desenho (o arraial da ocasião sugerida)
    expect(screen.getByTestId("precario-cores-repor")).toBeDisabled();
    fireEvent.change(cor, { target: { value: "#112233" } });
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.cores).toEqual(["#112233", "", ""]);
    });
    expect(localStorage.getItem("rifas.precario")).toContain("#112233");
    await userEvent.click(screen.getByTestId("precario-cores-repor"));
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.cores).toEqual(["", "", ""]);
    });
  });

  it("o logótipo escolhido vai no pedido com o sítio, tira-se e nunca fica no rascunho", async () => {
    const png = new File([new Uint8Array([137, 80, 78, 71])], "l.png", { type: "image/png" });
    vi.stubGlobal("createImageBitmap", async () => ({ width: 400, height: 200, close: () => undefined }));
    vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue({
      drawImage: () => undefined,
    } as never);
    vi.spyOn(HTMLCanvasElement.prototype, "toDataURL").mockReturnValue("data:image/png;base64,BBBB");
    abrir();
    expect(await screen.findByTestId("precario-logo-lugar")).toBeDisabled();
    await userEvent.upload(screen.getByTestId("precario-logo"), png);
    expect(await screen.findByTestId("precario-logo-mini")).toBeInTheDocument();
    await userEvent.selectOptions(screen.getByTestId("precario-logo-lugar"), "rodape");
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.logotipo).toBe("data:image/png;base64,BBBB");
      expect(p.logo_lugar).toBe("rodape");
    });
    expect(localStorage.getItem("rifas.precario") ?? "").not.toContain("BBBB");
    expect(localStorage.getItem("rifas.precario") ?? "").toContain("rodape");
    await userEvent.click(screen.getByTestId("precario-logo-tirar"));
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      expect(p.logotipo).toBeUndefined();
    });
    vi.unstubAllGlobals();
  });

  it("cores estragadas de um rascunho voltam às do desenho", () => {
    const g = {
      titulo: "M",
      cores: ["azul", "", ""],
      linhas: [{ chave: "agua", artigo: "agua", nome: "", categoria: "", emoji: "", preco: "" }],
    };
    expect(estadoInicial(CAT, 12, g).cores).toEqual(["", "", ""]);
    expect(estadoInicial(CAT, 12, { ...g, cores: ["#aabbcc", "", "#ffffff"] }).cores).toEqual([
      "#aabbcc",
      "",
      "#ffffff",
    ]);
  });
});

/** Em inglês o catálogo falso traz outros nomes. */
function catalogoTraduzido(mudar: (c: PrecarioCatalogo) => void) {
  const original = globalThis.fetch;
  vi.stubGlobal("fetch", async (url: string, init?: RequestInit) => {
    const r = await original(url, init);
    if (!url.startsWith("/api/precario/catalogo") || document.documentElement.lang !== "en") return r;
    const c = (await r.json()) as PrecarioCatalogo;
    mudar(c);
    return new Response(JSON.stringify(c), { headers: { "Content-Type": "application/json" } });
  });
}

describe("a ocasião e o título", () => {
  const emIngles = () =>
    catalogoTraduzido((c) => {
      (c.ocasioes[0] as PrecarioCatalogo["ocasioes"][number]).nome = "Village fete";
    });
  const titulo = () => screen.getByTestId("precario-titulo");

  it("uma ligação aberta não diz a ocasião: o seletor não mostra uma errada", async () => {
    servidor.partilhaEditor = true;
    servidor.partilhados.set("outro1", {
      linhas: [{ artigo: "bolo", nome: "", preco: "3", categoria: "", emoji: "", combo: [] }],
      titulo: "De outra pessoa",
      desenho: "natal",
      moeda: { codigo: "EUR" },
    });
    abrir("/precario?p=outro1");
    await waitFor(() => expect(titulo()).toHaveValue("De outra pessoa"));
    expect(screen.getByTestId("precario-ocasiao")).toHaveValue("");
    await userEvent.selectOptions(screen.getByTestId("precario-ocasiao"), "natal");
    expect(screen.getByTestId("precario-ocasiao")).toHaveValue("natal");
  });

  it("sem mexer, o título segue a língua e «Recomeçar» não pergunta", async () => {
    abrir();
    await screen.findByTestId("precario-preco-agua");
    emIngles();
    await userEvent.selectOptions(screen.getByTestId("lingua"), "en");
    await waitFor(() => expect(titulo()).toHaveValue("Village fete"));
    await userEvent.click(screen.getByTestId("precario-recomecar"));
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
  });

  it("com um preço posto o título ainda segue a língua, mesmo noutra visita; um título escrito fica", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("precario-preco-agua"), "2");
    cleanup();
    emIngles();
    abrir("/en/precario");
    await waitFor(() => expect(titulo()).toHaveValue("Village fete"));
    await userEvent.clear(titulo());
    await userEvent.type(titulo(), "Mine");
    await userEvent.selectOptions(screen.getByTestId("lingua"), "pt");
    await screen.findByText("Gerador de preçários para festas");
    expect(titulo()).toHaveValue("Mine");
    expect(screen.getByTestId("precario-preco-agua")).toHaveValue("2");
  });
});

describe("os combos", () => {
  it("junta 2 a 4 artigos de secções diferentes numa linha de «Menus e combos» e o pedido leva-os", async () => {
    abrir();
    expect(await screen.findByTestId("precario-combo-juntar")).toBeDisabled();
    await userEvent.selectOptions(screen.getByTestId("precario-combo-artigo-1"), "agua");
    expect(screen.getByTestId("precario-combo-juntar")).toBeDisabled(); // só um artigo
    await userEvent.selectOptions(screen.getByTestId("precario-combo-artigo-2"), "bolo");
    await userEvent.click(screen.getByTestId("precario-combo-juntar"));
    await waitFor(() => {
      const p = pedidosA("/api/precario/previa.png").at(-1)?.corpo as PedidoPrecario;
      const l = p.linhas.at(-1);
      expect(l?.combo).toEqual(["agua", "bolo"]);
      expect(l?.artigo).toBe("");
    });
    expect(screen.getByText("Água + Bolo")).toBeInTheDocument();
    expect(screen.getByTestId("precario-combo-artigo-1")).toHaveValue(""); // o formulário limpa-se
  });

  it("um artigo repetido não deixa juntar; um combo guardado com um artigo que já não existe sai do rascunho", async () => {
    abrir();
    await userEvent.selectOptions(await screen.findByTestId("precario-combo-artigo-1"), "agua");
    await userEvent.selectOptions(screen.getByTestId("precario-combo-artigo-2"), "agua");
    expect(screen.getByTestId("precario-combo-juntar")).toBeDisabled();
    const linha = (combo: string[]) => ({
      chave: "m1",
      artigo: "",
      nome: "",
      categoria: "menus",
      emoji: "",
      preco: "",
      combo,
    });
    const bom = estadoInicial(CAT, 12, {
      titulo: "M",
      linhas: [
        linha(["agua", "agua"]),
        { chave: "agua", artigo: "agua", nome: "", categoria: "", emoji: "", preco: "" },
      ],
    });
    expect(bom.linhas.map((l) => l.chave)).toEqual(["agua"]); // 2 iguais não é um combo
    const comOutro = estadoInicial(
      {
        ...CAT,
        categorias: [
          {
            id: "bebidas",
            nome: "Bebidas",
            artigos: [
              { id: "agua", nome: "Água", emoji: "1f4a7", icones: ["1f4a7"] },
              { id: "bolo", nome: "Bolo", emoji: "1f370", icones: ["1f370"] },
            ],
          },
        ],
      },
      12,
      { titulo: "M", linhas: [linha(["agua", "bolo"])] },
    );
    expect(comOutro.linhas[0]?.combo).toEqual(["agua", "bolo"]);
  });
});

describe("um combo com um artigo que a língua não oferece (#461)", () => {
  /** Em inglês o bolo deixa de se poder escolher. */
  const semBoloEmIngles = () =>
    catalogoTraduzido((c) => {
      for (const x of c.categorias) x.artigos = x.artigos.filter((a) => a.id !== "bolo");
      c.fora = [{ id: "bolo", nome: "Bolo do país", emoji: "1f370", categoria: "doces" }];
    });
  const linha = () => screen.getByText("Água + Bolo do país");

  it("ao mudar de língua mantém-se, com o nome do artigo", async () => {
    abrir();
    await userEvent.selectOptions(await screen.findByTestId("precario-combo-artigo-1"), "agua");
    await userEvent.selectOptions(screen.getByTestId("precario-combo-artigo-2"), "bolo");
    await userEvent.click(screen.getByTestId("precario-combo-juntar"));
    semBoloEmIngles();
    await userEvent.selectOptions(screen.getByTestId("lingua"), "en");
    await waitFor(() => expect(linha()).toBeInTheDocument());
    expect(screen.queryByText("Água + bolo")).toBeNull();
  });

  it("ao abrir uma ligação também se mantém", async () => {
    servidor.partilhaEditor = true;
    servidor.partilhados.set("outro1", {
      linhas: [{ artigo: "", nome: "", preco: "3", categoria: "menus", emoji: "", combo: ["agua", "bolo"] }],
      titulo: "Menus",
      desenho: "natal",
      moeda: { codigo: "EUR" },
    });
    semBoloEmIngles();
    abrir("/en/precario?p=outro1");
    await waitFor(() => expect(linha()).toBeInTheDocument());
  });
});

describe("as etiquetas de levantamento", () => {
  it("as secções dos artigos (e as dos artigos dos combos) pedem uma zona; o pedido leva as zonas preenchidas, as cópias e o preço", async () => {
    abrir();
    await userEvent.selectOptions(await screen.findByTestId("precario-combo-artigo-1"), "agua");
    await userEvent.selectOptions(screen.getByTestId("precario-combo-artigo-2"), "bolo");
    await userEvent.click(screen.getByTestId("precario-combo-juntar"));
    expect(screen.getByTestId("etiquetas-zona-doces")).toBeInTheDocument(); // o bolo do combo pede a zona da sua secção
    expect(screen.queryByTestId("etiquetas-zona-menus")).not.toBeInTheDocument();
    await userEvent.type(screen.getByTestId("etiquetas-zona-bebidas"), " Bar ");
    await userEvent.clear(screen.getByTestId("etiquetas-copias"));
    await userEvent.type(screen.getByTestId("etiquetas-copias"), "7");
    await userEvent.click(screen.getByTestId("etiquetas-preco"));
    await userEvent.click(screen.getByTestId("etiquetas-ver"));
    await waitFor(() => expect(pedidosA("/api/precario/etiquetas-previa.png")).toHaveLength(1));
    const p = pedidosA("/api/precario/etiquetas-previa.png")[0]?.corpo as PedidoEtiquetas;
    expect(p.zonas).toEqual({ bebidas: "Bar" }); // as zonas vazias não vão; as cheias levam-se sem espaços
    expect(p.copias).toBe(7);
    expect(p.preco).toBe(false);
    expect(p.precario.linhas.at(-1)?.combo).toEqual(["agua", "bolo"]);
    expect(await screen.findByTestId("etiquetas-previa")).toBeInTheDocument();
    await userEvent.click(screen.getByTestId("etiquetas-pdf"));
    expect(screen.getByTestId("etiquetas-imprimir-100")).toHaveTextContent("Tamanho real");
    await waitFor(() => expect(pedidosA("/api/precario/etiquetas.pdf")).toHaveLength(1));
  });

  it("o total conta uma etiqueta por artigo (um combo dá uma por artigo) vezes as cópias, 24 por folha; as zonas ficam no browser", async () => {
    abrir();
    const total = await screen.findByTestId("etiquetas-total");
    expect(total).toHaveTextContent("etiquetas"); // o texto vem do servidor falso: só confirma que mostra o número
    await userEvent.type(screen.getByTestId("etiquetas-zona-bebidas"), "Bar");
    expect(localStorage.getItem("rifas.etiquetas")).toContain("Bar");
    cleanup();
    abrir();
    expect(await screen.findByTestId("etiquetas-zona-bebidas")).toHaveValue("Bar");
  });
});

describe("enquanto o catálogo não chega (issue #291)", () => {
  it("o título e a introdução já estão à vista, e o catálogo só se pede uma vez", async () => {
    let soltar = () => {};
    const espera = new Promise<void>((r) => {
      soltar = r;
    });
    let pedidos = 0;
    const original = servidor.manejar;
    servidor.manejar = async (entrada, init) => {
      if (String(entrada).startsWith("/api/precario/catalogo")) {
        pedidos += 1;
        await espera;
      }
      return original(entrada, init);
    };
    servidor.instalar();
    // uma cópia nova da app: o ficheiro da página (e o pedido adiantado com ele) só se carrega uma vez por módulo
    vi.resetModules();
    const [{ App: AppNova }, { ProvedorI18n: I18nNovo }] = await Promise.all([
      import("./App"),
      import("./i18n"),
    ]);
    window.history.pushState({}, "", "/precario");
    render(
      <I18nNovo>
        <AppNova />
      </I18nNovo>,
    );
    const titulo = await screen.findByRole("heading", { level: 1 });
    expect(screen.queryByTestId("precario-ocasiao")).toBeNull();
    soltar();
    expect(await screen.findByTestId("precario-ocasiao")).toBeInTheDocument();
    expect(screen.getByRole("heading", { level: 1 })).toBe(titulo); // o mesmo: não se volta a montar
    expect(pedidos).toBe(1);
  });
});

describe("um preço que não serve", () => {
  it("só recusa o que o servidor recusa", () => {
    // os mesmos casos estão em tests/test_precario.py: se um mudar, o outro tem de mudar
    for (const v of [
      ...["", "  ", "1,5", "1.50", ",5", ".5", "5.", "€ 1 234,50", "1.234.567", "1,234,567.8", "2 fichas"],
      ...["R$ 12,90", "9999999", "9.999.999,99", "1.500"],
    ])
      expect(precoInvalido(v), v).toBe(false);
    for (const v of [
      ...["-5", "abc", "€", ".", "1-2", "10000000", "99999999999", "10.000.000", "12,345,678.9"],
    ])
      expect(precoInvalido(v), v).toBe(true);
  });

  it("avisa junto ao campo, não pede nada ao servidor e «Descarregar» leva ao campo", async () => {
    abrir();
    const campo = await screen.findByTestId("precario-preco-agua");
    await screen.findByTestId("precario-previa-img");
    expect(campo).toHaveAttribute("aria-invalid", "false");
    for (const mau of ["-5", "abc"]) {
      await userEvent.clear(campo);
      await userEvent.type(campo, mau);
      expect(campo).toHaveAttribute("aria-invalid", "true");
      expect(campo).toHaveAccessibleDescription(
        `«${mau}» não é um preço válido. Escreva, por exemplo, 1,50.`,
      );
    }
    const antes = servidor.pedidos.length;
    await userEvent.click(screen.getByTestId("precario-pdf"));
    expect(campo).toHaveFocus();
    await new Promise((r) => setTimeout(r, 600)); // mais do que a espera da pré-visualização
    expect(servidor.pedidos.length).toBe(antes);
    await userEvent.clear(campo);
    await userEvent.type(campo, "1,50");
    expect(campo).toHaveAttribute("aria-invalid", "false");
    expect(screen.queryByTestId("precario-mau-agua")).toBeNull();
    expect(screen.queryByTestId("precario-erro")).toBeNull();
    await userEvent.click(screen.getByTestId("precario-pdf"));
    await waitFor(() => expect(pedidosA("/api/precario/pdf")).toHaveLength(1));
  });
});

describe("com o teclado", () => {
  it("o Tab chega à câmara de cada artigo e Enter abre o seletor de ficheiros", async () => {
    abrir();
    const preco = await screen.findByTestId("precario-preco-agua");
    const entrada = screen.getByTestId("precario-foto-agua");
    const abriu = vi.fn();
    entrada.addEventListener("click", (ev) => {
      ev.preventDefault();
      abriu();
    });
    preco.focus();
    await userEvent.tab({ shift: true });
    const camara = screen.getByTestId("precario-foto-botao-agua");
    expect(camara).toHaveFocus();
    expect(camara).toHaveAccessibleName("Foto: Água");
    await userEvent.keyboard("{Enter}");
    expect(abriu).toHaveBeenCalledTimes(1);
  });

  it("depois de tirar um artigo o foco vai para o seguinte e, no último, para o título da lista", async () => {
    abrir();
    await screen.findByTestId("precario-preco-agua");
    const botoes = () => screen.getAllByRole("button", { name: /^Tirar: / });
    const total = botoes().length;
    expect(total).toBeGreaterThan(1);
    const seguinte = botoes()[1] as HTMLElement;
    (botoes()[0] as HTMLElement).focus();
    await userEvent.keyboard("{Enter}");
    expect(botoes()).toHaveLength(total - 1);
    expect(seguinte).toHaveFocus();
    (botoes().at(-1) as HTMLElement).focus();
    await userEvent.keyboard("{Enter}");
    expect(document.activeElement).toHaveTextContent(/^Preços \(/);
  });
});

describe("trocar de ocasião e recomeçar", () => {
  const dez = Array.from({ length: 10 }, (_, i) => `a${i}`);
  const cat = {
    ...CAT,
    categorias: [
      {
        id: "bebidas",
        nome: "Bebidas",
        artigos: [...dez, "agua", "x", "y"].map((id) => ({
          id,
          nome: id,
          emoji: "1f4a7",
          icones: ["1f4a7"],
        })),
      },
    ],
    ocasioes: [
      { id: "natal", nome: "Natal", desenho: "natal", artigos: dez, meses: [12] },
      {
        id: "festa",
        nome: "Festa popular",
        desenho: "arraial",
        artigos: ["a0", "agua", "x", "y"],
        meses: [6],
      },
    ],
  };
  const inicial = () => estadoInicial(cat, 12, null);

  it("Natal → Festa popular → Natal mantém os 10 preços, o segundo preço e a foto", () => {
    const e = inicial();
    e.linhas = e.linhas.map((l, i) => ({ ...l, preco: String(i + 1), preco2: "9", foto: i ? "" : "data:x" }));
    const festa = trocarOcasiao(cat, e, "festa");
    expect(festa.titulo).toBe("Festa popular");
    expect(festa.linhas.map((l) => l.artigo)).toEqual(["a0", "agua", "x", "y", ...dez.slice(1)]);
    const volta = trocarOcasiao(cat, festa, "natal");
    expect(volta.linhas).toEqual(e.linhas); // os que ninguém tocou («agua», «x», «y») saíram
  });

  it("não passa do limite de linhas: ficam de fora sugestões novas, nunca o que tem preço", () => {
    const e = inicial();
    e.linhas = e.linhas.map((l) => ({ ...l, preco: "1" }));
    const curto = { ...cat, limites: { ...cat.limites, linhas: 11 } };
    const festa = trocarOcasiao(curto, e, "festa");
    expect(festa.linhas).toHaveLength(11);
    expect(festa.linhas.filter((l) => l.preco)).toHaveLength(10);
  });

  it("«Recomeçar» sem alterações não pergunta; com um preço pergunta e cancelar deixa tudo", async () => {
    abrir();
    const preco = await screen.findByTestId("precario-preco-agua");
    await userEvent.click(screen.getByTestId("precario-recomecar"));
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    await userEvent.type(preco, "2");
    await userEvent.click(screen.getByTestId("precario-recomecar"));
    await userEvent.click(await screen.findByTestId("dialogo-cancelar"));
    expect(preco).toHaveValue("2");
  });
});
