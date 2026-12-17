import { render, screen, within } from "@testing-library/react";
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

describe("as abas da secção «Ajuda»", () => {
  it.each(["/tutorial", "/video", "/perguntas-frequentes", "/como-fazer"])(
    "aparecem em %s, com a página atual marcada",
    async (caminho) => {
      abrir(caminho);
      const abas = await screen.findByTestId("ajuda-abas");
      expect(within(abas).getByTestId("ajuda-aba-tutorial")).toHaveAttribute("href", "/tutorial");
      expect(within(abas).getByTestId("ajuda-aba-video")).toHaveAttribute("href", "/video");
      expect(within(abas).getByTestId("ajuda-aba-perguntas-frequentes")).toHaveAttribute(
        "href",
        "/perguntas-frequentes",
      );
      expect(within(abas).getByTestId("ajuda-aba-como-fazer")).toHaveAttribute("href", "/como-fazer");
      const atual = within(abas).getByTestId(`ajuda-aba-${caminho.slice(1)}`);
      expect(atual).toHaveAttribute("aria-current", "page");
      for (const outra of within(abas).getAllByRole("link"))
        if (outra !== atual) expect(outra).not.toHaveAttribute("aria-current");
    },
  );
});
