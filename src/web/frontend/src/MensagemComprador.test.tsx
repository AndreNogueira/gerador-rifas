import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { ProvedorI18n } from "./i18n";
import { MensagemComprador } from "./MensagemComprador";
import { ServidorFalso } from "./servidor-falso";

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
});
afterEach(() => {
  vi.restoreAllMocks();
});

async function mostrar() {
  const resultado = render(
    <ProvedorI18n>
      <MensagemComprador />
    </ProvedorI18n>,
  );
  await waitFor(() => expect(document.querySelector('[aria-busy="true"]')).not.toBeInTheDocument());
  return resultado;
}

describe("a mensagem para o comprador (B11.7)", () => {
  it("o botão do WhatsApp começa desativado sem número de bilhete", async () => {
    await mostrar();
    expect(screen.getByTestId("msg-comprador-whatsapp")).toBeDisabled();
  });

  it("escreve a mensagem sem nome, com «a combinar» quando não se diz a hora, e abre o WhatsApp com o texto", async () => {
    await mostrar();
    const aberto = vi.spyOn(window, "open").mockImplementation(() => null);
    await userEvent.type(screen.getByTestId("msg-comprador-numero"), "0047");
    expect(screen.getByTestId("msg-comprador-texto")).toHaveValue(
      "O seu bilhete n.º 0047 está confirmado. O sorteio é a combinar. Boa sorte!",
    );
    expect(screen.getByTestId("msg-comprador-whatsapp")).not.toBeDisabled();
    await userEvent.click(screen.getByTestId("msg-comprador-whatsapp"));
    expect(aberto).toHaveBeenCalledTimes(1);
    expect(String(aberto.mock.calls[0]?.[0])).toBe(
      "https://wa.me/?text=" +
        encodeURIComponent("O seu bilhete n.º 0047 está confirmado. O sorteio é a combinar. Boa sorte!"),
    );
  });

  it("com o nome e a hora preenchidos, a mensagem cumprimenta pelo nome e usa a hora escrita", async () => {
    await mostrar();
    await userEvent.type(screen.getByTestId("msg-comprador-numero"), "A-0007");
    await userEvent.type(screen.getByTestId("msg-comprador-nome"), "Maria");
    await userEvent.type(screen.getByTestId("msg-comprador-quando"), "sábado às 20h");
    expect(screen.getByTestId("msg-comprador-texto")).toHaveValue(
      "Olá Maria! O seu bilhete n.º A-0007 está confirmado. O sorteio é sábado às 20h. Boa sorte!",
    );
  });
});
