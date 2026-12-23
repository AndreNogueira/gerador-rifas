import { render, screen, waitFor } from "@testing-library/react";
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

describe("perguntas frequentes", () => {
  it("mostra o título e cada pergunta num acordeão", async () => {
    abrir("/perguntas-frequentes");
    const faq = await screen.findByTestId("faq");
    expect(
      await screen.findByRole("heading", { level: 1, name: "Perguntas frequentes" }),
    ).toBeInTheDocument();
    const detalhes = faq.querySelectorAll("details");
    expect(detalhes.length).toBeGreaterThanOrEqual(2);
    expect(faq.querySelector("summary")?.textContent).toBe("É mesmo gratuito?");
    await waitFor(() => expect(document.title).toContain("Perguntas frequentes"));
    const fonte = faq.querySelector("details a"); // #306: a ligação oficial, noutro separador
    expect(fonte).toHaveAttribute("href", "https://exemplo.pt/diploma");
    expect(fonte).toHaveAttribute("rel", "noopener noreferrer");
  });
});

describe("ligação a uma pergunta (issue #305)", () => {
  it("«#numerar-canva» abre essa pergunta", async () => {
    abrir("/perguntas-frequentes#numerar-canva");
    const pergunta = await screen.findByText("Como numerar no Canva?");
    expect(pergunta.closest("details")).toHaveAttribute("open");
    expect(screen.getByText("É mesmo gratuito?").closest("details")).not.toHaveAttribute("open");
  });
});
