import { act, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { PASSO_MS, RODAR_MS, TROCA_MS } from "./SorteioPalco";
import { ServidorFalso } from "./servidor-falso";

// o sorteio de referência (tests/test_sorteio.py): «semente-um», 3 de 1 a 100 → 29, 38, 74
const t = (id: string) => screen.getByTestId(id);
const ha = (id: string) => screen.queryByTestId(id);
const passar = (ms: number) => act(() => vi.advanceTimersByTimeAsync(ms));
const carregar = async (id: string) => {
  fireEvent.click(t(id));
  await passar(0);
};

beforeEach(() => {
  localStorage.clear();
  vi.useFakeTimers();
  new ServidorFalso().instalar();
});
afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
  Reflect.deleteProperty(HTMLElement.prototype, "requestFullscreen");
  Reflect.deleteProperty(document, "fullscreenElement");
  Reflect.deleteProperty(document, "exitFullscreen");
});

async function abrir(url = "/sorteio") {
  window.history.pushState({}, "", url);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  for (let i = 0; i < 20 && !ha("sorteio-de"); i++) {
    await vi.dynamicImportSettled(); // a página é preguiçosa e o import demora em tempo a sério
    await passar(50);
  }
}

async function preencher(n = "3") {
  await abrir();
  fireEvent.change(t("sorteio-n"), { target: { value: n } });
  fireEvent.change(t("sorteio-semente"), { target: { value: "semente-um" } });
}

/** A contagem e os números a rodar, passo a passo (cada passo só se arma depois do anterior). */
async function ateRevelar() {
  for (let i = 0; i < 3; i++) await passar(PASSO_MS);
  await passar(RODAR_MS);
}

function menosMovimento() {
  vi.stubGlobal("matchMedia", (q: string) => ({
    matches: q === "(prefers-reduced-motion: reduce)",
    addEventListener() {},
    removeEventListener() {},
  }));
}

