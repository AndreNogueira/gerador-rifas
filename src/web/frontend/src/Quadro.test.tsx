import { act, cleanup, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { avisarErro } from "./erroCliente";
import { ProvedorI18n } from "./i18n";
import { impressao, legivel, ligacaoPorSortear } from "./listaSorteio";
import { CHAVE_QUADRO, deTexto, NOVO, paraTexto, type Quadro } from "./quadro";
import { fazerImagens } from "./quadroImagem";
import { ServidorFalso } from "./servidor-falso";

vi.mock("./quadroImagem", () => ({
  fazerImagens: vi.fn(async () => [new File(["x"], "quadro-de-numeros.png", { type: "image/png" })]),
}));

const t = (id: string) => screen.getByTestId(id);
const guardado = () => deTexto(localStorage.getItem(CHAVE_QUADRO) as string);
const numero = (n: number) => t("quadro-grelha").querySelector<HTMLElement>(`[data-n="${n}"]`) as HTMLElement;
const quadro = (ocupados: [number, string][], mais: Partial<Quadro> = {}): Quadro => ({
  ...NOVO,
  ...mais,
  ocupados: new Map(ocupados),
});

let servidor: ServidorFalso;
let blobs: Blob[];
let u: ReturnType<typeof userEvent.setup>;

beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  blobs = [];
  URL.createObjectURL = vi.fn((b: Blob) => {
    blobs.push(b);
    return `blob:${blobs.length}`;
  }) as typeof URL.createObjectURL;
  URL.revokeObjectURL = vi.fn();
  window.scrollTo = vi.fn() as typeof window.scrollTo;
  u = userEvent.setup();
});
afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});

async function abrir(q?: Quadro, caminho = "/quadro-de-numeros") {
  if (q) localStorage.setItem(CHAVE_QUADRO, paraTexto(q));
  window.history.pushState({}, "", caminho);
  const pagina = render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  await screen.findByText(/^Quadro de números da rifa/);
  return pagina;
}
const ficheiroDe = (texto: string) => new File([texto], "quadro.json", { type: "application/json" });

