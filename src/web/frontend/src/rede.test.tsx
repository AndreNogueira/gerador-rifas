import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { api, ErroApi, ErroRede } from "./api";
import { ProvedorI18n } from "./i18n";
import { erroDeConteudo, textoDoErro } from "./rede";
import { ServidorFalso } from "./servidor-falso";

const t = (chave: string) => `<${chave}>`;
const FRASE = "Sem ligação ao servidor."; // `web_erro_rede` no servidor falso

beforeEach(() => {
  localStorage.clear();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
});
afterEach(() => vi.unstubAllGlobals());

describe("textoDoErro", () => {
  it("dá a mensagem do servidor ou, sem resposta dele, a frase da ligação", () => {
    expect(textoDoErro(new ErroApi(422, "Falta o título"), t)).toBe("Falta o título");
    expect(textoDoErro(new ErroRede(), t)).toBe("<web_erro_rede>");
    expect(textoDoErro(new TypeError("x"), t)).toBe("<web_erro_rede>");
  });

  it.each([
    ["um 502 sem JSON", new Response("<html>", { status: 502, statusText: "Bad Gateway" })],
    ["um 502 sem texto de estado (HTTP/2)", new Response("", { status: 502 })],
  ])("%s conta como falta de ligação, nunca «Bad Gateway» nem uma janela vazia", async (_, resposta) => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(resposta));
    const erro = await api.faq().catch((e: unknown) => e);
    expect(textoDoErro(erro, t)).toBe("<web_erro_rede>");
  });

  it("só um 4xx (menos o 429) é culpa do que se escreveu", () => {
    expect(erroDeConteudo(new ErroApi(422, "x"))).toBe(true);
    expect(erroDeConteudo(new ErroApi(429, "x"))).toBe(false);
    expect(erroDeConteudo(new ErroApi(503, "x"))).toBe(false);
    expect(erroDeConteudo(new ErroRede())).toBe(false);
  });

  it("nenhum ficheiro volta a mostrar String(erro) de um pedido à API", () => {
    const maus = readdirSync(__dirname)
      .filter((f) => /\.tsx?$/.test(f) && !f.includes(".test."))
      .filter((f) =>
        /instanceof ErroApi\s*\?\s*\w+\.message\s*:\s*String\(/.test(
          readFileSync(join(__dirname, f), "utf8"),
        ),
      );
    expect(maus).toEqual([]);
  });
});

describe("quando a rede volta", () => {
  function abrir(caminho: string, previa: string) {
    const servidor = new ServidorFalso();
    const estado = { cortado: true };
    const original = servidor.manejar;
    servidor.manejar = (entrada, init) =>
      estado.cortado && String(entrada).startsWith(previa)
        ? Promise.reject(new TypeError("Failed to fetch"))
        : original(entrada, init);
    servidor.instalar();
    window.history.pushState({}, "", caminho);
    render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
    return () => {
      estado.cortado = false;
      window.dispatchEvent(new Event("online"));
    };
  }

  it.each([
    ["/cartaz", "cartaz"],
    ["/cartela-de-rifa", "cartela"],
    ["/calendario-de-atividades", "calendario"],
  ])("%s: a descarga nunca se desativa e a pré-visualização volta sozinha", async (caminho, nome) => {
    const voltar = abrir(caminho, `/api/${nome}/previa.png`);
    expect(await screen.findByTestId(`${nome}-erro`)).toHaveTextContent(FRASE);
    expect(screen.getByTestId(`${nome}-pdf`)).toBeEnabled();
    voltar();
    expect(await screen.findByTestId(`${nome}-previa`)).toBeInTheDocument();
    expect(screen.queryByTestId(`${nome}-erro`)).toBeNull();
  });

  it("/precario: o catálogo pede-se outra vez", async () => {
    const voltar = abrir("/precario", "/api/precario/catalogo");
    await waitFor(() => expect(screen.getByRole("alert")).toHaveTextContent(FRASE));
    voltar();
    expect(await screen.findByTestId("precario-ocasiao")).toBeInTheDocument();
  });

  it("/perguntas-frequentes diz o que falhou em vez de «Error»", async () => {
    abrir("/perguntas-frequentes", "/api/faq");
    expect(await screen.findByRole("alert")).toHaveTextContent(FRASE);
  });
});
