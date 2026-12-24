import { cleanup, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { ProvedorDialogos } from "./dialogos";
import { ProvedorI18n } from "./i18n";
import { enderecoParaPartilhar, ligacoesDePartilha, Partilhar, paginaParaPartilhar } from "./Partilhar";
import { ServidorFalso } from "./servidor-falso";

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
  window.history.pushState({}, "", "/");
});

async function abrir(variante: "topo" | "cartao" = "topo") {
  render(
    <ProvedorI18n>
      <ProvedorDialogos>
        <Partilhar variante={variante} />
      </ProvedorDialogos>
    </ProvedorI18n>,
  );
  await screen.findByText("Partilhar"); // os textos chegam do servidor
}

describe("endereços e ligações de partilha", () => {
  it("o endereço leva a língua do URL; o português fica em /", () => {
    expect(enderecoParaPartilhar("https://rifas.pt", "pt")).toBe("https://rifas.pt/?utm_source=partilha");
    expect(enderecoParaPartilhar("https://rifas.pt", null)).toBe("https://rifas.pt/?utm_source=partilha");
    expect(enderecoParaPartilhar("https://rifas.pt", "en")).toBe("https://rifas.pt/en?utm_source=partilha");
    expect(enderecoParaPartilhar("https://rifas.pt", "ja")).toBe("https://rifas.pt/ja?utm_source=partilha");
  });

  it("partilha a página atual se for pública, sem parâmetros; no gerador e nas páginas sem índice, a inicial (#352)", () => {
    expect(paginaParaPartilhar("/rifas-para-escolas")).toBe("/rifas-para-escolas");
    expect(paginaParaPartilhar("/calculadora-de-rifa?x=1#y")).toBe("/calculadora-de-rifa");
    expect(paginaParaPartilhar("/sorteio?de=1&ate=500&s=segredo")).toBe("/sorteio");
    for (const fora of [
      "/criar?nome=x",
      "/comentarios",
      "/opiniao",
      "/reportar-problema",
      "/blog",
      "/admin",
      "/nada",
    ])
      expect(paginaParaPartilhar(fora)).toBe("/");
    expect(enderecoParaPartilhar("https://rifas.pt", "en", "/rifas-para-escolas?a=b")).toBe(
      "https://rifas.pt/en/rifas-para-escolas",
    );
  });

  it("as ligações são simples (https ou mailto), levam o texto e o endereço bem codificados e nenhum rastreio", () => {
    const l = ligacoesDePartilha("https://rifas.pt/en", "Rifas & mais: grátis", "Gerador de Rifas");
    expect(l.map((x) => x.id)).toEqual(["whatsapp", "telegram", "facebook", "email"]);
    expect(l[0]?.href).toBe(
      `https://wa.me/?text=${encodeURIComponent("Rifas & mais: grátis https://rifas.pt/en")}`,
    );
    expect(l[2]?.href).toBe(
      `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent("https://rifas.pt/en")}`,
    );
    expect(l[3]?.href.startsWith("mailto:?subject=Gerador%20de%20Rifas&body=")).toBe(true);
    for (const x of l) expect(x.href).not.toMatch(/utm_|fbclid|track|pixel/i);
  });
});

