// O bingo (#513): os cartões que o servidor imprime, refeitos no browser a partir do código (o mesmo algoritmo de `src/core/bingo.py`, com os mesmos
// casos em `bingo.casos.json`), para conferir quem ganhou; e o jogo que está a decorrer, guardado neste browser. Ver docs/BINGO.md.
import type { PedidoBingo } from "./api";
import { abaixoDe, codificador, sha256, sortear } from "./sorteador";

export type Tipo = PedidoBingo["tipo"];
/** Uma casa: o número (ou a posição da palavra na lista, a contar de 1); null = livre ou vazia. */
export type Cartao = (number | null)[][];

export const MAX_CARTOES = 600;
export const MAX_PALAVRAS = 100;
export const MAX_LISTA = 6000;
export const MAX_EVENTO = 60;
export const ALFABETO = "23456789ABCDEFGHJKMNPQRSTVWXYZ";

/** As palavras, uma por linha, sem repetidas (maiúsculas e minúsculas contam como a mesma). */
export function lerPalavras(texto: string): string[] {
  const vistas = new Map<string, string>();
  for (const linha of texto
    .normalize("NFC")
    .replaceAll("\ufeff", "")
    .split(/\r\n|\r|\n/)) {
    const palavra = linha.trim().replace(/\s+/g, " ");
    const chave = palavra.toLowerCase().normalize("NFC");
    if (palavra && !vistas.has(chave)) vistas.set(chave, palavra);
  }
  return [...vistas.values()];
}

/** Quantos números (ou palavras) tem cada cartão. */
export const casas = (tipo: Tipo, tamanho: number): number =>
  tipo === "75" ? 24 : tipo === "90" ? 15 : tamanho * tamanho - (tamanho % 2);

/** Quantos cartões diferentes se conseguem fazer, até ao limite de uma encomenda. */
export function maximo(tipo: Tipo, tamanho: number, nPalavras: number): number {
  if (tipo !== "palavras") return MAX_CARTOES;
  const k = casas(tipo, tamanho);
  if (nPalavras < k) return 0;
  let c = 1; // combinações de `nPalavras`, `k` a `k`: sempre a crescer até à metade mais curta, por isso pára-se no limite
  for (let i = 1; i <= Math.min(k, nPalavras - k) && c < MAX_CARTOES; i++) c = (c * (nPalavras - i + 1)) / i;
  return Math.min(MAX_CARTOES, c);
}

// ------------------------------------------------------------------ o código
function conferencia(tipo: Tipo, tamanho: number, palavras: string[], semente: string): string {
  const resto = tipo === "palavras" ? `:${tamanho}:${palavras.join("\n")}` : "";
  const h = sha256(codificador.encode(`bingo:${tipo}:${semente}${resto}`));
  const x = new DataView(h.buffer).getUint32(0) % ALFABETO.length ** 2;
  return `${ALFABETO[Math.floor(x / ALFABETO.length)]}${ALFABETO[x % ALFABETO.length]}`;
}

export function codigoDe(tipo: Tipo, tamanho: number, palavras: string[], semente: string): string {
  const c = semente + conferencia(tipo, tamanho, palavras, semente);
  return `${c.slice(0, 4)}-${c.slice(4)}`;
}

/** 6 sinais ao acaso, sem favorecer nenhum (os bytes a mais deitam-se fora). */
export function novaSemente(): string {
  let s = "";
  while (s.length < 6)
    for (const b of crypto.getRandomValues(new Uint8Array(12)))
      if (b < 240 && s.length < 6) s += ALFABETO[b % ALFABETO.length];
  return s;
}

/** Os 6 sinais que fazem os cartões, ou null se o código não é deste tipo, tamanho e palavras. */
export function sementeDe(tipo: Tipo, tamanho: number, palavras: string[], codigo: string): string | null {
  const c = codigo.replace(/[\s-]/g, "").toUpperCase();
  if (c.length !== 8 || [...c].some((x) => !ALFABETO.includes(x))) return null;
  const semente = c.slice(0, 6);
  return c.slice(6) === conferencia(tipo, tamanho, palavras, semente) ? semente : null;
}

