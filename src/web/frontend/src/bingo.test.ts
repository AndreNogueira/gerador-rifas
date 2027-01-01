import { afterEach, describe, expect, it, vi } from "vitest";
import {
  type Cartao,
  cartaoNumero,
  codigoDe,
  conferir,
  deTexto,
  jaSairam,
  lerPalavras,
  maximo,
  novaSemente,
  novoEstado,
  sementeDe,
  type Tipo,
  tirarMais,
} from "./bingo";
import casos from "./bingo.casos.json";

afterEach(() => vi.restoreAllMocks());

describe("os mesmos cartões que o servidor imprime (#513)", () => {
  it.each(casos.map((c) => [`${c.tipo} ${c.tamanho}`, c] as const))("%s", (_, c) => {
    const tipo = c.tipo as Tipo;
    const palavras = lerPalavras(c.lista);
    expect(palavras).toEqual(c.palavras);
    expect(codigoDe(tipo, c.tamanho, palavras, c.semente)).toBe(c.codigo);
    expect(sementeDe(tipo, c.tamanho, palavras, ` ${c.codigo.toLowerCase()} `)).toBe(c.semente);
    expect(maximo(tipo, c.tamanho, palavras.length)).toBe(c.maximo);
    for (const [n, cartao] of Object.entries(c.cartoes))
      expect(cartaoNumero(tipo, c.tamanho, palavras.length, c.semente, Number(n)), n).toEqual(cartao);
    expect(cartaoNumero(tipo, c.tamanho, palavras.length, c.semente, c.maximo + 1)).toBeNull();
  });
});

it("o código de outro tipo, de outras palavras ou mal copiado não serve", () => {
  const codigo = codigoDe("palavras", 3, ["a", "b"], "ABCDEF");
  expect(sementeDe("palavras", 3, ["a", "b"], codigo)).toBe("ABCDEF");
  expect(sementeDe("palavras", 4, ["a", "b"], codigo)).toBeNull();
  expect(sementeDe("palavras", 3, ["a", "c"], codigo)).toBeNull();
  expect(sementeDe("75", 3, ["a", "b"], codigo)).toBeNull();
  expect(sementeDe("75", 5, [], "")).toBeNull();
  expect(novaSemente()).toMatch(/^[2-9A-HJKMNP-TV-Z]{6}$/);
});

it("conta linhas, colunas e diagonais nos de 75, e só linhas nos de 90", () => {
  const c75 = cartaoNumero("75", 5, 0, "ABCDEF", 1) as Cartao;
  const linha = (i: number) => new Set(c75[i]?.filter((n) => n !== null));
  expect(conferir("75", c75, new Set())).toEqual({ linhas: 0, faltam: 24 });
  expect(conferir("75", c75, linha(2))).toEqual({ linhas: 1, faltam: 20 }); // a do meio tem a casa livre
  expect(conferir("75", c75, new Set([0, 1, 2, 3, 4].map((i) => c75[i]?.[i] as number)))).toMatchObject({
    linhas: 1,
  });
  expect(conferir("75", c75, new Set(c75.flat() as number[]))).toEqual({ linhas: 12, faltam: 0 });
  const c90 = cartaoNumero("90", 5, 0, "ABCDEF", 1) as Cartao;
  expect(conferir("90", c90, new Set(c90[0]?.filter((n) => n !== null)))).toEqual({ linhas: 1, faltam: 10 });
});

describe("o jogo", () => {
  it("tira todos uma só vez e não passa do fim", () => {
    let e = { ...novoEstado(), pedido: { ...novoEstado().pedido, tipo: "90" as const } };
    for (let i = 0; i < 95; i++) e = tirarMais(e) as typeof e;
    const todos = jaSairam(e.jogo, 90);
    expect(todos).toHaveLength(90);
    expect(new Set(todos).size).toBe(90);
    expect(jaSairam({ ...(e.jogo as { semente: string }), saidos: 12 }, 90)).toEqual(todos.slice(0, 12)); // o que se guarda chega para refazer tudo
  });

  it("volta do que está guardado, e o que está estragado deita-se fora", () => {
    const e = tirarMais(novoEstado());
    expect(deTexto(JSON.stringify(e))).toEqual(e);
    for (const mau of [
      null,
      "",
      "{}",
      "[]",
      "null",
      JSON.stringify({ ...e, jogo: { semente: "x", saidos: 76 } }),
    ])
      expect(deTexto(mau)).toBeNull();
  });
});
