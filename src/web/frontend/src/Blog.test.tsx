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

describe("blog (B9: só a infraestrutura, com o artigo de exemplo «em-breve»)", () => {
  it("o índice mostra o título e liga ao artigo de exemplo", async () => {
    abrir("/blog");
    const indice = await screen.findByTestId("indice-blog");
    expect(within(indice).getByRole("heading", { level: 1, name: "Blog" })).toBeInTheDocument();
    const ligacao = await within(indice).findByTestId("blog-indice-em-breve");
    expect(ligacao).toHaveAttribute("href", "/blog-em-breve");
    await waitFor(() => expect(document.title).toContain("Blog"));
  });

  it("o artigo mostra o título, o resumo e, sem video_id, a ligação ao canal verdadeiro (nunca um vídeo inventado)", async () => {
    abrir("/blog-em-breve");
    const artigo = await screen.findByTestId("blog-em-breve");
    expect(
      await within(artigo).findByRole("heading", { level: 1, name: "O blog está a chegar" }),
    ).toBeInTheDocument();
    expect(within(artigo).getByText(/vêm a seguir/)).toBeInTheDocument();
    const canal = within(artigo).getByTestId("blog-video-canal");
    expect(canal).toHaveAttribute("href", "https://www.youtube.com/@RaffleTicketMaker");
    expect(within(artigo).queryByTestId("blog-video-facade")).not.toBeInTheDocument();
    expect(within(artigo).getByTestId("blog-indice")).toHaveAttribute("href", "/blog");
    await waitFor(() => expect(document.title).toContain("O blog está a chegar"));
  });
});