// ------------------------------------------------------------------ os cartões
const de = (a: number, ate: number): number[] => Array.from({ length: ate - a + 1 }, (_, i) => a + i);
const COLUNAS_90 = [de(1, 9), ...de(1, 7).map((d) => de(d * 10, d * 10 + 9)), de(80, 90)];

/** As maneiras de escolher `k` de 0..n-1, pela ordem do `itertools.combinations` do Python. */
function combinacoes(n: number, k: number, a = 0): number[][] {
  if (k === 0) return [[]];
  const saida: number[][] = [];
  for (let i = a; i <= n - k; i++)
    for (const resto of combinacoes(n, k - 1, i + 1)) saida.push([i, ...resto]);
  return saida;
}
const LINHAS_90 = combinacoes(9, 5);

/** Os cartões pela ordem do seu número, sem fim. Nunca pedir mais do que `maximo`: não há mais e ficava à procura para sempre. */
export function* cartoes(tipo: Tipo, tamanho: number, nPalavras: number, semente: string): Generator<Cartao> {
  const base = codificador.encode(`bingo:${tipo}:${semente}`);
  let contador = 0;
  const tirar = (possiveis: number[], quantos: number): number[] => {
    const p = [...possiveis];
    for (let i = 0; i < quantos; i++) {
      const r = abaixoDe(p.length - i, base, contador++);
      const a = p[i] as number;
      p[i] = p[i + r] as number;
      p[i + r] = a;
    }
    return p.slice(0, quantos);
  };

  const um = (): Cartao => {
    if (tipo === "90") {
      let linhas: number[][];
      do {
        linhas = de(1, 3).map(() => LINHAS_90[abaixoDe(LINHAS_90.length, base, contador++)] as number[]);
      } while (new Set(linhas.flat()).size < 9);
      const grelha: Cartao = de(1, 3).map(() => Array(9).fill(null));
      for (const [c, possiveis] of COLUNAS_90.entries()) {
        const onde = [0, 1, 2].filter((i) => linhas[i]?.includes(c));
        const numeros = tirar(possiveis, onde.length).sort((a, b) => a - b);
        for (const [j, i] of onde.entries()) (grelha[i] as (number | null)[])[c] = numeros[j] as number;
      }
      return grelha;
    }
    if (tipo === "75") {
      const colunas: (number | null)[][] = de(0, 4).map((c) =>
        tirar(de(15 * c + 1, 15 * c + 15), c === 2 ? 4 : 5),
      );
      colunas[2]?.splice(2, 0, null);
      return de(0, 4).map((i) => colunas.map((coluna) => coluna[i] as number | null));
    }
    const valores: (number | null)[] = tirar(de(1, nPalavras), casas(tipo, tamanho));
    if (tamanho % 2) valores.splice(valores.length / 2, 0, null);
    return de(0, tamanho - 1).map((i) => valores.slice(i * tamanho, (i + 1) * tamanho));
  };

  const vistos = new Set<string>();
  while (true) {
    const cartao = um();
    const numeros = cartao
      .flat()
      .filter((n) => n !== null)
      .sort((a, b) => a - b)
      .join();
    if (vistos.has(numeros)) continue;
    vistos.add(numeros);
    yield cartao;
  }
}

/** O cartão n.º `n`, ou null se não existe. */
export function cartaoNumero(
  tipo: Tipo,
  tamanho: number,
  nPalavras: number,
  semente: string,
  n: number,
): Cartao | null {
  if (!Number.isInteger(n) || n < 1 || n > maximo(tipo, tamanho, nPalavras)) return null;
  let i = 0;
  for (const c of cartoes(tipo, tamanho, nPalavras, semente)) if (++i === n) return c;
  return null;
}

