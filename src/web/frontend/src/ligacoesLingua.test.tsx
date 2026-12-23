import "fake-indexeddb/auto";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { CHAVE_LIGACAO_PRECARIO } from "./Cartaz";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

const escrever = vi.fn();

beforeEach(() => {
  localStorage.clear();
  escrever.mockReset().mockResolvedValue(undefined);
  Object.defineProperty(navigator, "clipboard", { value: { writeText: escrever }, configurable: true });
  const servidor = new ServidorFalso().instalar();
  servidor.partilhaEditor = true;
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
});

/** #351: quem recebe a ligação abre-a na língua de quem a mandou; em português continua sem prefixo. */
describe("as ligações copiadas levam a língua da página", () => {
  it.each([
    ["/criar", "copiar-ligacao", "/criar?"],
    ["/precario", "precario-partilhar", "/precario?p="],
    ["/editor", "editor-partilhar", "/editor?d="],
  ])("%s", async (caminho, botao, inicio) => {
    for (const prefixo of ["", "/en"]) {
      escrever.mockClear();
      window.history.pushState({}, "", prefixo + caminho);
      const vista = render(
        <ProvedorI18n>
          <App />
        </ProvedorI18n>,
      );
      await userEvent.click(await screen.findByTestId(botao));
      await waitFor(() => expect(escrever).toHaveBeenCalledTimes(1));
      const copiada = escrever.mock.calls[0]?.[0] as string;
      expect(copiada.startsWith(window.location.origin + prefixo + inicio)).toBe(true);
      if (caminho === "/precario") expect(localStorage.getItem(CHAVE_LIGACAO_PRECARIO)).toBe(copiada); // o atalho do cartaz
      vista.unmount();
    }
  });
});
