// Um texto diferente em cada bilhete (#507): a folha de cálculo em CSV lê-se aqui, no browser, e ao servidor só vai a coluna escolhida.
// A leitura é a de `src/core/textos_bilhete.py` (que a app Windows usa), com os mesmos casos de teste (`textosBilhete.casos.json`).
import type { PedidoTextos } from "./api";
import { celulas, separador } from "./csv";

/** Com uma lista, bilhetes de cada vez (`core.textos_bilhete.MAX_BILHETES`). */
export const MAX_BILHETES = 2000;
/** Tamanho da letra, em pt (`core.textos_bilhete.TAMANHO`, `_MIN` e `_MAX`). */
export const TAMANHO = { min: 6, max: 40, inicial: 14 } as const;
const MAX_COLUNAS = 30;

export interface Tabela {
  /** O número da linha na folha de cálculo e as células, sem as linhas vazias. */
  linhas: [number, string[]][];
  cabecalho: boolean;
}

/** A lista aberta e o que a pessoa escolheu. Vive só na memória da página (`sessao.tsx`): são nomes de pessoas. */
export interface ListaDeTextos {
  ficheiro: string;
  tabela: Tabela;
  coluna: number;
  /** O texto de cada bilhete, já da coluna escolhida. */
  textos: PedidoTextos["textos"];
  /** Onde fica o meio do texto, em %; `null` = o sítio que o servidor sugere para o modelo. */
  x: number | null;
  y: number | null;
  tamanho: number;
  /** Muda a cada alteração: a pré-visualização sabe que tem de se refazer sem comparar a lista toda. */
  versao: number;
}

/** O texto como se imprime: numa só linha, com as letras compostas e sem caracteres invisíveis. */
export const limpo = (texto: string): string =>
  texto
    .normalize("NFC")
    .replace(/\s+/g, " ")
    .replace(/[\ufe0e\ufe0f\p{Cc}\p{Cf}]/gu, "")
    .replace(/ {2,}/g, " ")
    .trim();

/** O CSV como tabela. Sem `cabecalho` adivinha-se: há um se a lista tem mais de uma coluna. `ErroLista` se não se consegue ler. */
export function lerTabela(texto: string, cabecalho?: boolean | null): Tabela {
  const brutas = texto.split(/\r\n|\r|\n/).filter((l) => l.trim());
  const linhas: Tabela["linhas"] = [];
  celulas(texto, separador(brutas)).forEach((linha, i) => {
    while (linha.length && !linha[linha.length - 1]) linha.pop();
    if (linha.length) linhas.push([i + 1, linha]);
  });
  return { linhas, cabecalho: cabecalho ?? (linhas.length > 1 && linhas.some(([, c]) => c.length > 1)) };
}

const dados = (t: Tabela) => (t.cabecalho ? t.linhas.slice(1) : t.linhas);

/** O título e um exemplo de cada coluna. */
export function colunas(t: Tabela): { titulo: string; exemplo: string }[] {
  const n = Math.min(
    MAX_COLUNAS,
    t.linhas.reduce((max, [, c]) => Math.max(max, c.length), 0),
  );
  const titulos = t.cabecalho ? (t.linhas[0]?.[1] ?? []) : [];
  return Array.from({ length: n }, (_, i) => ({
    titulo: titulos[i] ?? "",
    exemplo: dados(t).find(([, c]) => c[i])?.[1][i] ?? "",
  }));
}

/** O texto de cada bilhete («» = um bilhete sem texto), com o número da sua linha na folha de cálculo. */
export const textosDaColuna = (t: Tabela, coluna: number): PedidoTextos["textos"] =>
  dados(t).map(([n, c]) => [n, limpo(c[coluna] ?? "")]);

let versoes = 0;
/** A lista com estas mudanças (e os textos refeitos, se mudou a coluna ou o cabeçalho). */
export function mudarLista(l: ListaDeTextos, novo: Partial<ListaDeTextos>): ListaDeTextos {
  const nova = { ...l, ...novo, versao: ++versoes };
  if ("coluna" in novo || "tabela" in novo) nova.textos = textosDaColuna(nova.tabela, nova.coluna);
  return nova;
}

/** Uma lista acabada de abrir, na primeira coluna com texto. */
export function abrirLista(ficheiro: string, tabela: Tabela): ListaDeTextos {
  const coluna = Math.max(
    0,
    colunas(tabela).findIndex((c) => /\p{L}/u.test(c.exemplo)),
  );
  return mudarLista(
    { ficheiro, tabela, coluna, textos: [], x: null, y: null, tamanho: TAMANHO.inicial, versao: 0 },
    { coluna },
  );
}
