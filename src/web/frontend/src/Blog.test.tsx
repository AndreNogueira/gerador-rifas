import { render, screen, waitFor, within } from "@testing-library/react";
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

describe("blog (B9, #198)", () => {
  it("o índice mostra o título e liga a cada artigo", async () => {
    abrir("/blog");
    const indice = await screen.findByTestId("indice-blog");
    expect(within(indice).getByRole("heading", { level: 1, name: "Blog" })).toBeInTheDocument();
    const ligacao = await within(indice).findByTestId("blog-indice-passos");
    expect(ligacao).toHaveAttribute("href", "/como-usar-o-gerador-de-rifas");
    await waitFor(() => expect(document.title).toContain("Blog"));
  });

  it("o artigo mostra as secções com ligações, o vídeo por carregar e os guias relacionados", async () => {
    abrir("/como-usar-o-gerador-de-rifas");
    const artigo = await screen.findByTestId("blog-passos");
    expect(
      await within(artigo).findByRole("heading", { level: 2, name: "Antes de começar" }),
    ).toBeInTheDocument();
    expect(within(artigo).getByRole("link", { name: "página do sorteio" })).toHaveAttribute(
      "href",
      "/sorteio",
    );
    expect(artigo.textContent).not.toContain("{");
    expect(within(artigo).getByText("Licença confirmada.")).toBeInTheDocument();
    expect(within(artigo).getByTestId("blog-video-facade")).toBeInTheDocument();
    expect(artigo.querySelector("iframe")).toBeNull();
    expect(within(artigo).getByRole("link", { name: "Como fazer uma rifa para a escola" })).toHaveAttribute(
      "href",
      "/rifas-para-escolas",
    );
    expect(within(artigo).getByTestId("blog-indice")).toHaveAttribute("href", "/blog");
  });
});
