import { describe, expect, test } from "vitest";
import { calcular, moedaPadrao } from "./rentabilidade";

const campos = (p: Partial<Parameters<typeof calcular>[0]> = {}) => ({
  custoPremios: "100",
  outrosCustos: "50",
  precoBilhete: "2",
  nBilhetes: "100",
  percentagem: "100",
  ...p,
});

describe("calculadora", () => {
  test("lucro e ponto de equilíbrio com números simples", () => {
    const r = calcular(campos());
    expect(r.custosTotais).toBe(15000); // 150,00€
    expect(r.receitaTotal).toBe(20000); // 200,00€
    expect(r.lucroTotal).toBe(5000);
    expect(r.equilibrio).toBe(75); // 150/2 = 75 bilhetes
    expect(r.prejuizo).toBe(false);
  });

  test("vírgula decimal e prejuízo mesmo vendendo tudo", () => {
    const r = calcular(campos({ custoPremios: "200,5", precoBilhete: "1", nBilhetes: "100" }));
    expect(r.custosTotais).toBe(20050 + 5000);
    expect(r.lucroTotal).toBeLessThan(0);
    expect(r.prejuizo).toBe(true);
  });

  test("sem preço não há ponto de equilíbrio", () => {
    expect(calcular(campos({ precoBilhete: "0" })).equilibrio).toBeNull();
  });

  test("percentagem vendida é usada e fica entre 0 e 100", () => {
    const r = calcular(campos({ percentagem: "50" }));
    expect(r.receitaPercentagem).toBe(10000);
    expect(calcular(campos({ percentagem: "150" })).receitaPercentagem).toBe(20000);
  });

  test("entradas inválidas ou negativas contam como zero", () => {
    const r = calcular(campos({ custoPremios: "abc", nBilhetes: "-5" }));
    expect(r.custosTotais).toBe(5000);
    expect(r.receitaTotal).toBe(0);
  });

  test("moeda por omissão segue a língua", () => {
    expect(moedaPadrao("pt")).toBe("EUR");
    expect(moedaPadrao("pt-br")).toBe("BRL");
    expect(moedaPadrao("ja")).toBe("JPY");
    expect(moedaPadrao("zz")).toBe("EUR");
  });
});
