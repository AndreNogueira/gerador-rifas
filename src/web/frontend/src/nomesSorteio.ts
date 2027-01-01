// Sortear nomes (#510): o mesmo que `src/core/sorteio_nomes.py` (a referência), no browser. Cada nome vale a sua posição na lista e sorteiam-se
// posições de 1 a N com o `sortear` de sempre. Os casos de `nomesSorteio.casos.json` correm nos dois lados.
import { MAX_LIGACAO, type ProvaDaLista } from "./listaSorteio";
import { MAX_QUANTOS, MAX_SEMENTE, sha256Hex, sortear } from "./sorteador";

export const MAX_NOMES = 10_000;
const MAX_EXEMPLOS = 5;

/** Os nomes do texto, um por linha, sem linhas vazias, espaços a mais nem carateres invisíveis. O mesmo nome dá sempre os mesmos bytes (NFC). */
export const lerNomes = (texto: string): string[] =>
  texto
    .split(/\r\n|\r|\n/)
    .map((l) =>
      l
        .replace(/\p{Cs}/gu, "\ufffd") // metade de um emoji cortado
        .replace(/[\u200b\u200e\u200f\u202a-\u202e\u2060\u2066-\u2069]/g, "")
        .normalize("NFC")
        .replace(/[\p{Cc}\s]+/gu, " ")
        .replace(/^ | $/g, ""),
    )
    .filter(Boolean);

/** Dois nomes com a mesma chave são o mesmo: «ana» repete «Ana». */
const chave = (nome: string) => nome.toLowerCase();

export interface Apurados {
  /** os que entram, pela ordem da lista */
  nomes: string[];
  /** quantas linhas repetem um nome anterior, e os primeiros desses nomes */
  repetidos: number;
  exemplos: string[];
}

/** Cada nome entra uma só vez, na posição da primeira; com `todasAsVezes` entram as linhas todas. Os repetidos contam-se sempre, para avisar. */
export function apurarNomes(lidos: string[], todasAsVezes = false): Apurados {
  const vistos = new Set<string>();
  const exemplos = new Map<string, string>();
  const unicos = lidos.filter((nome) => {
    const c = chave(nome);
    if (vistos.has(c)) {
      if (!exemplos.has(c)) exemplos.set(c, nome);
      return false;
    }
    vistos.add(c);
    return true;
  });
  return {
    nomes: todasAsVezes ? lidos : unicos,
    repetidos: lidos.length - unicos.length,
    exemplos: [...exemplos.values()].slice(0, MAX_EXEMPLOS),
  };
}

export const canonicaDosNomes = (nomes: readonly string[]): string => nomes.map((n) => `${n}\n`).join("");

/** A impressão digital da lista: o SHA-256 dos nomes, um por linha. A ordem conta. */
export const impressaoDosNomes = (nomes: readonly string[]): string => sha256Hex(canonicaDosNomes(nomes));

/** As posições (de 1 a `total`) que saem, por ordem; null se os dados não servem. */
export const sortearPosicoes = (total: number, quantos: number, semente: string): number[] | null =>
  total > MAX_NOMES ? null : sortear(1, total, quantos, semente);

/** A lista sem quem já saiu, com todas as repetições desses nomes. */
export function tirarNomes(lidos: readonly string[], sairam: readonly string[]): string[] {
  const fora = new Set(sairam.map(chave));
  return lidos.filter((n) => !fora.has(chave(n)));
}

// ------------------------------------------------------------------ a ligação
// `?nomes=<quantos entram>&n=…&s=…#nomes=<impressão digital>.<nomes, só se a pessoa quis>.<conferência>`. À pesquisa, que vai ao servidor
// quando a ligação se abre, só chega a quantidade; a impressão digital e os nomes vão no fragmento, que o browser nunca envia.

const MARCA = "#nomes=";

export const ligacaoDeNomes = (pesquisa: string, fragmento: string): boolean =>
  new URLSearchParams(pesquisa).has("nomes") || fragmento.startsWith(MARCA);

export const pesquisaDosNomes = (total: number, quantos: number, semente: string): string =>
  `?${new URLSearchParams({ nomes: String(total), n: String(quantos), s: semente.trim() })}`;

const conferencia = (pesquisa: string, dados: string) => sha256Hex(pesquisa + dados).slice(0, 8);

function paraBase64(texto: string): string {
  const bytes = new TextEncoder().encode(texto);
  return btoa(Array.from(bytes, (b) => String.fromCharCode(b)).join(""))
    .replace(/\+/g, "-")
    .replace(/\//g, "_")
    .replace(/=+$/, "");
}

function deBase64(texto: string): string | null {
  try {
    const binario = atob(texto.replace(/-/g, "+").replace(/_/g, "/"));
    return new TextDecoder("utf-8", { fatal: true }).decode(Uint8Array.from(binario, (c) => c.charCodeAt(0)));
  } catch {
    return null;
  }
}

/** O fragmento da ligação. Sem `nomes` leva só a impressão digital da lista. */
export function fragmentoDosNomes(pesquisa: string, impressao: string, nomes: readonly string[] = []) {
  const dados = `${impressao}.${paraBase64(canonicaDosNomes(nomes))}`;
  return `${MARCA}${dados}.${conferencia(pesquisa, dados)}`;
}

/** O fragmento com os nomes todos, ou null se a ligação inteira passasse de `MAX_LIGACAO`. */
export function fragmentoComNomes(
  endereco: string,
  pesquisa: string,
  impressao: string,
  nomes: readonly string[],
): string | null {
  if (nomes.length > MAX_LIGACAO) return null;
  const fragmento = fragmentoDosNomes(pesquisa, impressao, nomes);
  return (endereco + pesquisa + fragmento).length <= MAX_LIGACAO ? fragmento : null;
}

export interface LigacaoDeNomes {
  prova: ProvaDaLista;
  quantos: number;
  semente: string;
  /** null: a ligação não os traz, e quem a abre tem de colar a mesma lista */
  nomes: string[] | null;
}

/** O que a ligação traz; null se está cortada ou foi mexida (e então não se usa nada dela). */
export function lerLigacaoDeNomes(pesquisa: string, fragmento: string): LigacaoDeNomes | null {
  const p = new URLSearchParams(pesquisa);
  const [total, quantos] = [p.get("nomes") ?? "", p.get("n") ?? ""];
  const semente = (p.get("s") ?? "").trim();
  const m = /^#nomes=([0-9a-f]{64})\.([\w-]*)\.([0-9a-f]{8})$/.exec(fragmento);
  if (!m || !/^[1-9]\d{0,4}$/.test(total) || !/^[1-9]\d{0,2}$/.test(quantos)) return null;
  const [N, n] = [Number(total), Number(quantos)];
  if (N > MAX_NOMES || n > Math.min(N, MAX_QUANTOS) || !semente || semente.length > MAX_SEMENTE) return null;
  const [, impressao = "", dados = "", conf] = m;
  if (conf !== conferencia(pesquisaDosNomes(N, n, semente), `${impressao}.${dados}`)) return null;
  const ligacao = { prova: { quantos: N, impressao }, quantos: n, semente };
  if (!dados) return { ...ligacao, nomes: null };
  const texto = deBase64(dados);
  if (texto === null) return null;
  const nomes = lerNomes(texto);
  return nomes.length === N && impressaoDosNomes(nomes) === impressao ? { ...ligacao, nomes } : null;
}
