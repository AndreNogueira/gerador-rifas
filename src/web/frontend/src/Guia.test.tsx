import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
});

function abrir(caminho: string) {
  window.history.pushState({}, "", caminho);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

describe("guias «como fazer»", () => {
  it("a página das escolas mostra título, 5 passos, 3 dicas e as ligações", async () => {
    abrir("/rifas-para-escolas");
    const guia = await screen.findByTestId("guia-escolas");
    expect(
      await within(guia).findByRole("heading", { level: 1, name: "Como fazer uma rifa para a escola" }),
    ).toBeInTheDocument();
    await within(guia).findByTestId("outros-guias"); // já chegou a lista dos outros guias: a contagem seguinte tem de a ignorar
    expect(guia.querySelectorAll("ol > li")).toHaveLength(5);
    // as dicas, sem a lista «Outros guias» (que aparece quando o servidor responde: contá-la fazia o teste depender de quem chegava primeiro)
    expect(guia.querySelectorAll("ul:not(.lista-guias) > li")).toHaveLength(3);
    expect(within(guia).getByTestId("guia-gerador")).toHaveAttribute("href", "/criar");
    expect(within(guia).getByTestId("guia-gerador")).toHaveTextContent("Criar as minhas rifas");
    // o título do separador põe-se num efeito, depois de desenhar o guia: esperar por ele em vez de o ler logo (era a causa de um teste instável)
    await waitFor(() => expect(document.title).toContain("Como fazer uma rifa para a escola"));
  });

  it("os guias por tema (não por público) têm o seu endereço e o mesmo desenho", async () => {
    abrir("/como-numerar-bilhetes-de-rifa");
    const guia = await screen.findByTestId("guia-numerar");
    expect(
      await within(guia).findByRole("heading", { level: 1, name: "Como numerar os bilhetes de uma rifa" }),
    ).toBeInTheDocument();
    expect(guia.querySelectorAll("ol > li")).toHaveLength(5);
  });

  it("os marcadores dos passos passam a ligações às ferramentas (issue #315)", async () => {
    abrir("/rifas-para-escolas");
    const guia = await screen.findByTestId("guia-escolas");
    await within(guia).findByRole("heading", { level: 1 });
    const passo = guia.querySelectorAll("ol.guia-passos > li")[4] as HTMLElement;
    expect(within(passo).getByRole("link", { name: "Sorteio" })).toHaveAttribute("href", "/sorteio");
    expect(passo).toHaveTextContent("Use a página «Sorteio».");
  });

  it("o guia «quantos» mostra a tabela de bilhetes por folha A4 (issue #308)", async () => {
    abrir("/quantos-bilhetes-de-rifa-fazer");
    const tabela = await screen.findByTestId("guia-tabela");
    expect(within(tabela).getAllByRole("columnheader")).toHaveLength(3);
    expect(within(tabela).getByRole("cell", { name: "189 × 54 (desenho da galeria)" })).toBeInTheDocument();
    expect(tabela).toHaveTextContent("500 bilhetes a 5 por folha são 100 folhas.");
  });

  it("o guia do preçário (por tema, não por público) também tem a sua página", async () => {
    abrir("/como-fazer-o-precario-de-uma-festa");
    expect(await screen.findByTestId("guia-precario")).toBeInTheDocument();
    expect(
      await screen.findByRole("heading", { level: 1, name: "Como fazer o preçário de uma festa" }),
    ).toBeInTheDocument();
  });

  it("a das associações é outra página, com o seu próprio guia", async () => {
    abrir("/rifas-para-associacoes");
    expect(await screen.findByTestId("guia-associacoes")).toBeInTheDocument();
    expect(
      await screen.findByRole("heading", { level: 1, name: "Como fazer uma rifa para a associação" }),
    ).toBeInTheDocument();
  });

  it("o guia do sorteio liga à sua própria ferramenta (/sorteio), não ao gerador", async () => {
    abrir("/sorteio-de-rifa-verificavel");
    const guia = await screen.findByTestId("guia-sorteio");
    expect(await within(guia).findByTestId("guia-ferramenta")).toHaveAttribute("href", "/sorteio");
    expect(within(guia).queryByTestId("guia-gerador")).not.toBeInTheDocument();
  });

  it("o guia do sorteio traz a folha do método para a câmara, e o exemplo repete-se em /sorteio (#310)", async () => {
    abrir("/sorteio-de-rifa-verificavel");
    const folha = within(await screen.findByTestId("guia-metodo"));
    expect(folha.getByRole("heading", { level: 2, name: "O que entregar à câmara" })).toBeInTheDocument();
    expect(folha.getAllByRole("listitem")).toHaveLength(4);
    await userEvent.click(folha.getByTestId("guia-metodo-exemplo"));
    const numeros = await screen.findByTestId("sorteio-resultado");
    expect(Array.from(numeros.querySelectorAll("li")).map((l) => l.textContent)).toEqual(["29", "38", "74"]);
  });

  it("os outros guias não têm a folha do método", async () => {
    abrir("/rifas-para-associacoes");
    await screen.findByRole("heading", { level: 1, name: "Como fazer uma rifa para a associação" });
    expect(screen.queryByTestId("guia-metodo")).toBeNull();
  });

  it("o guia do preçário liga à sua própria ferramenta (/precario), não ao gerador", async () => {
    abrir("/como-fazer-o-precario-de-uma-festa");
    const guia = await screen.findByTestId("guia-precario");
    expect(await within(guia).findByTestId("guia-ferramenta")).toHaveAttribute("href", "/precario");
    expect(within(guia).queryByTestId("guia-gerador")).not.toBeInTheDocument();
  });
});

describe("autoria, data e resumo dos guias (issue #319)", () => {
  it("mostra «Por …» e a data dos dados estruturados, e o resumo só no guia das escolas", async () => {
    const servidor = new ServidorFalso();
    servidor.responsavel = "Ana Silva";
    servidor.instalar();
    abrir("/rifas-para-escolas");
    const guia = await screen.findByTestId("guia-escolas");
    expect(await within(guia).findByTestId("guia-autor")).toHaveTextContent("Por Ana Silva");
    expect(within(guia).getByTestId("guia-data")).toHaveAttribute("datetime", "2026-11-27");
    expect(within(guia).getByTestId("guia-data")).toHaveTextContent(/Atualizado em 27 de novembro de 2026/);
    expect(within(guia).getByTestId("guia-resumo")).toHaveTextContent("Passo 1 · Passo 2");
  });

  it("sem responsável configurado não há autor, e os outros guias não têm resumo", async () => {
    abrir("/rifas-para-clubes");
    const guia = await screen.findByTestId("guia-clubes");
    expect(await within(guia).findByTestId("guia-data")).toBeInTheDocument();
    expect(within(guia).queryByTestId("guia-autor")).not.toBeInTheDocument();
    expect(within(guia).queryByTestId("guia-resumo")).not.toBeInTheDocument();
  });
});
