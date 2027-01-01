import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ROLETA_MS } from "./Roleta";
import { RODAR_MS } from "./SorteioPalco";
import { ServidorFalso } from "./servidor-falso";

// «lista simples» de nomesSorteio.casos.json: 8 nomes, 3 sorteados com «semente-um» → posições 5, 2, 6
const TURMA = ["Ana", "Bruno", "Carla", "Diogo", "Eva", "Filipe", "Gabriela", "Hugo"];
const SAEM = ["Eva", "Bruno", "Filipe"];
const t = (id: string) => screen.getByTestId(id);
const ha = (id: string) => screen.queryByTestId(id);
const passar = (ms: number) => act(() => vi.advanceTimersByTimeAsync(ms));
const carregar = async (id: string) => {
  fireEvent.click(t(id));
  await passar(0);
};
const escrever = (id: string, value: string) => fireEvent.change(t(id), { target: { value } });
const sorteados = () => Array.from(t("nomes-resultado").querySelectorAll("li")).map((l) => l.textContent);

let pedidos: string[];
beforeEach(() => {
  localStorage.clear();
  vi.useFakeTimers();
  new ServidorFalso().instalar();
  pedidos = [];
  const original = globalThis.fetch;
  vi.stubGlobal("fetch", (u: RequestInfo | URL, o?: RequestInit) => {
    pedidos.push(`${String(u)} ${String(o?.body ?? "")}`);
    return original(u, o);
  });
});
afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

async function abrir(url = "/sorteio?nomes") {
  window.history.pushState({}, "", url);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  for (let i = 0; i < 20 && !ha("nomes-lista") && !ha("sorteio-de"); i++) {
    await vi.dynamicImportSettled(); // a página é preguiçosa e o import demora em tempo a sério
    await passar(50);
  }
}
async function preencher(nomes = TURMA, n = "3") {
  await abrir();
  escrever("nomes-lista", nomes.join("\n"));
  escrever("nomes-n", n);
  escrever("nomes-codigo", "semente-um");
}
/** A ligação que «Copiar» põe na área de transferência. */
async function copiada() {
  const writeText = vi.fn(async (_: string) => {});
  vi.stubGlobal("navigator", Object.assign(Object.create(navigator), { clipboard: { writeText } }));
  await carregar("nomes-copiar");
  return new URL(writeText.mock.calls[0]?.[0] ?? "");
}
async function reabrir(u: URL) {
  cleanup();
  await abrir(u.pathname + u.search + u.hash);
}

