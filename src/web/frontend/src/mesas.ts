// O mapa de mesas (#518): as pessoas, em que mesa está cada uma e onde isso se guarda. Os nomes vivem só aqui, neste browser: nada deste ficheiro
// fala com o servidor (`Mesas.test.tsx` e `e2e/mesas.spec.ts` conferem-no). Ver docs/MESAS.md.
import { limparTexto } from "./quadro";

export const MAX_PESSOAS = 500;
export const MAX_MESAS = 80;
export const MAX_LUGARES = 50;
export const MAX_NOME = 60;
export const MAX_TITULO = 60;
const FORMATO = "gerador-rifas-mesas";
const VERSAO = 1;

export interface Pessoa {
  readonly id: number;
  readonly nome: string;
  /** 0: sem mesa. Uma mesa acima de `mesas` também conta como sem mesa (`mesaDe`): baixar o número de mesas não perde nada. */
  readonly mesa: number;
}

export interface Mapa {
  readonly titulo: string;
  readonly mesas: number;
  readonly lugares: number;
  readonly pessoas: readonly Pessoa[];
}

export const NOVO: Mapa = { titulo: "", mesas: 5, lugares: 8, pessoas: [] };

export const vazio = (m: Mapa): boolean => !m.titulo && !m.pessoas.length;
export const mesaDe = (m: Mapa, p: Pessoa): number => (p.mesa <= m.mesas ? p.mesa : 0);
export const faltamLugares = (m: Mapa): number => Math.max(0, m.pessoas.length - m.mesas * m.lugares);

/** As pessoas por mesa, pela ordem da lista: `[0]` são as sem mesa. */
export function porMesa(m: Mapa): Pessoa[][] {
  const grupos: Pessoa[][] = Array.from({ length: m.mesas + 1 }, () => []);
  for (const p of m.pessoas) grupos[mesaDe(m, p)]?.push(p);
  return grupos;
}

/** Os nomes do texto colado, um por linha, sem linhas vazias nem carateres invisíveis. Nomes iguais são pessoas diferentes. */
export const lerNomes = (texto: string): string[] =>
  texto
    .split(/\r\n|\r|\n/)
    .map((l) => limparTexto(l.replace(/\s+/g, " ").trim(), MAX_NOME).trim())
    .filter(Boolean);

/** Junta pessoas ao fim da lista, sem mesa. `fora`: quantas não couberam no limite. */
export function juntar(m: Mapa, nomes: readonly string[]): { mapa: Mapa; fora: number } {
  const cabem = nomes.slice(0, MAX_PESSOAS - m.pessoas.length);
  let id = m.pessoas.reduce((maior, p) => Math.max(maior, p.id), 0);
  const novas = cabem.map((nome) => ({ id: ++id, nome, mesa: 0 }));
  return {
    mapa: novas.length ? { ...m, pessoas: [...m.pessoas, ...novas] } : m,
    fora: nomes.length - novas.length,
  };
}

export function mover(m: Mapa, id: number, mesa: number): Mapa {
  if (mesa < 0 || mesa > m.mesas || !m.pessoas.some((p) => p.id === id && p.mesa !== mesa)) return m;
  return { ...m, pessoas: m.pessoas.map((p) => (p.id === id ? { ...p, mesa } : p)) };
}

export const tirar = (m: Mapa, id: number): Mapa => ({
  ...m,
  pessoas: m.pessoas.filter((p) => p.id !== id),
});

/** Senta quem está sem mesa, pela ordem da lista, na primeira mesa com lugar (quem vem junto na lista fica junto). Não mexe em quem já tem mesa. */
export function sentar(m: Mapa): Mapa {
  const ocupacao = porMesa(m).map((g) => g.length);
  let mesa = 1;
  let mudou = false;
  const pessoas = m.pessoas.map((p) => {
    if (mesaDe(m, p)) return p;
    while (mesa <= m.mesas && (ocupacao[mesa] as number) >= m.lugares) mesa++;
    if (mesa > m.mesas) return p;
    ocupacao[mesa] = (ocupacao[mesa] as number) + 1;
    mudou = true;
    return { ...p, mesa };
  });
  return mudou ? { ...m, pessoas } : m;
}

export const levantarTodos = (m: Mapa): Mapa =>
  m.pessoas.some((p) => p.mesa) ? { ...m, pessoas: m.pessoas.map((p) => ({ ...p, mesa: 0 })) } : m;

/** O número de um campo; null se não é um inteiro de 1 a `max` (p. ex. enquanto se escreve). */
export function lerNumero(texto: string, max: number): number | null {
  if (!/^\s*\d{1,3}\s*$/.test(texto)) return null;
  const n = Number(texto);
  return n >= 1 && n <= max ? n : null;
}

// ------------------------------------------------------------------ guardado neste browser

export const CHAVE_MESAS = "rifas.mesas";

export function paraTexto({ titulo, mesas, lugares, pessoas }: Mapa): string {
  const lista = pessoas.map((p) => [p.nome, p.mesa]);
  return JSON.stringify({ formato: FORMATO, versao: VERSAO, titulo, mesas, lugares, pessoas: lista });
}

const inteiro = (v: unknown, min: number, max: number): v is number =>
  Number.isInteger(v) && (v as number) >= min && (v as number) <= max;
const textoAte = (v: unknown, max: number): v is string =>
  typeof v === "string" && Array.from(v).length <= max;

/** Lê o que `paraTexto` escreveu; lança se não se consegue (nunca se lê só uma parte). */
export function deTexto(texto: string): Mapa {
  const d = JSON.parse(texto) as Record<string, unknown> | null;
  if (d?.formato !== FORMATO || d.versao !== VERSAO) throw new Error("não é um mapa desta versão");
  const { titulo, mesas, lugares, pessoas } = d;
  if (!textoAte(titulo, MAX_TITULO) || !inteiro(mesas, 1, MAX_MESAS) || !inteiro(lugares, 1, MAX_LUGARES))
    throw new Error("título ou números");
  if (!Array.isArray(pessoas) || pessoas.length > MAX_PESSOAS) throw new Error("pessoas a mais");
  return {
    titulo: limparTexto(titulo, MAX_TITULO),
    mesas,
    lugares,
    pessoas: pessoas.map((par: unknown, i) => {
      const [nome, mesa] = Array.isArray(par) ? par : [];
      if (!textoAte(nome, MAX_NOME) || !inteiro(mesa, 0, MAX_MESAS)) throw new Error("pessoa");
      return { id: i + 1, nome: limparTexto(nome, MAX_NOME), mesa };
    }),
  };
}

/** O texto guardado: null se não há nada, undefined se o browser não deixa ler. */
export function lerGuardado(): string | null | undefined {
  try {
    return localStorage.getItem(CHAVE_MESAS);
  } catch {
    return undefined;
  }
}

/** Guarda (ou, com null, apaga). false se o browser não deixou. */
export function guardar(texto: string | null): boolean {
  try {
    if (texto === null) localStorage.removeItem(CHAVE_MESAS);
    else localStorage.setItem(CHAVE_MESAS, texto);
    return true;
  } catch {
    return false;
  }
}
