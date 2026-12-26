import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { nomeSeguro } from "./descarga";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
let descargas: string[];

beforeEach(() => {
  localStorage.clear();
  window.history.pushState({}, "", "/criar"); // a ferramenta (desde o B5b; "/" passou a ser a landing)
  servidor = new ServidorFalso().instalar();
  descargas = [];
  URL.createObjectURL = vi.fn(() => "blob:falso");
  URL.revokeObjectURL = vi.fn();
  vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(function (this: HTMLAnchorElement) {
    descargas.push(this.download);
  });
});
afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

function abrir() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

describe("exportar a lista e a folha de controlo (M2)", () => {
  it("o CSV e a folha pedem o que está no formulário e descarregam com o nome da rifa", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("nome"), "Rifa de Natal");
    await userEvent.type(screen.getByTestId("prefixos"), "A-");
    await userEvent.click(screen.getByTestId("exportar-csv"));
    await waitFor(() => expect(descargas).toEqual(["Rifa de Natal.csv"]));
    const csv = servidor.chamadas("POST", /\/api\/exportar\/lista\.csv$/)[0];
    expect(csv?.corpo).toMatchObject({ nome: "Rifa de Natal", prefixos: "A-", inicio: "1", fim: "1000" });
    await userEvent.click(screen.getByTestId("exportar-controlo"));
    await waitFor(() => expect(descargas).toEqual(["Rifa de Natal.csv", "Controlo - Rifa de Natal.pdf"]));
    expect(servidor.chamadas("POST", /\/api\/exportar\/controlo\.pdf$/)).toHaveLength(1);
  });

  it("a folha de entrega leva os bilhetes por bloco (10 por omissão) e descarrega com o nome da rifa", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("nome"), "Rifa de Natal");
    const porBloco = screen.getByLabelText("Bilhetes por bloco");
    expect(porBloco).toHaveValue("10");
    await userEvent.clear(porBloco);
    await userEvent.type(porBloco, "25");
    await userEvent.click(screen.getByTestId("exportar-entrega"));
    await waitFor(() => expect(descargas).toEqual(["Entrega - Rifa de Natal.pdf"]));
    const pedido = servidor.chamadas("POST", /\/api\/exportar\/entrega\.pdf$/)[0];
    expect(pedido?.corpo).toMatchObject({ nome: "Rifa de Natal", por_bloco: "25" });
  });

  it("sem nome o ficheiro chama-se «rifas»", async () => {
    abrir();
    await userEvent.click(await screen.findByTestId("exportar-csv"));
    await waitFor(() => expect(descargas).toEqual(["rifas.csv"]));
  });

  it("se o servidor recusar mostra o aviso e não descarrega nada", async () => {
    servidor.exportarErro = "No máximo 30 000 números por pedido.";
    abrir();
    await userEvent.click(await screen.findByTestId("exportar-csv"));
    expect(await screen.findByText("No máximo 30 000 números por pedido.")).toBeInTheDocument();
    expect(descargas).toEqual([]);
  });

  it("a ficha de encomenda (B11.6) pede o que está no formulário e descarrega com o nome da rifa", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("nome"), "Rifa de Natal");
    await userEvent.click(screen.getByTestId("exportar-ficha"));
    await waitFor(() => expect(descargas).toEqual(["Ficha de encomenda - Rifa de Natal.pdf"]));
    expect(servidor.chamadas("POST", /\/api\/sessoes\/.+\/ficha-encomenda\.pdf$/)).toHaveLength(1);
  });

  it("se o servidor recusar a ficha de encomenda mostra o aviso e não descarrega nada", async () => {
    servidor.fichaErro = "Sem modelo carregado.";
    abrir();
    await userEvent.click(await screen.findByTestId("exportar-ficha"));
    expect(await screen.findByText("Sem modelo carregado.")).toBeInTheDocument();
    expect(descargas).toEqual([]);
  });

  it("nomeSeguro tira o que o Windows não aceita e os pontos e espaços das pontas", () => {
    expect(nomeSeguro('  Rifa: "Natal" <2026>/a\\b|c?d*  ')).toBe("Rifa Natal 2026abcd");
    expect(nomeSeguro("..")).toBe("");
    expect(nomeSeguro("x".repeat(200))).toHaveLength(80);
  });
});