describe("marcar números (#502)", () => {
  it("um toque ocupa, o nome é opcional, e tudo fica guardado neste browser", async () => {
    const pagina = await abrir();
    expect(numero(12)).toHaveAccessibleName("12, livre");
    expect(t("quadro-nome")).toBeDisabled();
    await u.click(numero(12));
    expect(numero(12)).toHaveAccessibleName("12, ocupado");
    expect(t("quadro-escolhido")).toHaveTextContent("12, ocupado");
    await u.type(t("quadro-nome"), "Ana");
    expect(numero(12)).toHaveAccessibleName("12, ocupado, Ana");
    expect(numero(12)).toHaveTextContent(/^12$/); // o nome não se vê no quadrado: uma captura do ecrã não o mostra
    expect(screen.getByLabelText("Ocupados: 1")).toBeInTheDocument();
    expect(screen.getByLabelText("Livres: 99")).toBeInTheDocument();
    pagina.unmount();
    await abrir();
    expect(numero(12)).toHaveAccessibleName("12, ocupado, Ana");
  });

  it("tocar num ocupado não o liberta; libertá-lo por engano desfaz-se com o nome", async () => {
    await abrir(quadro([[12, "Ana"]]));
    await u.click(numero(12));
    expect(t("quadro-nome")).toHaveValue("Ana");
    await u.click(t("quadro-libertar"));
    expect(numero(12)).toHaveAccessibleName("12, livre");
    expect(numero(12)).toHaveFocus();
    await u.click(t("quadro-desfazer"));
    expect(numero(12)).toHaveAccessibleName("12, ocupado, Ana");
    expect(guardado().ocupados.get(12)).toBe("Ana");
  });

  it("o nome escrito desfaz-se de uma vez, e o toque a seguir", async () => {
    await abrir();
    await u.click(numero(5));
    await u.type(t("quadro-nome"), "Rui");
    await u.click(t("quadro-desfazer"));
    expect(numero(5)).toHaveAccessibleName("5, ocupado");
    await u.click(t("quadro-desfazer"));
    expect(numero(5)).toHaveAccessibleName("5, livre");
    expect(t("quadro-desfazer")).toHaveAttribute("aria-disabled", "true");
  });

  it("com o teclado: um só Tab, setas, Enter para ocupar e outra vez para escrever o nome", async () => {
    await abrir();
    expect(t("quadro-grelha").querySelectorAll('[tabindex="0"]')).toHaveLength(1);
    act(() => numero(1).focus());
    await u.keyboard("{ArrowRight}{ArrowDown}"); // sem largura (jsdom) são 5 por linha
    expect(numero(7)).toHaveFocus();
    await u.keyboard("{Home}");
    expect(numero(6)).toHaveFocus();
    await u.keyboard("{End}{ArrowUp}{ArrowUp}");
    expect(numero(5)).toHaveFocus(); // na 1.ª linha já não sobe
    await u.keyboard("{Control>}{End}{/Control}");
    expect(numero(100)).toHaveFocus();
    expect(t("quadro-grelha").querySelectorAll('[tabindex="0"]')).toHaveLength(1);
    await u.keyboard("{Enter}");
    expect(numero(100)).toHaveAccessibleName("100, ocupado");
    expect(numero(100)).toHaveFocus();
    await u.keyboard("{Enter}Ana{Enter}");
    expect(numero(100)).toHaveAccessibleName("100, ocupado, Ana");
    expect(numero(100)).toHaveFocus();
  });

  it("os filtros e a procura; um número acabado de marcar não foge debaixo do dedo", async () => {
    await abrir(
      quadro([
        [3, "Zé"],
        [30, "Ana"],
      ]),
    );
    const vistos = () => within(t("quadro-grelha")).getAllByRole("gridcell").length;
    await u.click(t("quadro-filtro-livres"));
    expect(vistos()).toBe(98);
    await u.click(numero(4));
    expect(vistos()).toBe(98);
    await u.click(t("quadro-filtro-ocupados"));
    expect(vistos()).toBe(3);
    await u.type(t("quadro-procurar"), "ze"); // sem acento
    expect(vistos()).toBe(1);
    await u.clear(t("quadro-procurar"));
    await u.type(t("quadro-procurar"), "xpto");
    expect(t("quadro-nada")).toBeInTheDocument();
  });
});

describe("o intervalo", () => {
  const mudar = async (de: string, ate: string) => {
    await u.clear(t("quadro-de"));
    await u.type(t("quadro-de"), de);
    await u.clear(t("quadro-ate"));
    await u.type(t("quadro-ate"), ate);
    await u.click(t("quadro-aplicar"));
  };

  it("encurtar com números ocupados de fora pergunta antes, e nada se perde ao cancelar", async () => {
    await abrir(
      quadro([
        [3, "Ana"],
        [90, "Rui"],
      ]),
    );
    await mudar("1", "50");
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("(1): 90.");
    await u.click(t("dialogo-cancelar"));
    expect(guardado().ocupados.size).toBe(2);
    await u.click(t("quadro-aplicar"));
    await u.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(guardado()).toEqual(quadro([[3, "Ana"]], { ate: 50 })));
    await u.click(t("quadro-desfazer"));
    expect(guardado().ocupados.get(90)).toBe("Rui");
  });

  it("alargar não pergunta nada, e o que não serve diz porquê", async () => {
    await abrir(quadro([[3, "Ana"]]));
    await mudar("0", "999");
    expect(guardado()).toEqual(quadro([[3, "Ana"]], { de: 0, ate: 999 }));
    for (const [de, ate] of [
      ["0", "1000"],
      ["10", "1"],
      ["a", "5"],
    ] as const) {
      await mudar(de, ate);
      expect(t("quadro-intervalo-erro")).toBeInTheDocument();
    }
    expect(guardado().ate).toBe(999);
  });
});

