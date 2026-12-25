import { readFileSync } from "node:fs";
import { join } from "node:path";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { ProvedorI18n, traduzir, useI18n } from "./i18n";
import { _cookieBruto, lerCookie } from "./preferencias";
import { ServidorFalso } from "./servidor-falso";

describe("traduzir", () => {
  const textos = { ola: "Olá {nome}, tem {n} novas", simples: "sem parâmetros" };

  it("troca os parâmetros", () => {
    expect(traduzir(textos, "ola", { nome: "Ana", n: 3 })).toBe("Olá Ana, tem 3 novas");
  });
  it("deixa o que não foi dado, como o str.format do motor", () => {
    expect(traduzir(textos, "ola", { nome: "Ana" })).toBe("Olá Ana, tem {n} novas");
  });
  it("sem parâmetros devolve o texto tal e qual", () => {
    expect(traduzir(textos, "ola")).toBe("Olá {nome}, tem {n} novas");
    expect(traduzir(textos, "simples")).toBe("sem parâmetros");
  });
  it("escolhe o singular ou o plural, como o motor (#337)", () => {
    const plural = { p: "{n} {n:página|páginas} de {papel}" };
    expect(traduzir(plural, "p", { n: 1, papel: "A4" })).toBe("1 página de A4");
    expect(traduzir(plural, "p", { n: 4, papel: "A4" })).toBe("4 páginas de A4");
    expect(traduzir(plural, "p", { n: "1", papel: "A4" })).toBe("1 página de A4"); // há números que já chegam escritos (#459)
  });
  it("chave desconhecida devolve a própria chave", () => {
    expect(traduzir(textos, "nao_existe")).toBe("nao_existe");
  });
});

function Amostra() {
  const { t, lingua, linguas, mudarLingua, falhasDaLingua } = useI18n();
  return (
    <>
      <h1>{t("app_nome")}</h1>
      <output data-testid="falhas">{falhasDaLingua}</output>
      <select value={lingua} onChange={(e) => mudarLingua(e.target.value)} aria-label="lingua">
        {linguas.map((l) => (
          <option key={l.codigo} value={l.codigo}>
            {l.nome}
          </option>
        ))}
      </select>
    </>
  );
}

