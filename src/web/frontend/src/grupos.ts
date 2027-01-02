// Amigo secreto, equipas e pares (#519): o mesmo que `src/core/grupos.py` (a referência), no browser. Ao acaso, sem código público: no amigo
// secreto, quem tivesse o código e a lista descobria todos os pares. Os casos de `grupos.casos.json` correm nos dois lados.
import { sha256Hex } from "./sorteador";

export const MAX_AMIGO = 200;
export const MIN_EQUIPAS = 2;
export const MIN_AMIGO = 3;
const TENTATIVAS = 200;

/** Um inteiro em [0, m), ao acaso e sem enviesamento. */
export type Abaixo = (m: number) => number;

export const aoAcaso: Abaixo = (m) => {
  const limite = 2 ** 32 - (2 ** 32 % m);
  const x = new Uint32Array(1);
  do crypto.getRandomValues(x);
  while ((x[0] as number) >= limite);
  return (x[0] as number) % m;
};

/** Uma cópia de `lista` baralhada (Fisher-Yates). */
export function baralhar<T>(lista: readonly T[], abaixo: Abaixo = aoAcaso): T[] {
  const saida = [...lista];
  for (let i = 0; i < saida.length - 1; i++) {
    const j = i + abaixo(saida.length - i);
    [saida[i], saida[j]] = [saida[j] as T, saida[i] as T];
  }
  return saida;
}

/** `quantas` equipas com tamanhos que diferem no máximo em 1; null se não houver um nome para cada. */
export function equipas<T>(nomes: readonly T[], quantas: number, abaixo: Abaixo = aoAcaso): T[][] | null {
  if (!Number.isInteger(quantas) || quantas < MIN_EQUIPAS || quantas > nomes.length) return null;
  const b = baralhar(nomes, abaixo);
  return Array.from({ length: quantas }, (_, e) => b.filter((_, i) => i % quantas === e));
}

/** Pares; com um número ímpar de nomes o último grupo fica com três. null com menos de dois. */
export function pares<T>(nomes: readonly T[], abaixo: Abaixo = aoAcaso): T[][] | null {
  if (nomes.length < 2) return null;
  const b = baralhar(nomes, abaixo);
  const grupos = Array.from({ length: Math.floor(b.length / 2) }, (_, i) => b.slice(2 * i, 2 * i + 2));
  if (b.length % 2) grupos.at(-1)?.push(b.at(-1) as T);
  return grupos;
}

/** Porque não há amigo secreto: `quem` só pode oferecer a `podem` (posições na lista), que são menos. */
export interface Impossivel {
  tipo: "dar" | "receber" | "grupo";
  quem: number[];
  podem: number[];
}

/** «quem>a quem não pode calhar», por posições. */
export const regra = (quem: number, nao: number) => `${quem}>${nao}`;

const podemTodos = (n: number, proibidos: ReadonlySet<string>) =>
  Array.from({ length: n }, (_, i) =>
    Array.from({ length: n }, (_, j) => j).filter((j) => j !== i && !proibidos.has(regra(i, j))),
  );

/** Emparelhamento máximo (Kuhn): `de` (quem recebe -> quem oferece) e, se alguém ficar de fora, quem foi visto a partir dele. */
function emparelhar(ordem: readonly number[], podem: readonly number[][]) {
  const de = new Map<number, number>();
  for (const a of ordem) {
    const vistos = [a];
    const recebem = new Set<number>();
    const anterior = new Map<number, number>();
    const pilha = [a];
    let livre: number | undefined;
    while (pilha.length && livre === undefined) {
      const p = pilha.pop() as number;
      for (const r of podem[p] as number[]) {
        if (recebem.has(r)) continue;
        recebem.add(r);
        anterior.set(r, p);
        const dono = de.get(r);
        if (dono === undefined) {
          livre = r;
          break;
        }
        vistos.push(dono);
        pilha.push(dono);
      }
    }
    if (livre === undefined) return { de, preso: { vistos, recebem } };
    while (livre !== undefined) {
      const p = anterior.get(livre) as number;
      const seguinte = [...de].find(([, q]) => q === p)?.[0];
      de.set(livre, p);
      livre = seguinte;
    }
  }
  return { de, preso: null };
}