describe("o botão Partilhar", () => {
  afterEach(() => {
    vi.unstubAllGlobals();
    Object.defineProperty(navigator, "share", { value: undefined, configurable: true });
  });

  it("começa fechado e abre a lista com WhatsApp, Telegram, Facebook, e-mail e copiar", async () => {
    await abrir();
    expect(screen.queryByRole("list", { name: "Partilhar" })).not.toBeInTheDocument();
    const botao = screen.getByTestId("partilhar-abrir-topo");
    expect(botao).toHaveAttribute("aria-expanded", "false");
    await userEvent.click(botao);
    expect(botao).toHaveAttribute("aria-expanded", "true");
    const lista = screen.getByRole("list", { name: "Partilhar" });
    for (const id of ["whatsapp", "telegram", "facebook", "email"])
      expect(within(lista).getByTestId(`partilhar-${id}`)).toBeInTheDocument();
    const wa = within(lista).getByTestId("partilhar-whatsapp");
    expect(wa).toHaveAttribute("target", "_blank");
    expect(wa).toHaveAttribute("rel", "noopener noreferrer");
    expect(wa.getAttribute("href")).toContain(
      encodeURIComponent(`${window.location.origin}/?utm_source=partilha`),
    );
    expect(within(lista).queryByTestId("partilhar-nativa")).not.toBeInTheDocument();
  });

  it("copiar põe o endereço na área de transferência e avisa", async () => {
    const escrever = vi.fn().mockResolvedValue(undefined);
    Object.defineProperty(navigator, "clipboard", { value: { writeText: escrever }, configurable: true });
    await abrir();
    await userEvent.click(screen.getByTestId("partilhar-abrir-topo"));
    await userEvent.click(screen.getByTestId("partilhar-copiar"));
    expect(escrever).toHaveBeenCalledWith(`${window.location.origin}/?utm_source=partilha`);
    expect(await screen.findByText("Ligação copiada.")).toBeInTheDocument();
  });

  it("com a partilha nativa do browser, oferece-a primeiro e usa-a", async () => {
    const partilhar = vi.fn().mockResolvedValue(undefined);
    Object.defineProperty(navigator, "share", { value: partilhar, configurable: true });
    await abrir();
    await userEvent.click(screen.getByTestId("partilhar-abrir-topo"));
    await userEvent.click(screen.getByTestId("partilhar-nativa"));
    expect(partilhar).toHaveBeenCalledWith(
      expect.objectContaining({ url: `${window.location.origin}/?utm_source=partilha` }),
    );
  });

  it("num guia partilha o guia, com o título da página; o cartão dos ficheiros continua a dar a inicial (#352)", async () => {
    window.history.pushState({}, "", "/rifas-para-escolas?origem=x");
    document.title = "Rifas para escolas | Gerador de Rifas";
    await abrir();
    await userEvent.click(screen.getByTestId("partilhar-abrir-topo"));
    expect(screen.getByTestId("partilhar-whatsapp").getAttribute("href")).toBe(
      `https://wa.me/?text=${encodeURIComponent(`${document.title} ${window.location.origin}/rifas-para-escolas`)}`,
    );
    cleanup();
    await abrir("cartao");
    await userEvent.click(screen.getByTestId("partilhar-abrir-cartao"));
    expect(screen.getByTestId("partilhar-whatsapp").getAttribute("href")).toMatch(
      new RegExp(`${encodeURIComponent(`${window.location.origin}/?utm_source=partilha`)}$`),
    );
  });

  it("o resultado do sorteio partilha-se tal como está, sem etiqueta (#353)", async () => {
    const url = `${window.location.origin}/sorteio?de=1&ate=10&s=abc`;
    render(
      <ProvedorI18n>
        <ProvedorDialogos>
          <Partilhar
            variante="resultado"
            conteudo={{ rotulo: "Partilhar o resultado", assunto: "Sorteio", texto: "Saiu o 7", url }}
          />
        </ProvedorDialogos>
      </ProvedorI18n>,
    );
    await userEvent.click(await screen.findByTestId("partilhar-abrir-resultado"));
    const href = screen.getByTestId("partilhar-whatsapp").getAttribute("href") ?? "";
    expect(href).toBe(`https://wa.me/?text=${encodeURIComponent(`Saiu o 7 ${url}`)}`);
    expect(href).not.toContain("utm_source");
  });

  it("no cartão dos ficheiros convida a partilhar", async () => {
    await abrir("cartao");
    expect(screen.getByText("Gostou? Partilhe com quem também faz rifas.")).toBeInTheDocument();
  });
});
