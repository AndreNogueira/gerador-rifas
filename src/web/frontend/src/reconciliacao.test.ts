// Espelha tests/test_reconciliacao.py: os mesmos vetores, para `reconciliar` dar sempre o mesmo resultado no browser e no core.
import { describe, expect, it } from "vitest";
import { reconciliar } from "./reconciliacao";

describe("reconciliar", () => {
  it("bate certo", () => {
    expect(reconciliar(250, 10, 2500)).toEqual({ esperado: 2500, diferenca: 0 });
  });

  it("falta dinheiro", () => {
    const r = reconciliar(250, 10, 2400);
    expect(r.esperado).toBe(2500);
    expect(r.diferenca).toBe(-100);
  });

  it("sobra dinheiro", () => {
    expect(reconciliar(250, 10, 2600).diferenca).toBe(100);
  });

  it("sem bilhetes vendidos", () => {
    expect(reconciliar(250, 0, 0)).toEqual({ esperado: 0, diferenca: 0 });
  });

  it.each([
    [-1, 10, 0],
    [250, -1, 0],
    [250, 10, -1],
  ])("valor negativo (%d, %d, %d) dá erro", (preco, vendidos, entregue) => {
    expect(() => reconciliar(preco, vendidos, entregue)).toThrow();
  });
});