describe("sortear nomes (#510)", () => {
  it("escolhe-se na página do sorteio, e mudar de sorteio limpa o endereço", async () => {
    await abrir("/sorteio?de=1&ate=100&n=3&s=semente-um");
    expect(t("sorteio-de-numeros")).toBeChecked();
    await carregar("sorteio-de-nomes");
    expect(ha("sorteio-de")).toBeNull();
    expect(window.location.search).toBe("");
    await carregar("sorteio-de-numeros");
    expect(ha("sorteio-resultado")).toBeNull();
  });

  it("a mesma lista e o mesmo código dão o mesmo resultado, e nada sai do browser", async () => {
    await preencher();
    pedidos = [];
    await carregar("nomes-sortear");
    expect(sorteados()).toEqual(SAEM);
    expect(t("nomes-posicoes")).toHaveTextContent("5, 2, 6");
    await carregar("nomes-sortear");
    expect(sorteados()).toEqual(SAEM);
    expect(pedidos).toEqual([]);
    const guardado = Object.values({ ...localStorage, ...sessionStorage }).join(" ");
    await carregar("partilhar-abrir-resultado");
    const partilha = t("partilhar-whatsapp").getAttribute("href");
    for (const nome of TURMA) {
      expect(window.location.href).not.toContain(nome);
      expect(guardado).not.toContain(nome);
      expect(partilha).not.toContain(nome);
    }
    expect(t("sorteio-feito-0")).toHaveTextContent("Posições sorteadas na lista: 5, 2, 6");
    expect(ha("sorteio-cartao")).toBeNull(); // faz-se no servidor
  });

  it("avisa dos repetidos, que entram uma vez ou, com a caixa marcada, todas", async () => {
    await preencher(["Ana", "Rui", "ana"], "1");
    expect(t("nomes-repetidos")).toHaveTextContent("Nomes repetidos (1): ana.");
    expect(t("nomes-prova")).toHaveTextContent("Nomes que entram no sorteio: 2");
    await carregar("nomes-todas-as-vezes");
    expect(t("nomes-prova")).toHaveTextContent("Nomes que entram no sorteio: 3");
    escrever("nomes-lista", "Ana\nRui");
    expect(ha("nomes-repetidos")).toBeNull();
  });

  it("sem os nomes, a ligação mostra as posições e pede a mesma lista", async () => {
    await preencher();
    await carregar("nomes-sortear");
    const u = await copiada();
    expect(u.href).toBe(window.location.href);
    expect(u.search).toBe("?nomes=8&n=3&s=semente-um");
    await reabrir(u);
    expect(t("nomes-pedida")).toHaveTextContent("8 nomes");
    expect(t("nomes-posicoes")).toHaveTextContent("5, 2, 6");
    expect(ha("nomes-resultado")).toBeNull();
    escrever("nomes-lista", [...TURMA].reverse().join("\n")); // a ordem conta
    expect(t("nomes-outra")).toBeVisible();
    escrever("nomes-lista", TURMA.join("\n"));
    await passar(0);
    expect(sorteados()).toEqual(SAEM);
    expect(ha("nomes-pedida")).toBeNull();
  });

  it("com repetidos a contar, colar a mesma lista chega", async () => {
    await preencher(["Ana", "Rui", "ana"], "2");
    await carregar("nomes-todas-as-vezes");
    await carregar("nomes-sortear");
    const antes = sorteados();
    await reabrir(await copiada());
    escrever("nomes-lista", "Ana\nRui\nana");
    await passar(0);
    expect(t("nomes-todas-as-vezes")).toBeChecked();
    expect(sorteados()).toEqual(antes);
  });

  it("os nomes só vão na ligação com a caixa marcada, ao lado do aviso, e desmarca-se a cada sorteio", async () => {
    await preencher();
    await carregar("nomes-sortear");
    expect(t("nomes-na-ligacao")).not.toBeChecked();
    expect(t("nomes-na-ligacao")).toHaveAccessibleDescription(/quem receber a ligação vê todos os nomes/);
    await carregar("nomes-na-ligacao");
    const u = await copiada();
    expect(u.search).toBe("?nomes=8&n=3&s=semente-um"); // o que chega ao servidor
    expect(window.location.hash).not.toBe(u.hash); // o endereço fica sem nomes
    await carregar("nomes-sortear");
    expect(t("nomes-na-ligacao")).not.toBeChecked();
    await reabrir(u);
    expect(t("nomes-lista")).toHaveValue(TURMA.join("\n"));
    expect(sorteados()).toEqual(SAEM);
    expect(ha("sorteio-feito-1")).toBeNull(); // aberto por uma ligação: não é um sorteio feito aqui
  });

  it("uma ligação cortada avisa e não mostra nada; uma lista grande não oferece os nomes", async () => {
    await abrir("/sorteio?nomes=8&n=3&s=semente-um");
    expect(t("sorteio-erro")).toHaveTextContent("incompleta");
    expect(ha("nomes-resultado")).toBeNull();
    cleanup();
    await preencher(Array.from({ length: 300 }, (_, i) => `Pessoa ${i}`));
    await carregar("nomes-sortear");
    expect(ha("nomes-na-ligacao")).toBeNull();
  });

  it("tirar quem já saiu deixa a lista pronta para o sorteio seguinte", async () => {
    await preencher();
    await carregar("nomes-sortear");
    await carregar("nomes-tirar");
    expect(t("nomes-lista")).toHaveValue("Ana\nCarla\nDiogo\nGabriela\nHugo");
    expect(t("nomes-lista")).toHaveFocus();
    expect(ha("nomes-resultado")).toBeNull();
    await carregar("nomes-sortear");
    expect(sorteados().some((n) => SAEM.includes(n ?? ""))).toBe(false);
  });

  it("dados que não servem dão um aviso", async () => {
    await preencher(TURMA, "9");
    await carregar("nomes-sortear");
    expect(t("sorteio-erro")).toHaveTextContent("sem passar do total de nomes");
    escrever("nomes-codigo", " ");
    await carregar("nomes-sortear");
    expect(t("sorteio-erro")).toHaveTextContent("código público");
  });
});

