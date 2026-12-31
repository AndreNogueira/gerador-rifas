import { createHash, randomBytes } from "node:crypto";
import { describe, expect, it } from "vitest";
import { lerPasso } from "./passo";
import {
  contados,
  type Intervalo,
  lerExcluir,
  MAX_NUMEROS,
  MAX_PREMIOS,
  sha256,
  sortear,
  sortearPremios,
} from "./sorteador";

const hex = (b: Uint8Array) => Buffer.from(b).toString("hex");

describe("sha256 em TypeScript", () => {
  it("dá os resultados conhecidos", () => {
    expect(hex(sha256(new Uint8Array()))).toBe(
      "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    );
    expect(hex(sha256(new TextEncoder().encode("abc")))).toBe(
      "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
    );
  });

  it("é igual ao do Node para entradas de 0 a 300 bytes (as fronteiras dos blocos de 64) e para texto com acentos", () => {
    for (let n = 0; n <= 300; n++) {
      const dados = new Uint8Array(randomBytes(n));
      expect(hex(sha256(dados))).toBe(createHash("sha256").update(dados).digest("hex"));
    }
    const texto = new TextEncoder().encode("açúcar ∑ 日本:0:0");
    expect(hex(sha256(texto))).toBe(createHash("sha256").update(texto).digest("hex"));
  });
});

// os mesmos vetores de tests/test_sorteio.py (a referência em Python)
const VETORES: [[number, number, number, string, Intervalo[]], number[]][] = [
  [
    [1, 100, 3, "semente-um", []],
    [29, 38, 74],
  ],
  [
    [1, 1000, 5, "drand:5000000:abcdef", []],
    [401, 161, 907, 932, 644],
  ],
  [
    [0, 9, 10, "todos", []],
    [5, 3, 9, 6, 1, 8, 2, 4, 0, 7],
  ],
  [
    [
      1,
      500,
      4,
      "Lotaria 2026-12-24 12 34 45",
      [
        [13, 13],
        [100, 110],
      ],
    ],
    [495, 382, 7, 329],
  ],
  [
    [100, 199, 2, "açúcar ∑ 日本", []],
    [109, 170],
  ],
  [[1, 7, 1, "x", [[1, 6]]], [7]],
];

describe("sortear", () => {
  it.each(VETORES)("dá o mesmo que a referência em Python: %j", (args, esperado) => {
    expect(sortear(...args)).toEqual(esperado);
  });

  it("a semente sem espaços nas pontas é a mesma; sem repetições; sortear todos é uma permutação", () => {
    expect(sortear(1, 1000, 5, "  abc \n")).toEqual(sortear(1, 1000, 5, "abc"));
    const r = sortear(1, 50, 20, "a", [[10, 20]]) as number[];
    expect(new Set(r).size).toBe(20);
    expect(r.every((n) => n >= 1 && n <= 50 && !(n >= 10 && n <= 20))).toBe(true);
    expect([...(sortear(5, 14, 10, "todos") as number[])].sort((a, b) => a - b)).toEqual([
      5, 6, 7, 8, 9, 10, 11, 12, 13, 14,
    ]);
    expect(sortear(1, 1000, 10, "s")?.slice(0, 3)).toEqual(sortear(1, 1000, 3, "s"));
  });

  it("recusa o que não serve", () => {
    for (const a of [
      [5, 1, 1, "s"],
      [1, 10, 0, "s"],
      [1, 10, 11, "s"],
      [1, 10, 1, ""],
      [1, 10, 1, "  "],
      [1, 10, 1, "x".repeat(201)],
      [1, MAX_NUMEROS + 1, 1, "s"],
      [1, 500, 101, "s"],
      [1.5, 10, 1, "s"],
    ] as [number, number, number, string][])
      expect(sortear(...a), JSON.stringify(a)).toBeNull();
    expect(sortear(1, 10, 1, "s", [[1, 10]])).toBeNull();
  });

  it("um milhão de números sorteia-se depressa", () => {
    const t0 = performance.now();
    expect(sortear(1, 1_000_000, 100, "grande")).toHaveLength(100);
    expect(performance.now() - t0).toBeLessThan(5000);
  });
});

// os mesmos vetores de tests/test_sorteio.py::VETORES_PREMIOS
const VETORES_PREMIOS: [[number, number, string[], Intervalo[]?], number[]][] = [
  [
    [1, 100, ["a", "b", "c"]],
    [13, 81, 67],
  ],
  [
    [1, 1000, ["drand:5000000:abcdef", "drand:5000001:ghijkl"]],
    [401, 327],
  ],
  [
    [
      1,
      500,
      ["Lotaria 2026-12-24 12 34 45", "Lotaria 2026-12-31 20 10 05"],
      [
        [13, 13],
        [100, 110],
      ],
    ],
    [495, 249],
  ],
  [[1, 7, ["x"]], [2]],
  [
    [1, 3, ["a", "b", "c"]],
    [1, 2, 3],
  ],
];

describe("sortearPremios", () => {
  it.each(VETORES_PREMIOS)("dá o mesmo que a referência em Python: %j", (args, esperado) => {
    expect(sortearPremios(args[0], args[1], args[2], args[3] ?? [])).toEqual(esperado);
  });

  it("o 1.º prémio sorteia-se exatamente como um sortear(..., 1, semente1, excluir) comum", () => {
    expect(sortearPremios(1, 100, ["a"])).toEqual([(sortear(1, 100, 1, "a") as number[])[0]]);
  });

  it("nunca repete um número entre prémios", () => {
    const r = sortearPremios(
      1,
      10,
      Array.from({ length: 10 }, (_, i) => `s${i}`),
    ) as number[];
    expect(new Set(r).size).toBe(10);
    expect([...r].sort((a, b) => a - b)).toEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
  });

  it("o 2.º prémio exclui o 1.º", () => {
    const r = sortearPremios(1, 100, ["a", "b"]) as number[];
    expect(r[1]).toBe((sortear(1, 100, 1, "b", [[r[0] as number, r[0] as number]]) as number[])[0]);
  });

  it("recusa o que não serve", () => {
    expect(sortearPremios(1, 10, [])).toBeNull();
    expect(sortearPremios(1, 10, Array(MAX_PREMIOS + 1).fill("s"))).toBeNull();
    expect(sortearPremios(1, 1, ["a", "b"])).toBeNull();
    expect(sortearPremios(1, 10, ["s", ""])).toBeNull();
    expect(sortearPremios(1, 10, ["s", "x".repeat(201)])).toBeNull();
  });
});

describe("só entre os números de uma lista (#500)", () => {
  const LISTA = [3, 14, 15, 92, 65, 35, 89, 79];
  const IMPARES = Array.from({ length: 2500 }, (_, i) => i * 2 + 1);
  const todos = (de: number, ate: number) => Array.from({ length: ate - de + 1 }, (_, i) => de + i);

  it("os vetores são os de tests/test_sorteio_lista.py", () => {
    expect(sortear(1, 100, 3, "semente-um", [], LISTA)).toEqual([65, 14, 79]);
    const saltos: Intervalo[] = [
      [13, 13],
      [100, 2000],
    ];
    expect(sortear(1, 5000, 5, "drand:5000000:abcdef", saltos, IMPARES)).toEqual([
      3723, 3879, 2497, 3901, 3477,
    ]);
    expect(sortearPremios(1, 100, ["a", "b", "c"], [], LISTA)).toEqual([3, 14, 35]);
  });

  it("com todos os números na lista, o sorteio é o de sempre", () => {
    for (const [args, esperado] of VETORES) {
      const lista = [...todos(args[0] - 5, args[1] + 5).reverse(), args[0]];
      expect(sortear(args[0], args[1], args[2], args[3], args[4] ?? [], lista)).toEqual(esperado);
    }
    for (const [args, esperado] of VETORES_PREMIOS)
      expect(sortearPremios(args[0], args[1], args[2], args[3] ?? [], todos(args[0], args[1]))).toEqual(
        esperado,
      );
  });

  it("uma lista vazia ou curta demais não serve: nunca passam a entrar todos", () => {
    expect(sortear(1, 100, 1, "s", [], [])).toBeNull();
    expect(sortear(1, 100, 1, "s", [], [500])).toBeNull();
    expect(sortear(1, 100, 4, "s", [], [1, 2, 3])).toBeNull();
    expect(sortearPremios(1, 100, ["a", "b"], [], [7])).toBeNull();
  });
});

describe("lerExcluir", () => {
  it("lê números e intervalos e recusa o resto", () => {
    expect(lerExcluir("")).toEqual([]);
    expect(lerExcluir("13, 100-110 , 666 ,7 - 9")).toEqual([
      [13, 13],
      [100, 110],
      [666, 666],
      [7, 9],
    ]);
    for (const mau of ["a", "5-3", "1-2-3", "-5", "1e3"]) expect(lerExcluir(mau), mau).toBeNull();
    expect(lerExcluir(Array.from({ length: 51 }, (_, i) => i).join(","))).toBeNull();
  });
});

describe("uma rifa numerada de N em N (#503)", () => {
  it("o sorteio só tem os números que existem; o mesmo vetor de tests/test_passo_e_sufixo.py", () => {
    const entram = contados(1, 1000, 2);
    expect(entram).toHaveLength(500);
    expect(sortear(1, 1000, 5, "semente-um", [[13, 13]], entram)).toEqual([663, 443, 191, 207, 309]);
    expect(sortear(1, 10, 6, "a", [], contados(1, 10, 2))).toBeNull(); // só há 5
    expect(contados(5, 6, 1000)).toEqual([5]);
  });

  it("de 1 em 1 entram todos, como sempre, e um intervalo que não serve recusa-o o `sortear`", () => {
    for (const [de, ate, passo] of [
      [1, 100, 1],
      [10, 1, 2],
      [Number.NaN, 5, 2],
      [1, Number.NaN, 2],
      [0.5, 9, 2],
      [1, 1e15, 2],
    ] as const)
      expect(contados(de, ate, passo)).toBeUndefined();
  });

  it("lê o passo como o gerador", () => {
    expect(["", " ", "1", " 2 ", "1000"].map(lerPasso)).toEqual([1, 1, 1, 2, 1000]);
    expect(["0", "-2", "1001", "1.5", "1e2", "x", "2 3"].map(lerPasso)).toEqual(Array(7).fill(null));
  });
});
