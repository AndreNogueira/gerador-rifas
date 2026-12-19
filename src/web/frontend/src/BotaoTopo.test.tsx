import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { BotaoTopo } from "./BotaoTopo";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
  Object.defineProperty(window, "scrollY", { value: 0, writable: true, configurable: true });
});
afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});

/** Simula scroll para a posição `y` e dispara o evento que o componente ouve. */
function rolarPara(y: number) {
  Object.defineProperty(window, "scrollY", { value: y, writable: true, configurable: true });
  fireEvent.scroll(window);
}

async function mostrar() {
  const resultado = render(
    <ProvedorI18n>
      <BotaoTopo />
    </ProvedorI18n>,
  );
  await waitFor(() => expect(document.querySelector('[aria-busy="true"]')).not.toBeInTheDocument());
  return resultado;
}

describe("o botão de voltar ao topo", () => {
  it("não aparece quando a página está perto do topo", async () => {
    await mostrar();
    expect(screen.queryByTestId("botao-topo")).not.toBeInTheDocument();
  });

  it("aparece depois de descer mais de 400px", async () => {
    await mostrar();
    rolarPara(500);
    await waitFor(() => expect(screen.getByTestId("botao-topo")).toBeInTheDocument());
  });

  it("desaparece outra vez ao voltar perto do topo", async () => {
    await mostrar();
    rolarPara(500);
    await waitFor(() => expect(screen.getByTestId("botao-topo")).toBeInTheDocument());
    rolarPara(100);
    await waitFor(() => expect(screen.queryByTestId("botao-topo")).not.toBeInTheDocument());
  });

  it("ao clicar volta suavemente ao topo", async () => {
    await mostrar();
    rolarPara(500);
    await waitFor(() => expect(screen.getByTestId("botao-topo")).toBeInTheDocument());
    const scrollTo = vi.fn();
    vi.stubGlobal("scrollTo", scrollTo);
    vi.stubGlobal("matchMedia", (q: string) => ({
      matches: false,
      media: q,
      addEventListener: () => undefined,
      removeEventListener: () => undefined,
    }));
    fireEvent.click(screen.getByTestId("botao-topo"));
    expect(scrollTo).toHaveBeenCalledWith({ top: 0, behavior: "smooth" });
  });

  it("respeita prefers-reduced-motion e volta ao topo sem animação", async () => {
    await mostrar();
    rolarPara(500);
    await waitFor(() => expect(screen.getByTestId("botao-topo")).toBeInTheDocument());
    const scrollTo = vi.fn();
    vi.stubGlobal("scrollTo", scrollTo);
    vi.stubGlobal("matchMedia", (q: string) => ({
      matches: q === "(prefers-reduced-motion: reduce)",
      media: q,
      addEventListener: () => undefined,
      removeEventListener: () => undefined,
    }));
    fireEvent.click(screen.getByTestId("botao-topo"));
    expect(scrollTo).toHaveBeenCalledWith({ top: 0, behavior: "auto" });
  });

  it("tem aria-label traduzido", async () => {
    await mostrar();
    rolarPara(500);
    await waitFor(() =>
      expect(screen.getByTestId("botao-topo")).toHaveAttribute("aria-label", "Voltar ao topo"),
    );
  });
});
