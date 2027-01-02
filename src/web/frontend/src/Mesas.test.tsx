import { act, fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { CHAVE_MESAS, deTexto, juntar, type Mapa, NOVO, paraTexto } from "./mesas";
import { ServidorFalso } from "./servidor-falso";

const NOME = "Zulmira Xavante";
const t = (id: string) => screen.getByTestId(id);
const guardado = () => deTexto(localStorage.getItem(CHAVE_MESAS) as string);
const mesaDe = (nome: string) => screen.getByRole("combobox", { name: `Mesa de ${nome}` });
const zona = (n: number) => within(t(`mesas-zona-${n}`));
const mapa = (nomes: string[], mais: Partial<Mapa> = {}): Mapa => juntar({ ...NOVO, ...mais }, nomes).mapa;

let servidor: ServidorFalso;
let u: ReturnType<typeof userEvent.setup>;

beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  window.scrollTo = vi.fn() as typeof window.scrollTo;
  window.print = vi.fn();
  u = userEvent.setup();
});
afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});

async function abrir(m?: Mapa) {
  if (m) localStorage.setItem(CHAVE_MESAS, paraTexto(m));
  window.history.pushState({}, "", "/mapa-de-mesas");
  const pagina = render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  await screen.findByRole("heading", { name: "Mapa de mesas para o jantar" });
  return pagina;
}

describe("mapa de mesas (#518)", () => {
  it("cola a lista, senta, avisa dos lugares que faltam e tudo fica neste browser", async () => {
    const pagina = await abrir();
    await u.type(t("mesas-nomes"), `Ana\nRui\n${NOME}`);
    await u.click(t("mesas-juntar"));
    expect(t("mesas-nomes")).toHaveValue("");
    expect(t("mesas-resumo")).toHaveTextContent("Pessoas: 3. Lugares: 40. Sem mesa: 3.");
    for (const [campo, valor] of [
      ["mesas-quantas", "1"],
      ["mesas-lugares", "2"],
    ] as const) {
      await u.clear(t(campo));
      await u.type(t(campo), valor);
    }
    expect(t("mesas-faltam")).toHaveTextContent("Faltam lugares: 1.");
    await u.click(t("mesas-sentar"));
    expect(zona(1).getByText("2/2")).toBeInTheDocument();
    expect(zona(0).getByText(NOME)).toBeInTheDocument();
    expect(t("mesas-anuncio")).toHaveTextContent("Sem mesa: 1.");
    pagina.unmount();
    await abrir();
    expect(zona(0).getByText(NOME)).toBeInTheDocument();
    expect(guardado().pessoas).toHaveLength(3);
  });

  it("só com o teclado: muda de mesa na lista, o foco segue a pessoa e a mesa a mais avisa", async () => {
    await abrir(mapa(["Ana", "Rui"], { mesas: 2, lugares: 1 }));
    mesaDe("Ana").focus();
    await u.selectOptions(mesaDe("Ana"), "1");
    expect(mesaDe("Ana")).toHaveFocus();
    expect(mesaDe("Ana")).toHaveValue("1");
    expect(t("mesas-anuncio")).toHaveTextContent("Ana: Mesa 1.");
    await u.selectOptions(mesaDe("Rui"), "1");
    expect(t("mesas-zona-1")).toHaveTextContent("Mesa 1 com pessoas a mais: 1.");
    expect(t("mesas-anuncio")).toHaveTextContent("Rui: Mesa 1. Mesa 1 com pessoas a mais: 1.");
    await u.click(t("mesas-desfazer"));
    expect(mesaDe("Rui")).toHaveValue("0");
  });

  it("arrastar um nome para outra mesa muda-o; o arrasto leva o número da pessoa, não o nome", async () => {
    await abrir(mapa([NOME]));
    const dados = new Map<string, string>();
    const dataTransfer = {
      setData: (k: string, v: string) => dados.set(k, v),
      getData: (k: string) => dados.get(k) ?? "",
      get types() {
        return [...dados.keys()];
      },
    };
    fireEvent.dragStart(zona(0).getByText(NOME), { dataTransfer });
    expect([...dados.values()]).toEqual(["1"]);
    fireEvent.dragOver(t("mesas-zona-3"), { dataTransfer });
    fireEvent.drop(t("mesas-zona-3"), { dataTransfer });
    expect(guardado().pessoas[0]?.mesa).toBe(3);
  });

  it("tirar uma pessoa passa o foco à seguinte, e «Apagar tudo» não deixa nada guardado", async () => {
    await abrir(mapa(["Ana", "Rui"]));
    await u.click(screen.getByRole("button", { name: "Tirar Ana da lista" }));
    expect(mesaDe("Rui")).toHaveFocus();
    await u.click(t("mesas-apagar"));
    await u.click(t("dialogo-ok"));
    expect(localStorage.getItem(CHAVE_MESAS)).toBeNull();
    expect(screen.queryByRole("combobox", { name: "Mesa de Rui" })).not.toBeInTheDocument();
  });

  it("o papel leva o mapa e a lista alfabética, e o botão manda imprimir", async () => {
    await abrir({ ...mapa(["Rui", "Ana"]), titulo: "Jantar" });
    await u.selectOptions(mesaDe("Rui"), "2");
    const folha = t("mesas-impressao");
    expect(folha.querySelector("h1")).toHaveTextContent("Jantar");
    expect([...folha.querySelectorAll(".lista li")].map((l) => l.textContent)).toEqual([
      "Ana Sem mesa",
      "Rui Mesa 2",
    ]);
    await u.click(t("mesas-imprimir"));
    expect(window.print).toHaveBeenCalled();
  });

  it("o que outro separador gravar entra aqui, e o estragado não se escreve por cima", async () => {
    await abrir(mapa(["Ana"]));
    localStorage.setItem(CHAVE_MESAS, paraTexto(mapa(["Rui"])));
    act(() => {
      window.dispatchEvent(new StorageEvent("storage", { key: CHAVE_MESAS }));
    });
    expect(mesaDe("Rui")).toBeInTheDocument();
    localStorage.setItem(CHAVE_MESAS, "lixo");
    act(() => {
      window.dispatchEvent(new StorageEvent("storage", { key: CHAVE_MESAS }));
    });
    expect(t("mesas-ilegivel")).toBeInTheDocument();
    expect(localStorage.getItem(CHAVE_MESAS)).toBe("lixo");
  });

  it("nenhum nome vai ao servidor nem para um cookie", async () => {
    await abrir();
    await u.type(t("mesas-titulo"), `Jantar ${NOME}`);
    await u.type(t("mesas-nomes"), NOME);
    await u.click(t("mesas-juntar"));
    await u.click(t("mesas-sentar"));
    await u.click(t("mesas-imprimir"));
    const enviado = JSON.stringify(
      vi.mocked(fetch).mock.calls.map(([url, o]) => [String(url), String(o?.body ?? "")]),
    );
    expect(enviado).toContain("/api/textos/pt");
    expect(`${enviado}${window.location.href}${document.cookie}`).not.toMatch(/zulmira|xavante/i);
  });
});