describe("guardar neste browser", () => {
  it("sem espaço, avisa e continua a funcionar; quando volta a haver, grava tudo", async () => {
    await abrir();
    const setItem = vi.spyOn(Storage.prototype, "setItem").mockImplementation(() => {
      throw new DOMException("cheio", "QuotaExceededError");
    });
    await u.click(numero(1));
    await u.click(numero(2));
    expect(t("quadro-por-guardar")).toBeInTheDocument();
    expect(numero(1)).toHaveAccessibleName("1, ocupado");
    setItem.mockRestore();
    await u.click(numero(3));
    expect(screen.queryByTestId("quadro-por-guardar")).toBeNull();
    expect([...guardado().ocupados.keys()]).toEqual([1, 2, 3]);
  });

  it("com os dados do browser bloqueados, a página abre e avisa", async () => {
    const getItem = Storage.prototype.getItem;
    vi.spyOn(Storage.prototype, "getItem").mockImplementation(function (this: Storage, k: string) {
      if (k === CHAVE_QUADRO) throw new DOMException("bloqueado", "SecurityError");
      return getItem.call(this, k);
    });
    await abrir();
    expect(t("quadro-por-guardar")).toBeInTheDocument();
    await u.click(numero(1));
    expect(numero(1)).toHaveAccessibleName("1, ocupado");
  });

  it("dados estragados não se tocam sem a pessoa dizer", async () => {
    localStorage.setItem(CHAVE_QUADRO, "{estragado");
    await abrir();
    expect(t("quadro-ilegivel")).toBeInTheDocument();
    expect(screen.queryByTestId("quadro-grelha")).toBeNull();
    expect(localStorage.getItem(CHAVE_QUADRO)).toBe("{estragado");
    await u.click(t("quadro-apagar"));
    await u.click(await screen.findByTestId("dialogo-ok"));
    expect(await screen.findByTestId("quadro-grelha")).toBeInTheDocument();
    expect(localStorage.getItem(CHAVE_QUADRO)).toBeNull();
  });

  it("dois separadores: o que o outro gravou aparece e nunca se perde", async () => {
    await abrir();
    await u.click(numero(1));
    // o outro separador grava; o evento ainda não chegou
    localStorage.setItem(
      CHAVE_QUADRO,
      paraTexto(
        quadro([
          [1, "Ana"],
          [2, "Rui"],
        ]),
      ),
    );
    await u.click(numero(3));
    expect([...guardado().ocupados]).toEqual([
      [1, "Ana"],
      [2, "Rui"],
      [3, ""],
    ]);
    localStorage.removeItem(CHAVE_QUADRO); // «Apagar tudo» no outro
    act(() => void window.dispatchEvent(new StorageEvent("storage", { key: CHAVE_QUADRO })));
    expect(numero(1)).toHaveAccessibleName("1, livre");
    expect(t("quadro-desfazer")).toHaveAttribute("aria-disabled", "true"); // o que se apagou lá não volta por aqui
  });

  it("«Apagar tudo» pede confirmação e não deixa nada", async () => {
    await abrir(quadro([[3, "Ana"]], { titulo: "Rifa" }));
    await u.click(t("quadro-apagar"));
    await u.click(await screen.findByTestId("dialogo-cancelar"));
    expect(guardado().ocupados.size).toBe(1);
    await u.click(t("quadro-apagar"));
    await u.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(localStorage.getItem(CHAVE_QUADRO)).toBeNull());
    expect(t("quadro-titulo")).toHaveValue("");
    expect(numero(3)).toHaveAccessibleName("3, livre");
    expect(t("quadro-desfazer")).toHaveAttribute("aria-disabled", "true");
  });
});

