// O quadro de números livres e ocupados (#502): os dados, a leitura do que está guardado ou vem num ficheiro, e onde se guarda. Os nomes de
// quem comprou vivem só aqui: nada deste ficheiro fala com o servidor (`Quadro.test.tsx` e `e2e/quadro.spec.ts` conferem-no). Ver docs/QUADRO.md.

export const MAX_QUADRO = 1000; // números num quadro
export const MAX_NUMERO = 999_999;
export const MAX_NOME = 60;
export const MAX_TITULO = 60;
export const MAX_FICHEIRO_MB = 1; // um quadro cheio, com os nomes todos no máximo, não chega a metade
const FORMATO = "gerador-rifas-quadro";
const VERSAO = 1;

/** Nunca se altera: cada mudança faz um quadro novo (é o que o «Desfazer» guarda). */
export interface Quadro {
  readonly titulo: string;
  readonly de: number;
  readonly ate: number;
  /** número ocupado -> nome de quem ficou com ele («» se não se escreveu) */
  readonly ocupados: ReadonlyMap<number, string>;
}

export const NOVO: Quadro = { titulo: "", de: 1, ate: 100, ocupados: new Map() };

/** O ficheiro (ou o que está guardado) não é um quadro, está estragado ou vem de uma versão que esta ainda não conhece. */
export class ErroQuadro extends Error {}

// carateres de controlo e os que trocam a ordem do texto no ecrã: um nome é só texto, numa linha
const INVISIVEIS = /[\p{Cc}\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069]+/gu;
/** O texto sem quebras de linha nem carateres invisíveis, até `max` carateres. */
export const limparTexto = (texto: string, max: number): string =>
  Array.from(texto.replace(INVISIVEIS, " ")).slice(0, max).join("");

export const intervaloServe = (de: number, ate: number): boolean =>
  Number.isInteger(de) &&
  Number.isInteger(ate) &&
  de >= 0 &&
  de <= ate &&
  ate <= MAX_NUMERO &&
  ate - de < MAX_QUADRO;

export const todosOsNumeros = ({ de, ate }: Quadro): number[] =>
  Array.from({ length: ate - de + 1 }, (_, i) => de + i);

/** Os números ocupados, por ordem. */
export const numerosOcupados = (q: Quadro): number[] => [...q.ocupados.keys()].sort((a, b) => a - b);

export const vazio = (q: Quadro): boolean => q.ocupados.size === 0 && !q.titulo;

/** O quadro com `n` ocupado por `nome`, ou livre se `nome` for null. Um número que não é do quadro não muda nada. */
export function comNumero(q: Quadro, n: number, nome: string | null): Quadro {
  if (n < q.de || n > q.ate) return q;
  const ocupados = new Map(q.ocupados);
  if (nome === null) ocupados.delete(n);
  else ocupados.set(n, limparTexto(nome, MAX_NOME));
  return { ...q, ocupados };
}

/** O quadro de `de` a `ate`, sem os números ocupados que ficam de fora. */
export function comIntervalo(q: Quadro, de: number, ate: number): Quadro {
  return { ...q, de, ate, ocupados: new Map([...q.ocupados].filter(([n]) => n >= de && n <= ate)) };
}

export function paraTexto(q: Quadro): string {
  const ocupados = numerosOcupados(q).map((n) => [n, q.ocupados.get(n) ?? ""]);
  return JSON.stringify({
    formato: FORMATO,
    versao: VERSAO,
    titulo: q.titulo,
    de: q.de,
    ate: q.ate,
    ocupados,
  });
}

const textoAte = (v: unknown, max: number): v is string =>
  typeof v === "string" && Array.from(v).length <= max;

/** Lê o que `paraTexto` escreveu. O ficheiro pode vir de qualquer lado: confere-se tudo e, na dúvida, `ErroQuadro` (nunca se lê só uma parte). */
export function deTexto(texto: string): Quadro {
  let d: Record<string, unknown> | null;
  try {
    d = JSON.parse(texto.replace(/^\ufeff/, ""));
  } catch {
    throw new ErroQuadro("não é JSON");
  }
  if (typeof d !== "object" || d === null || d.formato !== FORMATO || d.versao !== VERSAO)
    throw new ErroQuadro("não é um quadro desta versão");
  const { titulo, ocupados } = d;
  const [de, ate] = [d.de as number, d.ate as number];
  if (!textoAte(titulo, MAX_TITULO) || !intervaloServe(de, ate)) throw new ErroQuadro("título ou intervalo");
  if (!Array.isArray(ocupados) || ocupados.length > MAX_QUADRO) throw new ErroQuadro("números a mais");
  const mapa = new Map<number, string>();
  for (const par of ocupados) {
    if (!Array.isArray(par) || par.length !== 2) throw new ErroQuadro("número");
    const [n, nome] = par as [number, unknown];
    if (!Number.isInteger(n) || n < de || n > ate || mapa.has(n) || !textoAte(nome, MAX_NOME))
      throw new ErroQuadro("número");
    mapa.set(n, limparTexto(nome, MAX_NOME));
  }
  return { titulo: limparTexto(titulo, MAX_TITULO), de, ate, ocupados: mapa };
}

// ------------------------------------------------------------------ guardado neste browser
// `localStorage` e não IndexedDB (`guardados.ts`): um quadro cheio tem poucas dezenas de KB, grava-se antes de a página fechar e, por ser
// imediato, cada mudança parte sempre do que está guardado, mesmo com dois separadores abertos.

export const CHAVE_QUADRO = "rifas.quadro";

/** O texto guardado: null se não há nada, undefined se o browser não deixa ler (cookies e dados bloqueados). */
export function lerGuardado(): string | null | undefined {
  try {
    return localStorage.getItem(CHAVE_QUADRO);
  } catch {
    return undefined;
  }
}

/** Guarda (ou, com null, apaga). false se o browser não deixou: sem espaço, janela privada ou dados bloqueados. */
export function guardar(texto: string | null): boolean {
  try {
    if (texto === null) localStorage.removeItem(CHAVE_QUADRO);
    else localStorage.setItem(CHAVE_QUADRO, texto);
    return true;
  } catch {
    return false;
  }
}

// ------------------------------------------------------------------ a lista em CSV

/** Uma folha de cálculo executa o que começa por = + - @ (como `controlo._sem_formulas`): um nome nunca pode ser uma fórmula. */
const semFormulas = (texto: string): string => (/^\s*[=+\-@]/.test(texto) ? `'${texto}` : texto);
const celula = (texto: string): string =>
  /[";\r\n]/.test(texto) ? `"${texto.replaceAll('"', '""')}"` : texto;

/**
 * A lista de bilhetes no formato da do gerador (`controlo.csv_da_lista`): todos os números, com o nome nos ocupados. Um ocupado sem nome leva
 * `semNome`: em branco, o sorteio tomava-o por um bilhete por vender.
 */
export function paraCsv(q: Quadro, cabecalho: string, semNome: string): string {
  const linhas = todosOsNumeros(q).map((n) => {
    const nome = q.ocupados.get(n);
    return `;${n};${nome === undefined ? "" : celula(semFormulas(nome.trim() || semNome))};;`;
  });
  return `\ufeff${[cabecalho, ...linhas, ""].join("\r\n")}`;
}
