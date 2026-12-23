// Corre o public/sw.js a sério (num contexto isolado) com uma cache e uma rede falsas.
import { readFileSync } from "node:fs";
import { join } from "node:path";
import vm from "node:vm";
import { describe, expect, it, vi } from "vitest";

const CODIGO = readFileSync(join(__dirname, "..", "public", "sw.js"), "utf8");
const ORIGEM = "https://rifas.exemplo.pt";

interface Evento {
  request: { method: string; url: string; mode?: string };
  respondWith?: (r: Promise<Response>) => void;
  waitUntil?: (p: Promise<unknown>) => void;
}

const HTML_DA_CASCA =
  '<script type="module" src="/assets/index-a1.js"></script><link rel="stylesheet" href="/assets/style-b2.css">';

/** `antigas`: as caches que já lá estavam e os caminhos que guardam. */
function carregar(versao = "1.0.0", nomesAntigos: string[] = [], antigas: Record<string, string[]> = {}) {
  const ouvintes: Record<string, (e: Evento) => void> = {};
  const guardados = new Map<string, Response>();
  const apagadas: string[] = [];
  const instalados: unknown[] = [];
  const chave = (k: string | { url: string }) => (typeof k === "string" ? new URL(k, ORIGEM).href : k.url);
  const caches = {
    open: async (nome: string) => ({
      keys: async () => (antigas[nome] ?? []).map((c) => ({ url: `${ORIGEM}${c}` })),
      addAll: async (lista: unknown[]) => void instalados.push(...lista),
      put: async (k: string | { url: string }, v: Response) => void guardados.set(chave(k), v),
    }),
    match: async (k: string | { url: string }) => guardados.get(chave(k))?.clone(),
    keys: async () => [`rifas-casca-${versao}`, ...nomesAntigos, ...Object.keys(antigas)],
    delete: async (n: string) => void apagadas.push(n),
  };
  const janelas: string[] = [];
  const rede = vi.fn(async (_p: unknown) => new Response("da rede"));
  const self = {
    location: { href: `${ORIGEM}/sw.js?v=${versao}`, origin: ORIGEM },
    addEventListener: (tipo: string, f: (e: Evento) => void) => {
      ouvintes[tipo] = f;
    },
    skipWaiting: () => undefined,
    clients: { claim: async () => undefined, matchAll: async () => janelas.map((url) => ({ url })) },
  };
  // no service worker um URL relativo resolve-se contra o do próprio sw.js; no Node tem de ser absoluto
  const PedidoNaOrigem = class extends Request {
    constructor(u: string, o?: RequestInit) {
      super(new URL(u, ORIGEM), o);
    }
  };
  vm.runInNewContext(CODIGO, { self, caches, fetch: rede, URL, Request: PedidoNaOrigem, Response, Promise });
  /** Pede `url`: devolve a resposta, ou null se o service worker não a intercetou (vai direita à rede). */
  async function pedir(url: string, extra: Partial<Evento["request"]> = {}): Promise<string | null> {
    let resposta: Promise<Response> | null = null;
    const ev: Evento = {
      request: { method: "GET", url: `${ORIGEM}${url}`, ...extra },
      respondWith: (r) => {
        resposta = r;
      },
    };
    ouvintes.fetch?.(ev);
    if (!resposta) return null;
    return (resposta as Promise<Response>).then(
      (r) => (r.type === "error" ? "ERRO" : r.text()), // Response.error() é o que o service worker devolve sem rede nem cache
      () => "ERRO",
    );
  }
  async function instalar(): Promise<void> {
    let espera: Promise<unknown> = Promise.resolve();
    ouvintes.install?.({
      request: { method: "GET", url: "" },
      waitUntil: (p) => {
        espera = p;
      },
    });
    await espera;
  }
  return { pedir, rede, guardados, apagadas, ouvintes, instalados, instalar, janelas };
}