describe("o ficheiro", () => {
  it("guarda-se e volta a abrir noutro aparelho", async () => {
    const q = quadro([[3, "Ana"]], { titulo: "Rifa" });
    const pagina = await abrir(q);
    await u.click(t("quadro-guardar"));
    const texto = await (blobs.at(-1) as Blob).text();
    pagina.unmount();
    localStorage.clear();
    await abrir();
    await u.upload(t("quadro-ficheiro"), ficheiroDe(texto));
    await waitFor(() => expect(guardado()).toEqual(q)); // o quadro estava vazio: não pergunta
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
  });

  it("pergunta antes de substituir um quadro com dados, e desfaz-se", async () => {
    await abrir(quadro([[3, "Ana"]]));
    const outro = ficheiroDe(paraTexto(quadro([[9, "Rui"]])));
    await u.upload(t("quadro-ficheiro"), outro);
    await u.click(await screen.findByTestId("dialogo-cancelar"));
    expect([...guardado().ocupados.keys()]).toEqual([3]);
    await u.upload(t("quadro-ficheiro"), outro);
    await u.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect([...guardado().ocupados.keys()]).toEqual([9]));
    await u.click(t("quadro-desfazer"));
    expect([...guardado().ocupados.keys()]).toEqual([3]);
  });

  it("um ficheiro que não presta ou é grande demais não muda nada", async () => {
    await abrir(quadro([[3, "Ana"]]));
    for (const mau of ['{"a":1}', " ".repeat(1_000_001)]) {
      await u.upload(t("quadro-ficheiro"), ficheiroDe(mau));
      expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("não é de um quadro de números");
      await u.click(t("dialogo-ok"));
    }
    expect([...guardado().ocupados.keys()]).toEqual([3]);
  });

  it("um nome com HTML é só texto", async () => {
    await abrir();
    await u.upload(
      t("quadro-ficheiro"),
      ficheiroDe(paraTexto(quadro([[3, "<img src=x onerror=alert(1)>"]]))),
    );
    await waitFor(() => expect(numero(3)).toHaveAccessibleName("3, ocupado, <img src=x onerror=alert(1)>"));
    expect(t("quadro-grelha").querySelector("img")).toBeNull();
  });
});

describe("a imagem", () => {
  it("sai sem nomes; a escolha de os mostrar avisa e volta desligada", async () => {
    const pagina = await abrir(quadro([[3, "Ana"]]));
    await u.click(t("quadro-fazer-imagem"));
    await screen.findByTestId("quadro-imagens");
    expect(vi.mocked(fazerImagens).mock.lastCall?.[1]).toBe(false);
    await u.click(t("quadro-com-nomes"));
    expect(t("quadro-nomes-aviso")).toBeInTheDocument();
    expect(screen.queryByTestId("quadro-imagens")).toBeNull(); // a imagem de antes já não corresponde
    await u.click(t("quadro-fazer-imagem"));
    await screen.findByTestId("quadro-imagens");
    expect(vi.mocked(fazerImagens).mock.lastCall?.[1]).toBe(true);
    await u.click(numero(4));
    expect(screen.queryByTestId("quadro-imagens")).toBeNull();
    pagina.unmount();
    await abrir();
    expect(t("quadro-com-nomes")).not.toBeChecked();
  });

  it("partilha o ficheiro onde se pode; senão (ou se falhar) descarrega", async () => {
    await abrir();
    const clique = vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});
    await u.click(t("quadro-fazer-imagem"));
    await screen.findByTestId("quadro-imagens");
    expect(screen.queryByTestId("quadro-partilhar")).toBeNull();
    await u.click(t("quadro-descarregar"));
    expect(clique).toHaveBeenCalledTimes(1);

    const share = vi.fn().mockRejectedValueOnce(new DOMException("fechou", "AbortError"));
    Object.assign(navigator, { share, canShare: () => true });
    try {
      await u.click(numero(1));
      await u.click(t("quadro-fazer-imagem"));
      await u.click(await screen.findByTestId("quadro-partilhar"));
      expect(share.mock.lastCall?.[0].files[0].name).toBe("quadro-de-numeros.png");
      expect(clique).toHaveBeenCalledTimes(1); // fechar a janela de partilha não descarrega nada
      share.mockRejectedValueOnce(new DOMException("não", "NotAllowedError"));
      await u.click(t("quadro-partilhar"));
      await waitFor(() => expect(clique).toHaveBeenCalledTimes(2));
    } finally {
      Reflect.deleteProperty(navigator, "share");
      Reflect.deleteProperty(navigator, "canShare");
    }
  });
});

