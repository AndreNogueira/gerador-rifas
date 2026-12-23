import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

// Dois separadores do mesmo browser (issue #326): partilham o `localStorage` e as reservas (`navigator.locks`), cada um tem o seu `sessionStorage`.
let servidor: ServidorFalso;
let reservas: ReservasFalsas;

class ReservasFalsas {
  ocupadas = new Set<string>();
  /** O mínimo de `LockManager.request` que `reservarSessao` usa: `ifAvailable` ou `signal`. */
  request = async (
    nome: string,
    opcoes: { ifAvailable?: boolean; signal?: AbortSignal },
    usar: (r: object | null) => Promise<void> | undefined,
  ) => {
    if (this.ocupadas.has(nome) && opcoes.ifAvailable) return usar(null);
    while (this.ocupadas.has(nome)) {
      if (opcoes.signal?.aborted) throw new DOMException("desistiu", "AbortError");
      await new Promise((r) => setTimeout(r, 10));
    }
    this.ocupadas.add(nome);
    await usar({ name: nome });
    this.ocupadas.delete(nome);
  };
}

const ficheiro = (nome: string, tipo = "application/pdf") => new File(["%PDF-1.4 x"], nome, { type: tipo });

function abrirSeparador() {
  const { container, unmount } = render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
  return { ...within(container), unmount };
}
const criadas = () => servidor.chamadas("POST", /\/api\/sessoes$/).length;

beforeEach(() => {
  localStorage.clear();
  window.history.pushState(null, "", "/criar");
  servidor = new ServidorFalso().instalar();
  reservas = new ReservasFalsas();
  Object.defineProperty(navigator, "locks", { value: reservas, configurable: true });
});
afterEach(() => {
  vi.unstubAllGlobals();
  Reflect.deleteProperty(navigator, "locks");
});

async function separadorComTemplate(nome: string) {
  const a = abrirSeparador();
  await userEvent.upload(await a.findByTestId("upload-template"), ficheiro(nome));
  await waitFor(() => expect(a.getByTestId("estado-template")).toHaveTextContent(nome));
  return a;
}

describe("cada separador tem a sua sessão (issue #326)", () => {
  it("um separador novo não mexe no trabalho do primeiro, nem ao carregar nem em «Limpar tudo»", async () => {
    const a = await separadorComTemplate("A.pdf");
    sessionStorage.clear(); // o separador novo começa com o seu vazio
    const b = await separadorComTemplate("B.pdf");
    expect(criadas()).toBe(2);
    expect(servidor.sessoes.get("sessao1")?.template.nome).toBe("A.pdf");
    expect(servidor.sessoes.get("sessao2")?.template.nome).toBe("B.pdf");
    expect(a.getByTestId("estado-template")).toHaveTextContent("A.pdf");
    await userEvent.click(b.getByTestId("limpar"));
    await userEvent.click(await b.findByTestId("dialogo-ok"));
    await waitFor(() => expect(servidor.sessoes.has("sessao2")).toBe(false));
    expect(servidor.sessoes.get("sessao1")?.template.nome).toBe("A.pdf");
  });

  it("duplicar um separador copia o sessionStorage, mas não fica com a sessão do original", async () => {
    await separadorComTemplate("A.pdf");
    expect(sessionStorage.getItem("rifas.sessao")).toBe("sessao1");
    const b = abrirSeparador();
    await waitFor(() => expect(criadas()).toBe(2), { timeout: 4000 });
    await waitFor(() =>
      expect(b.getByTestId("estado-template")).toHaveTextContent(
        "Carregue o PDF do seu modelo ou escolha um desenho pronto.",
      ),
    );
    expect(b.queryByTestId("sessao-perdida")).toBeNull();
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
  });

  it("recarregar espera que a página anterior solte a reserva e retoma a mesma sessão", async () => {
    const a = await separadorComTemplate("A.pdf");
    a.unmount();
    setTimeout(() => reservas.ocupadas.clear(), 100); // o browser só a solta um instante depois
    const b = abrirSeparador();
    await waitFor(() => expect(b.getByTestId("estado-template")).toHaveTextContent("A.pdf"));
    expect(criadas()).toBe(1);
  });

  it("reabrir o browser retoma o último trabalho, mesmo que depois se tenha aberto um separador vazio", async () => {
    const a = await separadorComTemplate("A.pdf");
    sessionStorage.clear();
    const b = abrirSeparador();
    await waitFor(() => expect(criadas()).toBe(2));
    await waitFor(() => expect(sessionStorage.getItem("rifas.sessao")).toBe("sessao2"));
    expect(localStorage.getItem("rifas.sessao")).toBe("sessao1"); // a vazia não lhe tira o lugar
    a.unmount();
    b.unmount();
    reservas.ocupadas.clear(); // fechou-se tudo
    sessionStorage.clear();
    const c = abrirSeparador();
    await waitFor(() => expect(c.getByTestId("estado-template")).toHaveTextContent("A.pdf"));
    expect(criadas()).toBe(2);
  });
});
