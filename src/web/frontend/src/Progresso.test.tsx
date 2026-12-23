import { act, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { Trabalho } from "./api";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

// A rede falha a meio de uma geração (issue #296): temporizadores simulados, para não esperar 15 s a sério.
let servidor: ServidorFalso;
let rede: "ok" | "cortada" | "pendurada";
let escondido = false;
const t = (id: string) => screen.getByTestId(id);
const ficheiro = (nome: string, tipo = "application/pdf") => new File(["%PDF-1.4 x"], nome, { type: tipo });
const progresso = () => servidor.chamadas("GET", /\/trabalho/).length;
const passar = (ms: number) => act(() => vi.advanceTimersByTimeAsync(ms));

const passo = (feitas: number, extra: Partial<Trabalho> = {}): Trabalho => ({
  estado: "a_gerar",
  texto: `${feitas} / 10 páginas`,
  cor: "suave",
  feitas,
  total: 10,
  registo: [],
  proximo: 0,
  erro: "",
  entrega: null,
  ...extra,
});
const PRONTO = passo(10, {
  estado: "ok",
  texto: "✔ 1 PDF gerado.",
  entrega: { tipo: "pdf", nome: "A.pdf", ficheiros: ["A.pdf"], total: 1, url: "/x" },
});

beforeEach(async () => {
  vi.useFakeTimers({ shouldAdvanceTime: true });
  localStorage.clear();
  window.history.pushState(null, "", "/criar");
  escondido = false;
  vi.spyOn(document, "hidden", "get").mockImplementation(() => escondido);
  servidor = new ServidorFalso();
  servidor.passos = [passo(2)];
  rede = "ok";
  vi.stubGlobal(
    "fetch",
    vi.fn((url: string, init?: RequestInit) => {
      if (rede === "ok" || !url.includes("/trabalho")) return servidor.manejar(url, init);
      servidor.pedidos.push({ metodo: "GET", url, lingua: "", corpo: null, nome: "" });
      return rede === "cortada" ? Promise.reject(new TypeError("Failed to fetch")) : new Promise(() => {});
    }),
  );
  const pessoa = userEvent.setup({ advanceTimers: vi.advanceTimersByTime });
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  await pessoa.upload(await screen.findByTestId("upload-template"), ficheiro("a.pdf"));
  await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
  await pessoa.upload(t("upload-algarismos"), ficheiro("d.png", "image/png"));
  await waitFor(() => expect(t("gerar")).toBeEnabled());
  await pessoa.type(t("nome"), "A"); // sem nome não se gera (#272)
  await pessoa.click(t("gerar"));
  await waitFor(() => expect(t("estado")).toHaveTextContent("2 / 10"));
});
afterEach(() => {
  vi.useRealTimers();
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

describe("a rede falha a meio de uma geração", () => {
  it.each(["cortada", "pendurada"] as const)(
    "rede %s: avisa ao fim de 10 s, espaça as tentativas e retoma sozinha",
    async (como) => {
      rede = como;
      const antes = progresso();
      await passar(5000);
      expect(screen.queryByTestId("estado-rede")).toBeNull(); // uma falha curta não se nota
      await passar(10_000);
      expect(t("estado-rede")).toHaveTextContent("Sem ligação ao servidor.");
      expect(t("estado")).toHaveTextContent("2 / 10"); // o que se sabia continua à vista
      expect(progresso() - antes).toBeLessThan(10); // 15 s a cada 0,5 s seriam 30
      await passar(60_000); // um minuto sem rede: continua a tentar
      rede = "ok";
      servidor.passos = [PRONTO];
      await passar(5000);
      expect(t("descarregar")).toBeInTheDocument();
      expect(screen.queryByTestId("estado-rede")).toBeNull();
      expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    },
  );

  it("tenta logo que a rede volta e que o separador reaparece", async () => {
    rede = "cortada";
    await passar(20_000);
    rede = "ok";
    servidor.passos = [passo(7)];
    window.dispatchEvent(new Event("online"));
    await passar(10);
    expect(t("estado")).toHaveTextContent("7 / 10");
    expect(screen.queryByTestId("estado-rede")).toBeNull();
    escondido = true;
    await passar(1000);
    const antes = progresso();
    await passar(10_000);
    expect(progresso() - antes).toBeLessThanOrEqual(3); // escondido: de 5 em 5 s
    servidor.passos = [PRONTO];
    escondido = false;
    document.dispatchEvent(new Event("visibilitychange"));
    await passar(10);
    expect(t("descarregar")).toBeInTheDocument();
    const fim = progresso();
    await passar(10_000);
    expect(progresso()).toBe(fim); // acabou: não pergunta mais
  });
});
