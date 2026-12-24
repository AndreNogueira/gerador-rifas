import { render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
});
afterEach(() => vi.unstubAllGlobals());

function abrir(caminho: string) {
  window.history.pushState({}, "", caminho);
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

describe("modelos de rifa (#313)", () => {
  it("mostra os 25 desenhos, cada um a ligar ao gerador com ele", async () => {
    abrir("/modelos-de-rifa");
    const imagens = await screen.findAllByRole("img", { name: /^Modelo de rifa/ });
    expect(imagens).toHaveLength(25);
    expect(screen.getByRole("img", { name: /Natal/ }).closest("a")).toHaveAttribute(
      "href",
      "/criar?galeria=natal",
    );
  });

  it("`/criar?galeria=natal` abre a galeria com o Natal escolhido", async () => {
    HTMLElement.prototype.scrollIntoView = vi.fn(); // o jsdom não a tem
    abrir("/criar?galeria=natal");
    const galeria = await screen.findByTestId("galeria");
    await waitFor(() => expect(galeria).toHaveAttribute("open")); // abre-se num efeito, logo a seguir a aparecer
    expect(screen.getByTestId("galeria-desenho")).toHaveTextContent("Natal");
  });
});
