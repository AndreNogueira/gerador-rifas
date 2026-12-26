import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";
import { lerFeitos } from "./sorteiosFeitos";

// o sorteio de referência (tests/test_sorteio.py): «semente-um», 3 de 1 a 100 → 29, 38, 74
const t = (id: string) => screen.getByTestId(id);
const ha = (id: string) => screen.queryByTestId(id);
let escrito: string[];

beforeEach(() => {
  localStorage.clear();
  new ServidorFalso().instalar();
  escrito = [];
  URL.createObjectURL = vi.fn(() => "blob:imagem");
  URL.revokeObjectURL = vi.fn();
  // o jsdom não desenha: chega uma tela que guarda o que se escreveu
  const tela = new Proxy(
    { measureText: () => ({ width: 10 }), fillText: (s: string) => escrito.push(s) },
    { get: (alvo, k) => (k in alvo ? alvo[k as keyof typeof alvo] : () => {}), set: () => true },
  );
  vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue(tela as never);
  vi.spyOn(HTMLCanvasElement.prototype, "toBlob").mockImplementation((f) => f(new Blob(["png"])));
});
afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
  Reflect.deleteProperty(navigator, "share");
  Reflect.deleteProperty(navigator, "canShare");
});

function abrir(url = "/sorteio") {
  window.history.pushState({}, "", url);
  return render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}

async function sortear(titulo = "") {
  await userEvent.type(await screen.findByTestId("sorteio-semente"), "semente-um");
  await userEvent.clear(t("sorteio-n"));
  await userEvent.type(t("sorteio-n"), "3");
  if (titulo) await userEvent.type(t("sorteio-palco-titulo"), titulo);
  await userEvent.click(t("sorteio-sortear"));
}

describe("imagem do resultado (#511)", () => {
  it("leva o título, os números, a data e o endereço; o prémio só com a caixa marcada", async () => {
    abrir();
    await screen.findByTestId("sorteio-semente");
    expect(ha("sorteio-imagem")).toBeNull(); // sem resultado não há imagem
    await sortear("Rifa da Turma");
    await userEvent.type(t("cartao-premio"), "Cabaz");
    expect(t("sorteio-imagem-premio")).not.toBeChecked();
    await userEvent.click(t("sorteio-imagem-fazer"));
    await screen.findByTestId("sorteio-imagem-previa");
    for (const parte of ["Rifa da Turma", "29", "38", "74", "Confirme em localhost:3000/sorteio"])
      expect(escrito).toContain(parte);
    expect(escrito.join(" ")).not.toContain("Cabaz");
    expect(escrito.join(" ")).toMatch(/\d{4}.*\d\d:\d\d/);
    expect(ha("sorteio-imagem-partilhar")).toBeNull(); // o browser não sabe partilhar ficheiros
    expect(t("sorteio-imagem-descarregar")).toBeInTheDocument();

    await userEvent.click(t("sorteio-imagem-premio")); // mudou o que lá está escrito: faz-se outra
    expect(ha("sorteio-imagem-previa")).toBeNull();
    escrito = [];
    await userEvent.click(t("sorteio-imagem-vertical"));
    await userEvent.click(t("sorteio-imagem-fazer"));
    await screen.findByTestId("sorteio-imagem-previa");
    expect(escrito).toContain("Prémio: Cabaz → 29");
  });

  it("a partilha leva o ficheiro e a ligação completa no texto", async () => {
    const share = vi.fn(async (_: ShareData) => {});
    Object.assign(navigator, { share, canShare: () => true });
    abrir();
    await sortear();
    await userEvent.click(t("sorteio-imagem-fazer"));
    await userEvent.click(await screen.findByTestId("sorteio-imagem-partilhar"));
    expect(share.mock.calls[0]?.[0].files?.[0]?.name).toBe("sorteio-quadrado.png");
    expect(share.mock.calls[0]?.[0].text).toContain("29, 38, 74");
    expect(share.mock.calls[0]?.[0].text).toContain("/sorteio?de=1&ate=100&n=3&s=semente-um");
  });
});

describe("sorteios feitos neste aparelho (#511)", () => {
  it("guarda o que se sorteia aqui, sem repetir, com o título, e a entrada abre a ligação", async () => {
    abrir();
    await screen.findByTestId("sorteio-semente");
    expect(ha("sorteios-feitos")).toBeNull();
    await sortear();
    await userEvent.click(t("sorteio-sortear"));
    expect(lerFeitos()).toHaveLength(1);
    await userEvent.type(t("sorteio-palco-titulo"), "Natal");
    expect(lerFeitos()[0]?.titulo).toBe("Natal");
    expect(t("sorteio-feito-0")).toHaveTextContent("Natal");
    expect(t("sorteio-feito-0")).toHaveTextContent("29, 38, 74");
    expect(t("sorteio-feito-0-abrir")).toHaveAttribute("href", "/sorteio?de=1&ate=100&n=3&s=semente-um");
    expect(t("sorteios-feitos")).toHaveTextContent("só neste aparelho");
  });

  it("abrir a ligação de outra pessoa não a guarda", async () => {
    abrir("/sorteio?de=1&ate=100&n=3&s=semente-um");
    await screen.findByTestId("sorteio-resultado");
    expect(lerFeitos()).toEqual([]);
    expect(ha("sorteios-feitos")).toBeNull();
    expect(t("sorteio-imagem")).toBeInTheDocument(); // mas pode fazer-se a imagem do que se vê
  });

  it("para o ecrã inteiro, só entra (e só há imagem) depois de revelado", async () => {
    abrir();
    await userEvent.type(await screen.findByTestId("sorteio-semente"), "semente-um");
    await userEvent.click(t("sorteio-palco"));
    await userEvent.keyboard("{Escape}");
    if (ha("palco-fechar")) await userEvent.click(t("palco-fechar"));
    await waitFor(() => expect(ha("sorteio-por-revelar")).not.toBeNull());
    expect(lerFeitos()).toEqual([]);
    expect(ha("sorteio-imagem")).toBeNull();
    await userEvent.click(t("sorteio-mostrar-aqui"));
    expect(lerFeitos()).toHaveLength(1);
    expect(t("sorteio-imagem")).toBeInTheDocument();
  });

  it("apaga um, e apagar todos pede confirmação", async () => {
    abrir();
    await sortear();
    await userEvent.type(t("sorteio-semente"), "-2");
    await userEvent.click(t("sorteio-sortear"));
    expect(lerFeitos()).toHaveLength(2);
    await userEvent.click(t("sorteio-feito-1-apagar"));
    expect(lerFeitos()).toHaveLength(1);
    await userEvent.click(t("sorteios-feitos-apagar-todos"));
    expect(lerFeitos()).toHaveLength(1); // ainda por confirmar
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(lerFeitos()).toEqual([]));
    expect(ha("sorteios-feitos")).toBeNull();
  });
});