describe("sorteio em ecrã inteiro (#501)", () => {
  it("o botão só aparece com os dados preenchidos", async () => {
    await abrir();
    expect(ha("sorteio-palco")).toBeNull();
    fireEvent.change(t("sorteio-semente"), { target: { value: "s" } });
    expect(ha("sorteio-palco")).not.toBeNull();
  });

  it("com dados que não servem avisa como a página e não abre", async () => {
    await preencher("500");
    await carregar("sorteio-palco");
    expect(t("sorteio-erro")).toHaveTextContent("intervalo válido");
    expect(ha("palco")).toBeNull();
  });

  it("conta, roda números quaisquer do intervalo e fica no calculado; a página não o mostra antes", async () => {
    await preencher();
    await carregar("sorteio-palco");
    expect(ha("sorteio-resultado")).toBeNull();
    expect(ha("sorteio-copiar")).toBeNull();
    expect(t("palco-contagem")).toHaveTextContent("3");
    expect(t("palco-anuncio")).toBeEmptyDOMElement();
    await passar(PASSO_MS);
    expect(t("palco-contagem")).toHaveTextContent("2");
    await passar(PASSO_MS);
    await passar(PASSO_MS);
    const vistos = new Set<string>();
    for (let ms = 0; ms < RODAR_MS - TROCA_MS; ms += TROCA_MS) {
      const n = t("palco-rodar").textContent ?? "";
      expect(Number(n)).toBeGreaterThanOrEqual(1);
      expect(Number(n)).toBeLessThanOrEqual(100);
      expect(t("palco-rodar").closest("[aria-hidden='true']")).not.toBeNull();
      vistos.add(n);
      await passar(TROCA_MS);
    }
    expect(vistos.size).toBeGreaterThan(1);
    expect(TROCA_MS).toBeGreaterThan(1000 / 3); // nunca mais de 3 mudanças por segundo
    await passar(TROCA_MS);
    expect(t("palco-vencedor")).toHaveTextContent(/^29$/);
    expect(t("palco-anuncio")).toHaveTextContent("1.º prémio de 3: 29");
    expect(screen.getAllByText("1.º prémio de 3: 29")).toHaveLength(1);
    expect(ha("sorteio-resultado")).toBeNull();
  });

  it("um prémio de cada vez, saltando a animação; no fim a lista de todos, e a página passa a mostrar sem voltar a anunciar", async () => {
    await preencher();
    await carregar("sorteio-palco");
    const botao = t("palco-avancar");
    expect(botao).toHaveFocus();
    await carregar("palco-avancar"); // salta a contagem
    expect(t("palco-vencedor")).toHaveTextContent(/^29$/);
    expect(botao).toHaveTextContent("Próximo prémio");
    await carregar("palco-avancar");
    expect(t("palco-anuncio")).toBeEmptyDOMElement();
    expect(t("palco-contagem")).toHaveTextContent("3");
    await ateRevelar();
    expect(t("palco-vencedor")).toHaveTextContent(/^38$/);
    await carregar("palco-avancar");
    expect(ha("sorteio-resultado")).toBeNull(); // ainda falta o 3.º
    await carregar("palco-avancar");
    expect(t("palco-vencedor")).toHaveTextContent(/^74$/);
    const regiao = t("sorteio-anuncio"); // a página já o tem, por trás da janela, e calada
    expect(regiao).toHaveAttribute("aria-live", "off");
    expect(regiao).toHaveTextContent("74");
    await carregar("palco-avancar");
    expect(t("palco-todos").textContent).toBe("1.º prémio de 3292.º prémio de 3383.º prémio de 374");
    expect(t("palco-anuncio")).toBeEmptyDOMElement();
    expect(botao).toHaveTextContent("Fechar");
    expect(botao).toHaveFocus();
    await carregar("palco-avancar");
    expect(ha("palco")).toBeNull();
    expect(t("sorteio-palco")).toHaveFocus();
    expect(ha("sorteio-por-revelar")).toBeNull();
  });

  it("Esc a meio fecha, devolve o foco e a página continua sem o resultado até se pedir", async () => {
    await preencher();
    await carregar("sorteio-palco");
    fireEvent.keyDown(t("palco-avancar"), { key: "Escape" });
    await passar(0);
    expect(ha("palco")).toBeNull();
    expect(t("sorteio-palco")).toHaveFocus();
    expect(ha("sorteio-resultado")).toBeNull();
    expect(t("sorteio-por-revelar")).toBeInTheDocument();
    await carregar("sorteio-mostrar-aqui");
    expect(t("sorteio-resultado")).toHaveTextContent("293874");
  });

  it("mexer nos dados depois de fechar esquece o que estava por revelar", async () => {
    await preencher();
    await carregar("sorteio-palco");
    await carregar("palco-fechar");
    fireEvent.change(t("sorteio-n"), { target: { value: "1" } });
    expect(ha("sorteio-por-revelar")).toBeNull();
    await carregar("sorteio-sortear");
    expect(t("sorteio-anuncio")).not.toHaveAttribute("aria-live");
    expect(t("sorteio-resultado")).toHaveTextContent("29");
  });

  it("Enter avança mesmo com o foco fora dos botões, e uma tecla presa não passa prémios", async () => {
    await preencher();
    await carregar("sorteio-palco");
    fireEvent.keyDown(t("palco"), { key: "Enter" });
    expect(t("palco-vencedor")).toHaveTextContent(/^29$/);
    expect(fireEvent.keyDown(t("palco-avancar"), { key: "Enter", repeat: true })).toBe(false);
  });

  it("com «reduzir movimento» não há contagem nem números a rodar", async () => {
    menosMovimento();
    await preencher("2");
    await carregar("sorteio-palco");
    expect(ha("palco-contagem")).toBeNull();
    expect(t("palco-anuncio")).toBeEmptyDOMElement(); // a região já está na página antes de receber o número
    await passar(200);
    expect(t("palco-anuncio")).toHaveTextContent("1.º prémio de 2: 29");
    await carregar("palco-avancar");
    expect(ha("palco-contagem")).toBeNull();
    expect(ha("palco-rodar")).toBeNull();
    expect(t("palco-vencedor")).toHaveTextContent(/^38$/);
  });

  it("um só número, de uma ligação já feita: mostra o resultado que ela traz, com o título escrito", async () => {
    await abrir("/sorteio?de=1&ate=100&n=1&s=semente-um");
    await passar(0);
    const endereco = window.location.href;
    fireEvent.change(t("sorteio-palco-titulo"), { target: { value: "Rifa da Turma" } });
    await carregar("sorteio-palco");
    expect(t("palco-titulo")).toHaveTextContent("Rifa da Turma");
    expect(t("palco")).toHaveAccessibleName("Rifa da Turma");
    await carregar("palco-avancar");
    expect(t("palco-anuncio")).toHaveTextContent("Número vencedor: 29");
    expect(t("palco-avancar")).toHaveTextContent("Fechar");
    expect(window.location.href).toBe(endereco); // o título não vai na ligação
    expect(JSON.stringify([localStorage, sessionStorage, document.cookie])).not.toContain("Turma"); // nem se guarda
  });

  it("lê em voz alta o que está no ecrã", async () => {
    const speak = vi.fn();
    vi.stubGlobal("speechSynthesis", { speak, cancel: vi.fn() });
    vi.stubGlobal(
      "SpeechSynthesisUtterance",
      class {
        lang = "";
        constructor(public text: string) {}
      },
    );
    await preencher();
    await carregar("sorteio-palco");
    expect(ha("palco-voz")).toBeNull(); // nada para ler antes de aparecer
    await carregar("palco-avancar");
    await carregar("palco-voz");
    expect(speak.mock.calls[0]?.[0].text).toBe("1.º prémio de 3: 29");
  });

  it("usa o ecrã inteiro do browser quando há, e sair dele fecha tudo", async () => {
    let cheio: Element | null = null;
    const sair = vi.fn(async () => {
      cheio = null;
      document.dispatchEvent(new Event("fullscreenchange"));
    });
    const pedir = vi.fn(async function (this: Element) {
      cheio = this;
      document.dispatchEvent(new Event("fullscreenchange"));
    });
    Object.defineProperty(HTMLElement.prototype, "requestFullscreen", { configurable: true, value: pedir });
    Object.defineProperty(document, "fullscreenElement", { configurable: true, get: () => cheio });
    Object.defineProperty(document, "exitFullscreen", { configurable: true, value: sair });
    await preencher();
    await carregar("sorteio-palco");
    expect(cheio).not.toBeNull();
    await act(() => sair()); // o Esc do browser
    expect(ha("palco")).toBeNull();
    await carregar("sorteio-palco");
    await carregar("palco-fechar");
    expect(sair).toHaveBeenCalledTimes(2);
    expect(cheio).toBeNull();
  });

  it("recusado o ecrã inteiro, fica a ocupar a janela", async () => {
    Object.defineProperty(HTMLElement.prototype, "requestFullscreen", {
      configurable: true,
      value: () => Promise.reject(new TypeError("recusado")),
    });
    await preencher();
    await carregar("sorteio-palco");
    expect(t("palco")).toHaveAttribute("open");
  });
});
