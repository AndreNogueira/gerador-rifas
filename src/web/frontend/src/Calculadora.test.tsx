import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { Calculadora } from "./Calculadora";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

const valor = (id: string) => screen.getByTestId(id).getAttribute("data-valor");
const escrever = (id: string, texto: string) => userEvent.type(screen.getByTestId(id), texto);

beforeEach(async () => {
  localStorage.clear();
  new ServidorFalso().instalar();
  render(
    <ProvedorI18n>
      <Calculadora />
    </ProvedorI18n>,
  );
  await screen.findByTestId("calc-custo-premios");
});
afterEach(() => vi.unstubAllGlobals());

describe("calculadora de rentabilidade (#329)", () => {
  it("lê os milhares e o símbolo da moeda, e mostra o que leu", async () => {
    await escrever("calc-custo-premios", "1.500,00 €");
    await escrever("calc-preco-bilhete", "1 €");
    await escrever("calc-n-bilhetes", "2.000");
    expect(valor("calc-receita-total")).toBe("200000");
    expect(valor("calc-lucro-total")).toBe("50000");
    expect(screen.getByTestId("calc-custo-premios-lido").textContent).toBe("= 1500,00\u00a0€");
  });

  it("em português escreve o dinheiro como em Portugal, e não como no Brasil (#337)", async () => {
    await escrever("calc-preco-bilhete", "7,5");
    await escrever("calc-n-bilhetes", "2000");
    expect(screen.getByTestId("calc-receita-total").textContent).toBe("15\u00a0000,00\u00a0€");
  });

  it("o que não se percebe é avisado junto ao campo e não conta como zero", async () => {
    await escrever("calc-preco-bilhete", "2");
    await escrever("calc-n-bilhetes", "100");
    await escrever("calc-custo-premios", "abc");
    expect(screen.getByTestId("calc-custo-premios-erro")).toBeInTheDocument();
    expect(screen.getByTestId("calc-custo-premios")).toHaveAttribute("aria-invalid", "true");
    expect(screen.getByTestId("calc-lucro-total")).toHaveTextContent("—");
    expect(screen.queryByTestId("calc-aviso")).toBeNull();
  });

  it("os resultados têm cada etiqueta com o seu valor e o acerto diz pela cor se bate certo (#271)", async () => {
    await escrever("reconciliar-preco-bilhete", "2");
    await escrever("reconciliar-vendidos", "10");
    await escrever("reconciliar-entregue", "20");
    const diferenca = screen.getByTestId("reconciliar-diferenca");
    expect(diferenca).toHaveClass("cor-ok");
    await userEvent.clear(screen.getByTestId("reconciliar-entregue"));
    expect(diferenca).toHaveClass("cor-aviso");
    for (const dd of screen.getByTestId("calc-resultados").querySelectorAll("dd"))
      expect(dd.parentElement?.querySelector("dt")).not.toBeNull();
    expect(screen.getByTestId("calc-resultados").querySelectorAll("dl > div")).toHaveLength(4);
  });

  it("no acerto de contas «1.250» são mil duzentos e cinquenta", async () => {
    await escrever("reconciliar-preco-bilhete", "2");
    await escrever("reconciliar-vendidos", "625");
    await escrever("reconciliar-entregue", "1.250");
    expect(valor("reconciliar-diferenca")).toBe("0");
    await escrever("reconciliar-entregue", " e tal");
    expect(screen.getByTestId("reconciliar-diferenca")).toHaveTextContent("—");
  });
});
