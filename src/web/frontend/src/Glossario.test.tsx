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

describe("glossário de termos da rifa", () => {
  it("mostra o título e a lista de termos, com ligação de volta ao índice dos guias", async () => {
    abrir("/glossario-de-rifas");
    const pagina = await screen.findByTestId("glossario");
    expect(
      await within(pagina).findByRole("heading", { level: 1, name: "Glossário de termos da rifa" }),
    ).toBeInTheDocument();
    expect(within(pagina).getByText("Série")).toBeInTheDocument();
    expect(within(pagina).getByText("Um grupo de bilhetes com números próprios.")).toBeInTheDocument();
    expect(within(pagina).getByRole("link", { name: "Todos os guias" })).toHaveAttribute(
      "href",
      "/como-fazer",
    );
    await waitFor(() => expect(document.title).toContain("Glossário de termos da rifa"));
  });
});