describe("service worker", () => {
  it("nunca toca na API (exceto os textos), no /health, no painel, nas imagens e nos vídeos", async () => {
    const { pedir } = carregar();
    for (const u of [
      "/api/sessoes/x/trabalho",
      "/api/sessoes",
      "/health",
      "/admin",
      "/api/admin/dados",
      "/ajuda/1.png",
      "/videos/t.mp4",
      "/sw.js",
    ])
      expect(await pedir(u), u).toBeNull();
    expect(await pedir("/api/sessoes", { method: "POST" })).toBeNull();
    expect(await pedir("/x", { url: "https://outro.site/x" })).toBeNull(); // outra origem
  });

  it("páginas: rede primeiro; sem rede, a casca guardada da página inicial", async () => {
    const { pedir, rede } = carregar();
    expect(await pedir("/", { mode: "navigate" })).toBe("da rede"); // guarda a casca
    rede.mockRejectedValue(new Error("offline"));
    expect(await pedir("/", { mode: "navigate" })).toBe("da rede"); // veio da cache
    expect(await pedir("/tutorial", { mode: "navigate" })).toBe("da rede"); // outra página: a casca
  });

  it("sem rede e sem nada guardado dá erro (o browser mostra a sua página de erro)", async () => {
    const { pedir, rede } = carregar();
    rede.mockRejectedValue(new Error("offline"));
    expect(await pedir("/", { mode: "navigate" })).toBe("ERRO");
  });

  it("os textos da interface: rede primeiro, cache sem rede", async () => {
    const { pedir, rede } = carregar();
    expect(await pedir("/api/textos/pt")).toBe("da rede");
    rede.mockRejectedValue(new Error("offline"));
    expect(await pedir("/api/textos/pt")).toBe("da rede");
    expect(await pedir("/api/linguas")).toBe("ERRO"); // nunca visto: nada a devolver
  });

  it("os ficheiros com hash: cache primeiro (a rede só no 1.º pedido)", async () => {
    const { pedir, rede } = carregar();
    await pedir("/assets/index-ab12.js");
    await pedir("/assets/index-ab12.js");
    await pedir("/icone.svg");
    expect(rede).toHaveBeenCalledTimes(2); // o js (1x) e o ícone (1x)
  });

  /** Uma rede que responde como o servidor; `falha` diz que caminhos não chegam. */
  function servidor(falha: (caminho: string) => boolean = () => false) {
    return async (p: unknown) => {
      const caminho = new URL(typeof p === "string" ? p : (p as Request).url, ORIGEM).pathname;
      if (falha(caminho)) throw new Error("offline");
      if (caminho === "/") return new Response(HTML_DA_CASCA);
      if (caminho === "/casca.json") return new Response('["/assets/Gerador-c3.js"]');
      return new Response("da rede");
    };
  }
  const caminhos = (guardados: Map<string, Response>) =>
    [...guardados.keys()].map((u) => new URL(u).pathname);

  it("ao instalar, a casca de / pede-se sem cookies (o cookie da língua redirecionaria para outra página)", async () => {
    const { instalar, rede, guardados } = carregar();
    rede.mockImplementation(servidor());
    await instalar();
    const casca = rede.mock.calls[0]?.[0] as Request;
    expect(new URL(casca.url).pathname).toBe("/");
    expect(casca.credentials).toBe("omit");
    expect(caminhos(guardados)).toContain("/");
  });

  it("ao instalar guarda tudo o que é preciso para abrir sem rede: JS, CSS, textos em uso e o gerador (issue #333)", async () => {
    const { instalar, rede, guardados, instalados, janelas } = carregar("2.0.0", [], {
      "rifas-casca-1.0.0": ["/", "/api/textos/pt-br"],
    });
    rede.mockImplementation(servidor());
    janelas.push(`${ORIGEM}/en/criar`);
    await instalar();
    expect(instalados).toEqual(["/assets/index-a1.js", "/assets/style-b2.css", "/icone.svg"]);
    expect(caminhos(guardados).sort()).toEqual([
      "/",
      "/api/linguas",
      "/api/textos/en", // a da página aberta
      "/api/textos/pt",
      "/api/textos/pt-br", // a que a versão anterior já tinha
      "/assets/Gerador-c3.js",
    ]);
  });

  it("um texto ou o gerador que falhe não impede a instalação; a página inicial em falta impede", async () => {
    const a = carregar();
    a.rede.mockImplementation(servidor((c) => c.startsWith("/api/") || c === "/casca.json"));
    await a.instalar();
    expect(caminhos(a.guardados)).toEqual(["/"]);
    const b = carregar();
    b.rede.mockImplementation(servidor((c) => c === "/"));
    await expect(b.instalar()).rejects.toThrow();
    expect(b.guardados.size).toBe(0);
  });

  it("um redirecionamento de / (cookie da língua) nunca fica guardado como a casca", async () => {
    const { pedir, rede, guardados } = carregar();
    const redirecionada = new Response("página em inglês");
    Object.defineProperty(redirecionada, "redirected", { value: true });
    rede.mockResolvedValueOnce(redirecionada);
    expect(await pedir("/", { mode: "navigate" })).toBe("página em inglês");
    expect(guardados.size).toBe(0);
  });

  it("ao ativar apaga só as caches antigas da app", async () => {
    const { ouvintes, apagadas } = carregar("2.0.0", ["rifas-casca-1.0.0", "outra-app", "rifas-casca-0.9.0"]);
    let espera: Promise<unknown> = Promise.resolve();
    ouvintes.activate?.({
      request: { method: "GET", url: "" },
      waitUntil: (p) => {
        espera = p;
      },
    });
    await espera;
    expect(apagadas.sort()).toEqual(["rifas-casca-0.9.0", "rifas-casca-1.0.0"]);
  });
});
