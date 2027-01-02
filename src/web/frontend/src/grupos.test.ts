import { describe, expect, it } from "vitest";
import {
  type Abaixo,
  amigoSecreto,
  aoAcaso,
  equipas,
  fragmentoDoAmigo,
  lerFragmentoDoAmigo,
  pares,
  regra,
} from "./grupos";
import casos from "./grupos.casos.json";
import { sha256Hex } from "./sorteador";

/** O mesmo «acaso» fixo de `tests/test_grupos.py` (`sorteio._abaixo_de`). */
function acaso(semente: string): Abaixo {
  let contador = 0;
  return (m) => {
    const c = contador++;
    const limite = (1n << 64n) - ((1n << 64n) % BigInt(m));
    for (let j = 0; ; j++) {
      const x = BigInt(`0x${sha256Hex(`${semente}:${c}:${j}`).slice(0, 16)}`);
      if (x < limite) return Number(x % BigInt(m));
    }
  };
}

describe("grupos (#519)", () => {
  it("dá o mesmo que o motor em Python", () => {
    for (const c of casos.equipas) expect(equipas(c.nomes, c.quantas, acaso(c.semente))).toEqual(c.grupos);
    for (const c of casos.pares) expect(pares(c.nomes, acaso(c.semente))).toEqual(c.grupos);
    for (const c of casos.amigo) {
      const proibidos = new Set(c.regras.map(([a, b]) => regra(a as number, b as number)));
      expect(amigoSecreto(c.n, proibidos, acaso(c.semente)), c.nome).toEqual(
        "calha" in c ? c.calha : c.impossivel,
      );
    }
  });

  it("ninguém calha a si próprio, e o acaso fica dentro do pedido", () => {
    for (let i = 0; i < 200; i++) {
      const calha = amigoSecreto(6) as number[];
      expect([...calha].sort()).toEqual([0, 1, 2, 3, 4, 5]);
      expect(calha.every((j, k) => j !== k)).toBe(true);
      expect(aoAcaso(3)).toBeLessThan(3);
    }
    expect(amigoSecreto(2)).toBeNull();
    expect(equipas(["a", "b"], 3)).toBeNull();
    expect(pares(["a"])).toBeNull();
  });

  it("a ligação leva só o par dessa pessoa e recusa o que foi mexido", () => {
    const f = fragmentoDoAmigo("Zé Maria", "Ana 🎁");
    expect(f).toMatch(/^#amigo=[\w-]+\.[0-9a-f]{8}$/);
    expect(f).not.toContain("Ana");
    expect(lerFragmentoDoAmigo(f)).toEqual({ quem: "Zé Maria", aQuem: "Ana 🎁" });
    expect(lerFragmentoDoAmigo(f.slice(0, -1))).toBeNull();
    expect(lerFragmentoDoAmigo(f.replace("#amigo=", "#amigo=A"))).toBeNull();
    expect(lerFragmentoDoAmigo("#amigo=")).toBeNull();
  });
});
