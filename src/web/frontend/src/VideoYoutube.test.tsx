import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it } from "vitest";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";
import { VideoYoutube } from "./VideoYoutube";

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
});

function mostrar(videoId: string, titulo = "Título de teste") {
  render(
    <ProvedorI18n>
      <VideoYoutube videoId={videoId} titulo={titulo} imagem="/blog/passos.webp" />
    </ProvedorI18n>,
  );
}

describe("VideoYoutube (B9): facade de clique-para-carregar, nunca um vídeo inventado", () => {
  it("sem videoId mostra uma ligação ao canal verdadeiro, nunca um embed", async () => {
    mostrar("");
    const ligacao = await screen.findByTestId("blog-video-canal");
    expect(ligacao).toHaveAttribute("href", "https://www.youtube.com/@RaffleTicketMaker");
    expect(ligacao).toHaveAttribute("target", "_blank");
    expect(ligacao).toHaveAttribute("rel", "noopener noreferrer");
    expect(screen.queryByTestId("blog-video-facade")).not.toBeInTheDocument();
    expect(screen.queryByTestId("blog-video-embutido")).not.toBeInTheDocument();
  });

  it("com videoId mostra a miniatura e só embute o youtube-nocookie.com depois do clique", async () => {
    mostrar("abc123");
    const facade = await screen.findByTestId("blog-video-facade");
    expect(facade).toHaveAccessibleName("Reproduzir vídeo: Título de teste");
    expect(screen.queryByTestId("blog-video-embutido")).not.toBeInTheDocument();
    expect(facade.style.backgroundImage).toContain("/blog/passos.webp"); // nada vai ao YouTube antes do clique
    await userEvent.click(facade);
    const embutido = await screen.findByTestId("blog-video-embutido");
    const iframe = embutido.querySelector("iframe") as HTMLIFrameElement;
    expect(iframe.src).toBe("https://www.youtube-nocookie.com/embed/abc123?autoplay=1");
    expect(screen.queryByTestId("blog-video-facade")).not.toBeInTheDocument();
  });
});