/** Quantas linhas estão completas (nos de 5 × 5 e de palavras contam também as colunas e as duas diagonais) e quantos números ainda faltam. */
export function conferir(tipo: Tipo, cartao: Cartao, saidos: ReadonlySet<number>) {
  const linhas = [...cartao];
  if (tipo !== "90") {
    const lado = de(0, cartao.length - 1);
    linhas.push(...lado.map((c) => cartao.map((l) => l[c] as number | null)));
    linhas.push(lado.map((i) => cartao[i]?.[i] as number | null));
    linhas.push(lado.map((i) => cartao[i]?.[lado.length - 1 - i] as number | null));
  }
  const falta = (l: (number | null)[]) => l.filter((n) => n !== null && !saidos.has(n)).length;
  return { linhas: linhas.filter((l) => falta(l) === 0).length, faltam: falta(cartao.flat()) };
}

// ------------------------------------------------------------------ o jogo guardado neste browser
/** A ordem por que tudo sai está toda na semente (`sortear`, o do sorteio verificável): basta saber quantos já saíram. */
export interface Jogo {
  semente: string;
  saidos: number;
}
export interface Estado {
  pedido: Omit<PedidoBingo, "quantos"> & { quantos: string };
  jogo: Jogo | null;
  voz: boolean;
}

export const totalDoJogo = (p: Estado["pedido"]): number =>
  p.tipo === "palavras" ? Math.min(MAX_PALAVRAS, lerPalavras(p.palavras).length) : Number(p.tipo);

/** O que já saiu, pela ordem. */
export const jaSairam = (jogo: Jogo | null, total: number): number[] =>
  (jogo && sortear(1, total, total, jogo.semente)?.slice(0, jogo.saidos)) ?? [];

export function novoEstado(): Estado {
  const pedido = { tipo: "75", palavras: "", tamanho: 5, quantos: "30", por_folha: 2, evento: "" } as const;
  return { pedido: { ...pedido, codigo: codigoDe("75", 5, [], novaSemente()) }, jogo: null, voz: true };
}

const hex = (bytes: Uint8Array) => Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
export function tirarMais(e: Estado): Estado {
  const jogo = e.jogo ?? { semente: hex(crypto.getRandomValues(new Uint8Array(16))), saidos: 0 };
  return { ...e, jogo: { ...jogo, saidos: Math.min(totalDoJogo(e.pedido), jogo.saidos + 1) } };
}

export const CHAVE_BINGO = "rifas.bingo";

/** Lê o que está guardado; qualquer coisa que não sirva dá null (começa-se de novo). */
export function deTexto(texto: string | null): Estado | null {
  try {
    const e = JSON.parse(texto ?? "") as Estado;
    const { pedido: p, jogo: j } = e;
    const textos = [p.palavras, p.evento, p.codigo, p.quantos];
    if (!["75", "90", "palavras"].includes(p.tipo) || !textos.every((x) => typeof x === "string"))
      return null;
    if (![3, 4, 5].includes(p.tamanho) || ![1, 2, 4, 6].includes(p.por_folha)) return null;
    if (j && !(typeof j.semente === "string" && Number.isInteger(j.saidos))) return null;
    if (j && !(j.saidos >= 0 && j.saidos <= totalDoJogo(p))) return null;
    return { pedido: p, jogo: j ?? null, voz: e.voz !== false };
  } catch {
    return null;
  }
}

/** Guarda (ou, com null, apaga). false se o browser não deixou: sem espaço, janela privada ou dados bloqueados. */
export function guardar(e: Estado | null): boolean {
  try {
    if (e) localStorage.setItem(CHAVE_BINGO, JSON.stringify(e));
    else localStorage.removeItem(CHAVE_BINGO);
    return true;
  } catch {
    return false;
  }
}

/** undefined: o browser não deixa ler. */
export function lerGuardado(): Estado | null | undefined {
  try {
    return deTexto(localStorage.getItem(CHAVE_BINGO));
  } catch {
    return undefined;
  }
}