const porOrdem = (a: number, b: number) => a - b;

/** null se há pelo menos um sorteio em que ninguém calha a si próprio nem a quem não pode. */
export function impossivel(n: number, proibidos: ReadonlySet<string>): Impossivel | null {
  const podem = podemTodos(n, proibidos);
  const semDar = podem.findIndex((p) => !p.length);
  if (semDar >= 0) return { tipo: "dar", quem: [semDar], podem: [] };
  for (let j = 0; j < n; j++)
    if (!podem.some((p) => p.includes(j))) return { tipo: "receber", quem: [j], podem: [] };
  const { preso } = emparelhar(
    podem.map((_, i) => i),
    podem,
  );
  return preso
    ? { tipo: "grupo", quem: preso.vistos.sort(porOrdem), podem: [...preso.recebem].sort(porOrdem) }
    : null;
}

/** Para cada posição, a posição de quem lhe calha; ou a razão por que não há sorteio. null se são pessoas a menos ou a mais. */
export function amigoSecreto(
  n: number,
  proibidos: ReadonlySet<string> = new Set(),
  abaixo: Abaixo = aoAcaso,
): number[] | Impossivel | null {
  if (n < MIN_AMIGO || n > MAX_AMIGO) return null;
  const porque = impossivel(n, proibidos);
  if (porque) return porque;
  const todos = Array.from({ length: n }, (_, i) => i);
  for (let t = 0; t < TENTATIVAS; t++) {
    const calha = baralhar(todos, abaixo);
    if (calha.every((j, i) => i !== j && !proibidos.has(regra(i, j)))) return calha;
  }
  const podem = podemTodos(n, proibidos).map((p) => baralhar(p, abaixo));
  const { de } = emparelhar(baralhar(todos, abaixo), podem);
  const calha = new Array<number>(n).fill(0);
  for (const [r, p] of de) calha[p] = r;
  return calha;
}

// ------------------------------------------------------------------ a ligação de cada pessoa
// `?amigo#amigo=<quem oferece e a quem, em base64url>.<conferência>`. Os nomes vão no fragmento, que o browser nunca envia. O base64url não é um
// segredo: só evita que quem organiza leia o par ao copiar a ligação.

const MARCA = "#amigo=";

export const ligacaoDeAmigo = (fragmento: string): boolean => fragmento.startsWith(MARCA);

const conferencia = (dados: string) => sha256Hex(`amigo:${dados}`).slice(0, 8);

export function fragmentoDoAmigo(quem: string, aQuem: string): string {
  const bytes = new TextEncoder().encode(`${quem}\n${aQuem}`);
  const dados = btoa(Array.from(bytes, (b) => String.fromCharCode(b)).join(""))
    .replace(/\+/g, "-")
    .replace(/\//g, "_")
    .replace(/=+$/, "");
  return `${MARCA}${dados}.${conferencia(dados)}`;
}

/** Quem oferece e a quem; null se a ligação está cortada ou foi mexida. */
export function lerFragmentoDoAmigo(fragmento: string): { quem: string; aQuem: string } | null {
  const m = /^#amigo=([\w-]+)\.([0-9a-f]{8})$/.exec(fragmento);
  const [, dados = "", conf] = m ?? [];
  if (!dados || conf !== conferencia(dados)) return null;
  try {
    const binario = atob(dados.replace(/-/g, "+").replace(/_/g, "/"));
    const texto = new TextDecoder("utf-8", { fatal: true }).decode(
      Uint8Array.from(binario, (c) => c.charCodeAt(0)),
    );
    const [quem, aQuem, ...resto] = texto.split("\n");
    return quem && aQuem && !resto.length ? { quem, aQuem } : null;
  } catch {
    return null;
  }
}
