import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoOrganizacao } from "./api";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const pedidos = () => servidor.pedidos.filter((p) => p.url === "/api/organizacao/previa.png");
const ultimo = () => pedidos().at(-1)?.corpo as PedidoOrganizacao;

beforeEach(() => {
  localStorage.clear();
  sessionStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
  window.scrollTo = vi.fn() as typeof window.scrollTo;
  window.history.pushState({}, "", "/folhas-de-organizacao");
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
});
afterEach(() => vi.unstubAllGlobals());

describe("folhas de organização (#515)", () => {
  it("cada folha começa com as suas linhas de exemplo e o que se muda fica na sua folha", async () => {
    const u = userEvent.setup();
    const primeira = await screen.findByTestId("org-celula-0-0");
    expect(primeira).toHaveValue("Bar");
    await u.clear(primeira);
    await u.type(primeira, "Porta");
    await u.click(screen.getByTestId("org-tipo-tarefas"));
    expect(screen.getByTestId("org-celula-0-0")).toHaveValue("Pedir a licença à câmara");
    await u.click(screen.getByTestId("org-tipo-presencas"));
    expect(screen.getByTestId("org-celula-0-0")).toHaveValue("Porta");
    await waitFor(() => expect(ultimo().linhas[0]).toEqual(["Porta", "", "18:00"]));
  });

  it("acrescenta e tira linhas sem perder o foco", async () => {
    const u = userEvent.setup();
    await u.click(await screen.findByTestId("org-mais"));
    expect(screen.getByTestId("org-celula-5-0")).toHaveValue("");
    await u.click(screen.getByRole("button", { name: "Tirar a linha 1" }));
    expect(screen.queryByTestId("org-celula-5-0")).toBeNull();
    expect(screen.getByTestId("org-celula-0-0")).toHaveValue("Cozinha");
    expect(screen.getByTestId("org-tirar-0")).toHaveFocus();
  });

  it("o PDF em branco não leva as linhas, e nada do que se escreveu fica no browser", async () => {
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("org-celula-0-1"), "Nome Inventado");
    await u.click(screen.getByTestId("org-branco"));
    await waitFor(() =>
      expect(servidor.pedidos.find((p) => p.url === "/api/organizacao/pdf")?.corpo).toMatchObject({
        em_branco: true,
        linhas: [],
      }),
    );
    expect(JSON.stringify({ ...localStorage })).not.toContain("Inventado");
    expect(window.location.href).not.toContain("Inventado");
  });

  it("mostra o erro do servidor e não deixa descarregar o preenchido, só o em branco", async () => {
    servidor.organizacaoErro = "Há letras que o PDF não sabe desenhar.";
    expect(await screen.findByTestId("org-erro")).toHaveTextContent("Há letras");
    expect(screen.getByTestId("org-pdf")).toBeDisabled();
    expect(screen.getByTestId("org-branco")).toBeEnabled();
  });
});
