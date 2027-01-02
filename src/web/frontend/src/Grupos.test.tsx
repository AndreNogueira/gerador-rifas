import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { lerFragmentoDoAmigo } from "./grupos";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

const TURMA = ["Ana", "Bruno", "Carla", "Diogo", "Eva"];
const t = (id: string) => screen.getByTestId(id);
const ha = (id: string) => screen.queryByTestId(id);
const escrever = (id: string, value: string) => fireEvent.change(t(id), { target: { value } });
const carregar = async (id: string) => {
  await act(async () => {
    fireEvent.click(t(id));
  });
};

let pedidos: string[];
let copiadas: string[];
beforeEach(() => {
  localStorage.clear();
  sessionStorage.clear();
  new ServidorFalso().instalar();
  pedidos = [];
  copiadas = [];
  const original = globalThis.fetch;
  vi.stubGlobal("fetch", (u: RequestInfo | URL, o?: RequestInit) => {
    pedidos.push(`${String(u)} ${String(o?.body ?? "")}`);
    return original(u, o);
  });
  const writeText = vi.fn(async (texto: string) => {
    copiadas.push(texto);
  });
  vi.stubGlobal("navigator", Object.assign(Object.create(navigator), { clipboard: { writeText } }));
});
afterEach(() => {
  vi.unstubAllGlobals();
});

async function abrir(url: string, ate: string) {
  window.history.pushState({}, "", url);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  await screen.findByTestId(ate, {}, { timeout: 10_000 });
}
async function preencher(nomes = TURMA) {
  await abrir("/sorteio?grupos", "grupos-lista");
  escrever("grupos-lista", nomes.join("\n"));
}
const juntarRegra = async (a: string, b: string) => {
  escrever("regra-quem", a);
  escrever("regra-nao", b);
  await carregar("regra-juntar");
};
const equipasNoEcra = () =>
  Array.from(t("grupos-saida").children, (li) => Array.from(li.querySelectorAll("li"), (n) => n.textContent));

/** As ligações de todos, pela ordem da lista. */
async function ligacoes() {
  for (const b of screen.getAllByTestId("amigo-copiar")) {
    await act(async () => {
      fireEvent.click(b);
    });
    const ok = document.querySelector<HTMLButtonElement>("dialog button, [role=dialog] button");
    if (ok) fireEvent.click(ok);
  }
  return copiadas.map((l) => new URL(l));
}

describe("equipas, pares e amigo secreto (#519)", () => {
  it("escolhe-se na página do sorteio, e equipas e pares usam toda a gente", async () => {
    await abrir("/sorteio", "sorteio-de-grupos");
    await carregar("sorteio-de-grupos");
    escrever("grupos-lista", `${TURMA.join("\n")}\nana`);
    expect(t("grupos-repetidos").textContent).toContain("ana");
    await carregar("grupos-sortear");
    expect(equipasNoEcra().map((g) => g.length)).toEqual([3, 2]);
    expect(equipasNoEcra().flat().sort()).toEqual(TURMA);
    await carregar("grupos-pares");
    await carregar("grupos-sortear");
    expect(equipasNoEcra().map((g) => g.length)).toEqual([2, 3]);
    await carregar("grupos-copiar");
    expect(copiadas.at(-1)?.split("\n")).toHaveLength(2);
    await carregar("grupos-equipas");
    escrever("grupos-quantas", "9");
    await carregar("grupos-sortear");
    expect(t("grupos-erro").textContent).toContain("5");
  });

  it("regras impossíveis são explicadas, e nomes a menos também", async () => {
    await preencher(["Ana", "Bruno"]);
    await carregar("grupos-amigo");
    await carregar("grupos-sortear");
    expect(t("grupos-erro").textContent).toContain("3");
    escrever("grupos-lista", "Ana\nBruno\nCarla");
    await juntarRegra("Ana", "Bruno");
    await juntarRegra("Ana", "Carla");
    await carregar("grupos-sortear");
    expect(t("grupos-erro").textContent).toMatch(/Ana não pode oferecer a ninguém/);
    expect(ha("amigo-lista")).toBeNull();
  });

  it("quem organiza não vê os pares, cada ligação mostra o seu, e os nomes não vão ao servidor", async () => {
    await preencher();
    await carregar("grupos-amigo");
    await juntarRegra("Ana", "Bruno");
    await carregar("grupos-sortear");
    expect(screen.getAllByTestId("amigo-copiar")).toHaveLength(5);
    expect(ha("grupos-saida")).toBeNull();
    const urls = await ligacoes();
    const calhou = new Map(
      urls.map((u) => {
        const par = lerFragmentoDoAmigo(u.hash) as { quem: string; aQuem: string };
        return [par.quem, par.aQuem];
      }),
    );
    expect([...calhou.keys()]).toEqual(TURMA);
    expect([...calhou.values()].sort()).toEqual(TURMA);
    for (const [quem, a] of calhou) expect(a).not.toBe(quem);
    expect(calhou.get("Ana")).not.toBe("Bruno");
    expect(calhou.get("Bruno")).not.toBe("Ana");
    // o nome nunca vai no que o browser envia: nem no endereço antes do «#», nem em pedidos
    for (const u of urls) expect(u.pathname + u.search).toBe("/sorteio?amigo");
    expect(pedidos.filter((p) => TURMA.some((n) => p.includes(n)))).toEqual([]);
    expect(window.location.href).not.toContain("#");
    expect(JSON.stringify({ ...localStorage, ...sessionStorage })).not.toContain("Carla");

    // quem abre a sua ligação
    cleanup();
    pedidos = [];
    await abrir((urls[0] as URL).pathname + "?amigo" + (urls[0] as URL).hash, "amigo-para");
    expect(t("amigo-para").textContent).toContain("Ana");
    expect(t("amigo-resultado").textContent).toBe("");
    await carregar("amigo-ver");
    expect(t("amigo-resultado").textContent).toContain(calhou.get("Ana"));
    expect(pedidos.filter((p) => TURMA.some((n) => p.includes(n)))).toEqual([]);
    await carregar("amigo-organizar");
    expect(ha("grupos-lista")).not.toBeNull();
  });

  it("uma ligação cortada diz o que fazer e não mostra nada", async () => {
    await abrir("/sorteio?amigo#amigo=QW5hCkJydW5v.00000000", "amigo-estragada");
    expect(ha("amigo-ver")).toBeNull();
  });
});
