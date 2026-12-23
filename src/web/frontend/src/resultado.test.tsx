import { fireEvent, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useRef } from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { useResultado } from "./resultado";

// #274/#373: o ecrã só anda por causa de um toque da própria pessoa, e nunca enquanto ela faz outra coisa.
const deslizou = vi.fn();
let topo = 0; // onde está o resultado, a contar do cimo do ecrã
let menosMovimento = false;

function Pagina() {
  const { tocou, mostrar, aviso } = useResultado();
  const alvo = useRef<HTMLElement>(null);
  return (
    <>
      <button type="button" onClick={tocou}>
        Gerar
      </button>
      <button type="button" data-testid="pronto" onClick={() => mostrar(alvo.current, "PDFs gerados")} />
      <input aria-label="Nome" />
      <dialog open>
        <button type="button">OK</button>
      </dialog>
      <section ref={alvo} tabIndex={-1} data-testid="alvo" />
      {aviso}
    </>
  );
}
/** O resultado fica pronto sem ninguém tocar em nada (um clique sem os eventos do dedo). */
const ficaPronto = () => fireEvent.click(screen.getByTestId("pronto"));
const alvo = () => screen.getByTestId("alvo");
const aviso = () => screen.queryByTestId("aviso-pronto");

beforeEach(() => {
  deslizou.mockClear();
  topo = 1000;
  menosMovimento = false;
  vi.stubGlobal("innerHeight", 740);
  vi.stubGlobal("matchMedia", () => ({ matches: menosMovimento }));
  vi.spyOn(document.documentElement, "clientHeight", "get").mockReturnValue(740);
  vi.spyOn(HTMLElement.prototype, "getBoundingClientRect").mockImplementation(
    () => new DOMRect(0, topo, 300, 200),
  );
  HTMLElement.prototype.scrollIntoView = deslizou;
  render(<Pagina />);
});
afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

describe("levar ao resultado", () => {
  it("fora do ecrã: desliza até lá e põe lá o foco", async () => {
    await userEvent.click(screen.getByText("Gerar"));
    ficaPronto();
    expect(deslizou).toHaveBeenCalledWith({ behavior: "smooth", block: "center" });
    expect(alvo()).toHaveFocus();
    expect(aviso()).not.toBeInTheDocument();
  });

  it("com «menos movimento» vai de uma vez", async () => {
    menosMovimento = true;
    await userEvent.click(screen.getByText("Gerar"));
    ficaPronto();
    expect(deslizou).toHaveBeenCalledWith({ behavior: "auto", block: "center" });
  });

  it("já à vista: não mexe no ecrã nem no foco", async () => {
    topo = 100;
    await userEvent.click(screen.getByText("Gerar"));
    ficaPronto();
    expect(deslizou).not.toHaveBeenCalled();
    expect(alvo()).not.toHaveFocus();
    expect(aviso()).not.toBeInTheDocument();
  });

  it("a pessoa foi escrever noutro campo: fica um aviso, que leva lá quando ela quiser", async () => {
    await userEvent.click(screen.getByText("Gerar"));
    await userEvent.type(screen.getByLabelText("Nome"), "Rifa");
    ficaPronto();
    expect(deslizou).not.toHaveBeenCalled();
    expect(screen.getByLabelText("Nome")).toHaveFocus();
    expect(aviso()).toHaveTextContent("PDFs gerados");
    await userEvent.click(aviso() as HTMLElement);
    expect(deslizou).toHaveBeenCalledTimes(1);
    expect(alvo()).toHaveFocus();
    expect(aviso()).not.toBeInTheDocument();
  });

  it("a pessoa rolou a página: o aviso sai sozinho quando ela chega ao resultado", async () => {
    await userEvent.click(screen.getByText("Gerar"));
    fireEvent.touchMove(document.body);
    ficaPronto();
    expect(deslizou).not.toHaveBeenCalled();
    expect(aviso()).toBeInTheDocument();
    topo = 100;
    fireEvent.scroll(window);
    expect(aviso()).not.toBeInTheDocument();
  });

  it("responder à janela de confirmação não conta como mexer na página", async () => {
    await userEvent.click(screen.getByText("Gerar"));
    await userEvent.click(screen.getByText("OK"));
    ficaPronto();
    expect(deslizou).toHaveBeenCalledTimes(1);
  });
});
