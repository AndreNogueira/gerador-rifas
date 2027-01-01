import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { fazerComprovativo } from "./comprovativoImagem";
import { ProvedorDialogos } from "./dialogos";
import { ProvedorI18n } from "./i18n";
import { MensagemComprador } from "./MensagemComprador";
import { ServidorFalso } from "./servidor-falso";

vi.mock("./comprovativoImagem", () => ({
  fazerComprovativo: vi.fn(async () => new File(["x"], "comprovativo-do-bilhete.png", { type: "image/png" })),
}));

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
});
afterEach(() => {
  vi.restoreAllMocks();
  vi.clearAllMocks();
});

async function mostrar(nomeDaRifa = "") {
  const resultado = render(
    <ProvedorI18n>
      <ProvedorDialogos>
        <MensagemComprador nomeDaRifa={nomeDaRifa} />
      </ProvedorDialogos>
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

  it("o comprovativo em imagem leva a rifa, o número e o sorteio, nunca o nome do comprador (#508)", async () => {
    URL.createObjectURL = vi.fn(() => "blob:comprovativo");
    URL.revokeObjectURL = vi.fn();
    await mostrar("Rifa de Natal");
    expect(screen.getByTestId("comprovativo-fazer")).toBeDisabled();
    await userEvent.type(screen.getByTestId("msg-comprador-numero"), "0047");
    await userEvent.type(screen.getByTestId("msg-comprador-nome"), "Maria");
    await userEvent.click(screen.getByTestId("comprovativo-fazer"));
    const [numero, textos] = vi.mocked(fazerComprovativo).mock.calls[0] ?? [];
    expect(numero).toBe("0047");
    expect(textos?.rifa).toBe("Rifa de Natal");
    expect(textos?.quando).toBe("a combinar");
    expect(textos?.aviso).toBe("Este comprovativo não substitui o bilhete em papel.");
    expect(JSON.stringify(textos)).not.toContain("Maria");
    const previa = await screen.findByTestId("comprovativo-previa");
    expect(previa.getAttribute("alt")).toContain("0047");
    expect(previa.getAttribute("alt")).not.toContain("Maria");
    expect(screen.getByTestId("comprovativo-descarregar")).toBeInTheDocument();
    // mudou o que lá está escrito: a imagem deixa de servir
    await userEvent.type(screen.getByTestId("comprovativo-rifa"), " 2");
    expect(screen.queryByTestId("comprovativo-previa")).not.toBeInTheDocument();
  });
});