describe("passar ao sorteio", () => {
  const q = quadro(
    [
      [3, "Ana"],
      [7, ""],
      [41, "Rui"],
    ],
    { ate: 50 },
  );

  it("abre com os ocupados, a contagem e a impressão digital, por sortear; recarregar dá o mesmo", async () => {
    await abrir(q);
    await u.click(t("quadro-sortear"));
    const conferir = async () => {
      expect(await screen.findByTestId("sorteio-lista-prova")).toHaveTextContent("3");
      expect(t("sorteio-lista-prova")).toHaveTextContent(legivel(impressao([3, 7, 41])));
      expect([t("sorteio-de"), t("sorteio-ate")].map((c) => (c as HTMLInputElement).value)).toEqual([
        "1",
        "50",
      ]);
      expect(t("sorteio-usa-lista")).toBeChecked();
      expect(screen.queryByTestId("sorteio-resultado")).toBeNull();
      expect(screen.queryByTestId("sorteio-erro")).toBeNull();
    };
    await conferir();
    cleanup(); // recarregar: só fica o endereço
    render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
    await conferir();
    await u.clear(t("sorteio-n"));
    await u.type(t("sorteio-n"), "3");
    await u.type(t("sorteio-semente"), "abc");
    await u.click(t("sorteio-sortear"));
    const saidos = [...t("sorteio-resultado").querySelectorAll("li")].map((l) => Number(l.textContent));
    expect(saidos.sort((a, b) => a - b)).toEqual([3, 7, 41]);
  });

  it("uma ligação mexida não se usa, e sem ocupados não há ligação", async () => {
    const boa = ligacaoPorSortear(1, 50, [3, 7, 41]) as string;
    window.history.pushState({}, "", `/sorteio${boa.replace("ate=50", "ate=60")}`);
    const pagina = render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
    expect(await screen.findByTestId("sorteio-erro")).toBeInTheDocument();
    pagina.unmount();
    await abrir();
    expect(screen.queryByTestId("quadro-sortear")).toBeNull();
  });
});

describe("a privacidade", () => {
  it("nenhum nome sai do browser: nem em pedidos, nem no endereço, nem nas métricas, nem nos erros", async () => {
    const NOME = "Zulmira Xavante";
    const enviados: string[] = [];
    const beacon = vi.fn((url: string, corpo?: BodyInit) => {
      enviados.push(url, String(corpo));
      if (corpo instanceof Blob) void corpo.text().then((x) => enviados.push(x));
      return true;
    });
    Object.assign(navigator, { sendBeacon: beacon });
    const push = vi.spyOn(window.history, "pushState");
    const replace = vi.spyOn(window.history, "replaceState");
    try {
      await abrir();
      await u.type(t("quadro-titulo"), `Rifa ${NOME}`);
      await u.click(numero(3));
      await u.type(t("quadro-nome"), NOME);
      await u.type(t("quadro-procurar"), "zulmira");
      await u.clear(t("quadro-procurar"));
      await u.click(t("quadro-com-nomes"));
      await u.click(t("quadro-fazer-imagem"));
      await screen.findByTestId("quadro-imagens");
      await u.click(t("quadro-guardar"));
      await u.click(t("quadro-csv"));
      // um erro com o nome na mensagem: só vai a classe
      const erro = new TypeError(`falhou em ${NOME}`);
      avisarErro("erro", erro);
      await u.click(t("quadro-sortear"));
      await screen.findByTestId("sorteio-lista-prova");
      await u.type(t("sorteio-semente"), "abc");
      await u.click(t("sorteio-sortear"));
      await screen.findByTestId("sorteio-resultado");
      window.dispatchEvent(new Event("pagehide")); // as métricas de desempenho saem ao fechar
      await new Promise((r) => setTimeout(r, 50));
    } finally {
      Reflect.deleteProperty(navigator, "sendBeacon");
    }
    expect(localStorage.getItem(CHAVE_QUADRO)).toContain(NOME); // o teste escreveu-o mesmo
    const tudo = JSON.stringify([
      servidor.pedidos,
      enviados,
      push.mock.calls,
      replace.mock.calls,
      window.location.href,
      document.cookie,
      { ...sessionStorage },
    ]);
    expect(tudo).toContain("/api/erro-cliente");
    expect(decodeURIComponent(tudo.replaceAll("+", " ").replace(/%(?![0-9a-f]{2})/gi, "%25"))).not.toMatch(
      /zulmira|xavante/i,
    );
  });
});