describe("ProvedorI18n", () => {
  beforeEach(() => {
    localStorage.clear();
    new ServidorFalso().instalar();
  });
  afterEach(() => vi.unstubAllGlobals());

  it("sem prefixo no URL mostra sempre português e muda de língua ao escolher no seletor", async () => {
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    await userEvent.selectOptions(screen.getByLabelText("lingua"), "en");
    expect(await screen.findByRole("heading", { name: "Raffle Generator" })).toBeInTheDocument();
    expect(document.documentElement.lang).toBe("en");
    expect(lerCookie("rifas_lingua")).toBe("en"); // fica num cookie, para o servidor levar quem abrir `/` para `/en`
    await userEvent.selectOptions(screen.getByLabelText("lingua"), "pt");
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    expect(lerCookie("rifas_lingua")).toBeNull(); // o português é o de `/`: escolhê-lo apaga o cookie
  });

  it("sem prefixo no URL ignora a língua guardada: o português manda sempre (só o servidor redireciona `/`)", async () => {
    _cookieBruto("rifas_lingua=en; Path=/");
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    expect(window.location.pathname).toBe("/"); // nunca se reescreve para /en
  });

  it("sem prefixo no URL, uma língua por defeito do servidor diferente de português não muda nada (GEO/SEO)", async () => {
    const servidor = new ServidorFalso();
    servidor.porDefeito = "en";
    servidor.instalar();
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    expect(window.location.pathname).toBe("/"); // nunca se reescreve para /en
  });

  it("a língua do URL ganha à guardada, e mudar de língua põe o prefixo no URL (o português não leva)", async () => {
    _cookieBruto("rifas_lingua=ja; Path=/");
    window.history.replaceState(null, "", "/en/tutorial?p=2");
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Raffle Generator" })).toBeInTheDocument();
    expect(window.location.pathname + window.location.search).toBe("/en/tutorial?p=2"); // sem mexer no que já está certo
    await userEvent.selectOptions(screen.getByLabelText("lingua"), "pt");
    await waitFor(() => expect(window.location.pathname).toBe("/tutorial"));
    expect(window.location.search).toBe("?p=2");
    await userEvent.selectOptions(screen.getByLabelText("lingua"), "en");
    await waitFor(() => expect(window.location.pathname).toBe("/en/tutorial"));
  });

  it("a língua escolhida no seletor passa a estar no URL; o painel nunca leva prefixo", async () => {
    window.history.replaceState(null, "", "/sobre");
    const { unmount } = render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    await userEvent.selectOptions(screen.getByLabelText("lingua"), "en");
    await waitFor(() => expect(window.location.pathname).toBe("/en/sobre"));
    unmount();
    window.history.replaceState(null, "", "/en/admin"); // o painel nunca leva prefixo, mesmo escolhendo outra língua
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Raffle Generator" })).toBeInTheDocument();
    await waitFor(() => expect(window.location.pathname).toBe("/admin"));
  });

  it("pede /api/textos em paralelo com /api/linguas (não em série, para não perder tempo no LCP)", async () => {
    const servidor = new ServidorFalso();
    let resolverLinguas: () => void = () => {};
    const atrasoLinguas = new Promise<void>((r) => {
      resolverLinguas = r;
    });
    const original = servidor.manejar;
    servidor.manejar = async (entrada, init) => {
      const url = typeof entrada === "string" ? entrada : entrada.toString();
      if (url === "/api/linguas") await atrasoLinguas;
      return original(entrada, init);
    };
    servidor.instalar();
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    // o pedido dos textos já partiu, mesmo com /api/linguas ainda pendurado: se fosse em série, isto nunca
    // acontecia (o pedido dos textos só partia depois de /api/linguas responder). Mas a app só se mostra quando
    // as duas já tiverem respondido: o seletor de línguas nunca pode aparecer montado e vazio (zero <option>),
    // nem que seja por um instante — foi exatamente isso que um teste de contraste e2e apanhou em produção.
    await waitFor(() => expect(servidor.chamadas("GET", /\/api\/textos\//)).toHaveLength(1));
    expect(screen.queryByRole("heading", { name: "Gerador de Rifas" })).toBeNull();
    resolverLinguas();
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    expect(screen.getByLabelText("lingua").querySelectorAll("option").length).toBeGreaterThan(0);
  });

  it("mostra o erro se a API falhar", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(() =>
        Promise.resolve(new Response(JSON.stringify({ detail: "servidor em baixo" }), { status: 503 })),
      ),
    );
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("alert")).toHaveTextContent("servidor em baixo");
  });

  /** Um servidor em que os pedidos que `falha` escolher dão 502 sem JSON (como o de um proxy). */
  function comFalhas(falha: (url: string) => boolean): ServidorFalso {
    const servidor = new ServidorFalso();
    const original = servidor.manejar;
    servidor.manejar = (entrada, init) =>
      falha(String(entrada))
        ? Promise.resolve(new Response("<html>", { status: 502, statusText: "Bad Gateway" }))
        : original(entrada, init);
    return servidor.instalar();
  }

  it("mudar de língua com o servidor em baixo não desmonta nada nem guarda a língua (issue #297)", async () => {
    let embaixo = false;
    comFalhas((url) => embaixo && url.startsWith("/api/textos/"));
    render(
      <ProvedorI18n>
        <Amostra />
        <textarea aria-label="relato" />
      </ProvedorI18n>,
    );
    await userEvent.type(await screen.findByLabelText("relato"), "a meio de escrever");
    embaixo = true;
    await userEvent.selectOptions(screen.getByLabelText("lingua"), "en");
    await waitFor(() => expect(screen.getByTestId("falhas")).toHaveTextContent("1"));
    expect(screen.getByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    expect(screen.getByLabelText("relato")).toHaveValue("a meio de escrever");
    expect(screen.getByLabelText("lingua")).toHaveValue("pt");
    expect(lerCookie("rifas_lingua")).toBeNull();
    embaixo = false; // escolhê-la outra vez já funciona, e o texto continua lá
    await userEvent.selectOptions(screen.getByLabelText("lingua"), "en");
    expect(await screen.findByRole("heading", { name: "Raffle Generator" })).toBeInTheDocument();
    expect(screen.getByLabelText("relato")).toHaveValue("a meio de escrever");
    expect(lerCookie("rifas_lingua")).toBe("en");
  });

  it("a lista de línguas em falta não esconde o site: fica a língua atual e a lista chega quando a rede volta", async () => {
    let embaixo = true;
    comFalhas((url) => embaixo && url === "/api/linguas");
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    expect(screen.getByLabelText("lingua").querySelectorAll("option")).toHaveLength(1);
    embaixo = false;
    window.dispatchEvent(new Event("online"));
    await waitFor(() =>
      expect(screen.getByLabelText("lingua").querySelectorAll("option").length).toBeGreaterThan(1),
    );
  });

  it.each(["online", "botão"])("1.ª carga sem textos: diz o que falhou e recupera (%s)", async (via) => {
    let embaixo = true;
    comFalhas((url) => embaixo && url.startsWith("/api/textos/"));
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    const alerta = await screen.findByRole("alert");
    expect(alerta).toHaveTextContent("Não foi possível falar com o servidor");
    expect(alerta).not.toHaveTextContent("Bad Gateway");
    embaixo = false;
    if (via === "online") window.dispatchEvent(new Event("online"));
    else await userEvent.click(screen.getByRole("button", { name: /Tentar de novo/ }));
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
  });

  it("a app instalada abre em /criar na língua guardada; o mesmo endereço sem a marca continua português (issue #334)", async () => {
    const manifesto = JSON.parse(
      readFileSync(join(__dirname, "..", "public", "manifest.webmanifest"), "utf8"),
    ) as { id: string; start_url: string };
    expect(manifesto.id).toBe("/"); // o de sempre: uma instalação antiga é a mesma app, não outra
    expect(manifesto.start_url).toMatch(/^\/criar\?/);
    _cookieBruto("rifas_lingua=en; Path=/");
    window.history.replaceState(null, "", "/criar");
    const { unmount } = render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Gerador de Rifas" })).toBeInTheDocument();
    unmount();
    window.history.replaceState(null, "", manifesto.start_url);
    render(
      <ProvedorI18n>
        <Amostra />
      </ProvedorI18n>,
    );
    expect(await screen.findByRole("heading", { name: "Raffle Generator" })).toBeInTheDocument();
    expect(window.location.pathname).toBe("/en/criar");
  });
});
