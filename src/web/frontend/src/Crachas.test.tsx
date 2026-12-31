import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoCrachas } from "./api";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const pedidos = () => servidor.pedidos.filter((p) => p.url === "/api/crachas/previa.png");
const ultimo = () => pedidos().at(-1)?.corpo as PedidoCrachas;

function montar() {
  window.history.pushState({}, "", "/crachas-e-certificados");
  return render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

beforeEach(() => {
  localStorage.clear();
  sessionStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
  window.scrollTo = vi.fn() as typeof window.scrollTo;
});
afterEach(() => vi.unstubAllGlobals());

describe("crachás, certificados e marcadores (#514)", () => {
  it("sem nomes não pede nada ao servidor e não deixa descarregar", async () => {
    montar();
    expect(await screen.findByTestId("crachas-pdf")).toBeDisabled();
    expect(pedidos()).toHaveLength(0);
  });

  it("cada desenho tem os seus campos e a conta das páginas", async () => {
    montar();
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("crachas-nomes"), "Ana\n\nRui\nBia");
    expect(screen.getByTestId("crachas-total")).toHaveTextContent("3");
    expect(screen.getByTestId("crachas-texto")).toBeInTheDocument();
    expect(screen.queryByTestId("crachas-frase")).toBeNull();
    await u.click(screen.getByTestId("crachas-tipo-certificado"));
    expect(screen.getByTestId("crachas-total")).toHaveTextContent("Páginas: 3");
    await u.type(screen.getByTestId("crachas-frase"), "Obrigado");
    expect(screen.queryByTestId("crachas-texto")).toBeNull();
    await waitFor(() =>
      expect(ultimo()).toMatchObject({
        tipo: "certificado",
        nomes: "Ana\n\nRui\nBia",
        frase: "Obrigado",
      }),
    );
  });

  it("os nomes não ficam no browser nem no endereço", async () => {
    const pagina = montar();
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("crachas-nomes"), "Zulmira Segredo");
    await waitFor(() => expect(pedidos().length).toBeGreaterThan(0));
    const guardado = JSON.stringify([{ ...localStorage }, { ...sessionStorage }, document.cookie]);
    expect(guardado).not.toContain("Zulmira");
    expect(window.location.href).not.toContain("Zulmira");
    pagina.unmount();
    montar();
    expect(await screen.findByTestId("crachas-nomes")).toHaveValue("");
  });

  it("um nome que não serve mostra o aviso e desativa a descarga", async () => {
    servidor.crachasErro = "Linhas da lista: 2.";
    montar();
    await userEvent.type(await screen.findByTestId("crachas-nomes"), "Ana");
    expect(await screen.findByTestId("crachas-erro")).toHaveTextContent("Linhas da lista: 2.");
    expect(screen.getByTestId("crachas-pdf")).toBeDisabled();
  });

  it("«Recomeçar» pergunta antes de apagar a lista", async () => {
    montar();
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("crachas-nomes"), "Ana");
    await u.click(screen.getByTestId("crachas-recomecar"));
    await u.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(screen.getByTestId("crachas-nomes")).toHaveValue(""));
  });
});
