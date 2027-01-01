import { describe, expect, it } from "vitest";
import { MAX_LIGACAO } from "./listaSorteio";
import {
  apurarNomes,
  canonicaDosNomes,
  fragmentoComNomes,
  fragmentoDosNomes,
  impressaoDosNomes,
  lerLigacaoDeNomes,
  lerNomes,
  ligacaoDeNomes,
  MAX_NOMES,
  pesquisaDosNomes,
  sortearPosicoes,
  tirarNomes,
} from "./nomesSorteio";
import casos from "./nomesSorteio.casos.json";
import { sortear } from "./sorteador";

const TURMA = ["Ana", "Bruno", "José Maria", "王小明", "Zoë"];
const P = pesquisaDosNomes(TURMA.length, 2, " drand:1:ab ");
const I = impressaoDosNomes(TURMA);

describe("sortear nomes: os casos de tests/test_sorteio_nomes.py (#510)", () => {
  it.each(casos)("$caso", (c) => {
    const a = apurarNomes(lerNomes(c.texto), c.todas);
    expect(a).toEqual({ nomes: c.nomes, repetidos: c.repetidos, exemplos: c.exemplos });
    expect(impressaoDosNomes(a.nomes)).toBe(c.impressao);
    if (c.quantos) expect(sortearPosicoes(a.nomes.length, c.quantos, c.codigo ?? "")).toEqual(c.posicoes);
    expect(lerNomes(canonicaDosNomes(a.nomes))).toEqual(a.nomes); // ler outra vez não muda nada
  });

  it("são as posições do sorteio de números, e a ordem da lista conta", () => {
    expect(sortearPosicoes(100, 3, "semente-um")).toEqual(sortear(1, 100, 3, "semente-um"));
    expect(impressaoDosNomes([...TURMA].reverse())).not.toBe(I);
  });

  it("recusa listas vazias, grandes demais ou com menos nomes do que os pedidos", () => {
    for (const [total, n, s] of [
      [0, 1, "s"],
      [3, 4, "s"],
      [3, 1, " "],
      [MAX_NOMES + 1, 1, "s"],
    ] as const)
      expect(sortearPosicoes(total, n, s)).toBeNull();
  });

  it("meio emoji não parte nada, e tirar quem saiu tira também as repetições", () => {
    expect(lerNomes("Ana \ud83d")).toEqual(["Ana \ufffd"]);
    expect(tirarNomes(["Ana", "Rui", "ANA", "Eva"], ["ana"])).toEqual(["Rui", "Eva"]);
  });
});

describe("a ligação de um sorteio de nomes (#510)", () => {
  it("sem os nomes leva só a quantidade e a impressão digital, no fragmento", () => {
    const f = fragmentoDosNomes(P, I);
    expect(P).toBe("?nomes=5&n=2&s=drand%3A1%3Aab");
    expect(f).toMatch(new RegExp(`^#nomes=${I}\\.\\.[0-9a-f]{8}$`));
    expect(lerLigacaoDeNomes(P, f)).toEqual({
      prova: { quantos: 5, impressao: I },
      quantos: 2,
      semente: "drand:1:ab",
      nomes: null,
    });
  });

  it("com os nomes dá a mesma lista; se não couber, null", () => {
    const f = fragmentoComNomes("https://x.pt/sorteio", P, I, TURMA) as string;
    expect(lerLigacaoDeNomes(P, f)?.nomes).toEqual(TURMA);
    expect(lerLigacaoDeNomes(P.replaceAll("%3A", ":"), f)?.nomes).toEqual(TURMA); // uma app que reescreve o endereço
    const muitos = Array.from({ length: 300 }, (_, i) => `Pessoa ${i}`);
    expect(fragmentoComNomes("", "?", impressaoDosNomes(muitos), muitos)).toBeNull();
    expect(`https://x.pt/sorteio${P}${f}`.length).toBeLessThan(MAX_LIGACAO);
  });

  it("cortada ou mexida em qualquer ponto não se usa, mas continua a dizer que era de nomes", () => {
    const f = fragmentoComNomes("", P, I, TURMA) as string;
    const outra = P.replace("n=2", "n=3");
    for (const [p, x] of [
      [P, ""],
      [P, f.slice(0, -1)],
      [P, f.replace(".", ".A")],
      [P, fragmentoDosNomes(P, "0".repeat(64), TURMA)], // a conferência está certa, a lista não
      [outra, f],
      ["", f],
      ["?nomes=2&n=3&s=a", fragmentoDosNomes("?nomes=2&n=3&s=a", I)], // mais sorteados do que nomes
    ] as const) {
      expect(lerLigacaoDeNomes(p, x)).toBeNull();
      expect(ligacaoDeNomes(p, x)).toBe(true);
    }
    expect(ligacaoDeNomes("?de=1&ate=9", "#lista=x")).toBe(false);
  });
});
