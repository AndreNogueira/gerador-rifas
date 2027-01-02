import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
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

describe("as ferramentas ligam ao gerador (#281)", () => {
  it("a calculadora leva a quantidade escrita para `/criar`", async () => {
    abrir("/calculadora-de-rifa");
    const campo = await screen.findByTestId("calc-n-bilhetes");
    expect(screen.queryByTestId("calc-criar")).toBeNull();
    await userEvent.type(campo, "500");
    expect(screen.getByTestId("calc-criar")).toHaveAttribute("href", "/criar?de=1&ate=500");
    expect(screen.getByTestId("calc-criar")).toHaveTextContent("Criar 500 bilhetes numerados");
  });

  it.each(["/precario", "/calendario-de-atividades", "/cartaz"])(
    "%s tem uma ligação para quem também tem rifa",
    async (caminho) => {
      abrir(caminho);
      const ligacao = await screen.findByRole("link", { name: /também tem rifa/ });
      expect(ligacao).toHaveAttribute("href", "/criar");
    },
  );

  it("o sorteio liga a quem ainda não tem bilhetes", async () => {
    abrir("/sorteio");
    expect(await screen.findByTestId("sorteio-criar")).toHaveAttribute("href", "/criar");
  });

  it("a página inicial mostra as ferramentas do resto da festa", async () => {
    abrir("/");
    const seccao = await screen.findByTestId("landing-ferramentas");
    const destinos = within(seccao)
      .getAllByRole("link")
      .map((a) => a.getAttribute("href"));
    expect(destinos).toEqual([
      "/precario",
      "/cartaz",
      "/calendario-de-atividades",
      "/cartela-de-rifa",
      "/quadro-de-numeros",
      "/mapa-de-mesas",
      "/crachas-e-certificados",
      "/folhas-de-organizacao",
      "/cartoes-de-bingo",
      "/calculadora-de-rifa",
      "/sorteio",
    ]);
  });
});
