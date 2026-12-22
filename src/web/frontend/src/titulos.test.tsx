import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

beforeEach(() => {
  localStorage.clear();
  document.title = "";
  window.history.pushState({}, "", "/criar"); // a ferramenta (desde o B5b; "/" passou a ser a landing)
  new ServidorFalso().instalar();
});
afterEach(() => vi.unstubAllGlobals());

function abrir() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

describe("título do separador", () => {
  it("acompanha a página (SEO e acessibilidade)", async () => {
    abrir();
    // "/criar" tem o título rico de SEO (o mesmo que o servidor já põe no HTML estático), não só o nome da app
    await waitFor(() =>
      expect(document.title).toBe("Gerador de Rifas: bilhetes numerados em PDF do seu Canva"),
    );
    await userEvent.click(await screen.findByTestId("nav-aprender"));
    await userEvent.click(screen.getByTestId("nav-tutorial"));
    await waitFor(() => expect(document.title).toMatch(/^Tutorial.* \| Gerador de Rifas$/));
    await userEvent.click(screen.getByTestId("nav-sobre"));
    await waitFor(() => expect(document.title).toMatch(/\| Gerador de Rifas$/));
    expect(document.title.startsWith("Tutorial")).toBe(false);
  });

  it("a página inicial («/», a landing) tem o seu próprio título, com o nome da app", async () => {
    window.history.pushState({}, "", "/");
    abrir();
    await waitFor(() =>
      expect(document.title).toBe("Bilhetes de rifa numerados, prontos a imprimir | Gerador de Rifas"),
    );
  });

  it("só há um h1 por página", async () => {
    abrir();
    await screen.findByRole("heading", { level: 1, name: "Gerador de Rifas" });
    expect(screen.getAllByRole("heading", { level: 1 })).toHaveLength(1);
    await userEvent.click(screen.getByTestId("nav-aprender"));
    await userEvent.click(screen.getByTestId("nav-tutorial"));
    await waitFor(() => expect(screen.getAllByRole("heading", { level: 1 })).toHaveLength(1));
    expect(screen.getByRole("heading", { level: 1 }).textContent).toMatch(/Tutorial/);
  });

  it("a página inicial («/») também só tem um h1 (o da landing, não o da marca no cabeçalho)", async () => {
    window.history.pushState({}, "", "/");
    abrir();
    await screen.findByTestId("landing");
    expect(screen.getAllByRole("heading", { level: 1 })).toHaveLength(1);
  });
});
