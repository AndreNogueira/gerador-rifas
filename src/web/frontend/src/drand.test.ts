import { describe, expect, it, vi } from "vitest";
import { codigoDoDrand, horaDaRonda, rondaDoDrand } from "./drand";

// os mesmos casos de tests/test_sorteio.py
describe("drand", () => {
  it.each([
    [1595431050, 1],
    [1595431051, 2],
    [1595431080, 2],
    [1595431081, 3],
    [1798923600, 6783086],
    [0, 1],
  ])("a partir de %i é a ronda %i", (momento, ronda) => {
    expect(rondaDoDrand(momento)).toBe(ronda);
    expect(horaDaRonda(ronda)).toBeGreaterThanOrEqual(momento);
  });

  it("pede a ronda indicada e recusa uma resposta de outra", async () => {
    const pedidos: string[] = [];
    vi.stubGlobal("fetch", async (url: string) => {
      pedidos.push(url);
      return new Response(JSON.stringify({ round: 7, randomness: "ab" }));
    });
    expect(await codigoDoDrand(7)).toBe("drand:7:ab");
    await expect(codigoDoDrand(8)).rejects.toThrow();
    expect(pedidos).toEqual(["https://api.drand.sh/public/7", "https://api.drand.sh/public/8"]);
  });
});