describe("a roleta e os nomes a passar (#510)", () => {
  /** O nome que fica debaixo do ponteiro, pelo ângulo em que a roleta para. */
  const noPonteiro = () => {
    const fatias = Array.from(t("roleta").querySelectorAll("text")).map((x) => x.textContent);
    const fim = Number.parseFloat(t("roleta").style.getPropertyValue("--fim"));
    return fatias[Math.floor((((-fim % 360) + 360) % 360) / (360 / fatias.length))];
  };

  it("a roleta para sempre no nome já calculado, sem quem saiu antes, e a página não o mostra antes", async () => {
    await preencher();
    expect(t("nomes-palco")).toHaveTextContent("Rodar a roleta");
    vi.spyOn(Math, "random").mockReturnValue(0.99); // o acaso do browser não conta
    await carregar("nomes-palco");
    for (const [i, nome] of SAEM.entries()) {
      expect(t("roleta")).toHaveAttribute("data-gira", "true");
      expect(ha("palco-vencedor")).toBeNull();
      expect(ha("nomes-resultado")).toBeNull();
      expect(noPonteiro()).toBe(nome);
      expect(t("roleta").querySelectorAll("text")).toHaveLength(8 - i);
      await passar(ROLETA_MS);
      expect(t("palco-vencedor")).toHaveTextContent(nome);
      expect(t("palco-anuncio")).toHaveTextContent(nome);
      await carregar("palco-avancar");
    }
    expect(Array.from(t("palco-todos").querySelectorAll("strong")).map((x) => x.textContent)).toEqual(SAEM);
    expect(ha("palco-voz")).toBeNull(); // há browsers que leem em voz alta na nuvem
    await carregar("palco-avancar");
    expect(sorteados()).toEqual(SAEM);
  });

  it("com uma lista longa os nomes passam e fica o calculado", async () => {
    const muitos = Array.from({ length: 100 }, (_, i) => `Pessoa ${i + 1}`);
    await preencher(muitos, "1");
    expect(t("nomes-palco")).toHaveTextContent("Mostrar em ecrã inteiro");
    await carregar("nomes-palco");
    expect(ha("roleta")).toBeNull();
    expect(muitos).toContain(t("palco-rodar").textContent);
    await passar(RODAR_MS);
    expect(t("palco-vencedor")).toHaveTextContent(/^Pessoa 29$/); // o 1.º de sortear(1, 100, 3, "semente-um")
  });

  it("com «reduzir movimento» a roleta aparece logo parada; e sortear todos deixa uma só fatia", async () => {
    vi.stubGlobal("matchMedia", (q: string) => ({
      matches: q === "(prefers-reduced-motion: reduce)",
      addEventListener() {},
      removeEventListener() {},
    }));
    await preencher(["Ana", "Rui"], "2");
    await carregar("nomes-palco");
    expect(t("roleta")).toHaveAttribute("data-gira", "false");
    await passar(100);
    expect(t("palco-vencedor")).toHaveTextContent(noPonteiro() ?? "?");
    await carregar("palco-avancar");
    expect(t("roleta").querySelectorAll("text")).toHaveLength(1);
    expect(t("palco-vencedor")).toHaveTextContent(noPonteiro() ?? "?");
  });
});
