// Ler um ficheiro CSV no browser, sem nada ir ao servidor: a lista do sorteio (#500) e os textos dos bilhetes (#507). Como em
// `src/core/sorteio_lista.py`.
export const MAX_MB = 8;

/** Não se consegue ler: não é texto, é grande demais ou tem aspas por fechar. */
export class ErroLista extends Error {}

/** O texto de um ficheiro: UTF-8, UTF-16 (com BOM) ou Windows-1252, como o Excel grava. */
export function textoDeBytes(dados: Uint8Array): string {
  if (dados.length > MAX_MB * 1_000_000) throw new ErroLista("grande demais");
  const bom =
    dados[0] === 0xff && dados[1] === 0xfe ? "le" : dados[0] === 0xfe && dados[1] === 0xff ? "be" : "";
  let texto: string;
  if (bom) texto = new TextDecoder(`utf-16${bom}`).decode(dados);
  else
    try {
      texto = new TextDecoder("utf-8", { fatal: true }).decode(dados);
    } catch {
      texto = new TextDecoder("windows-1252").decode(dados);
    }
  if (texto.includes("\0") || texto.startsWith("%PDF-")) throw new ErroLista("não é texto");
  return texto;
}

export const aparar = (s: string) => s.replace(/^[ \t\r\n\u00a0\ufeff]+|[ \t\r\n\u00a0\ufeff]+$/g, "");

/** O separador que aparece em mais linhas (em caso de empate, por esta ordem); «» se não há nenhum. */
export function separador(linhas: string[]): string {
  let melhor = "";
  let max = 0;
  for (const s of ["\t", ";", ","]) {
    const n = linhas.filter((l) => l.includes(s)).length;
    if (n > max) [melhor, max] = [s, n];
  }
  return melhor;
}

/** As linhas do CSV, cada uma com as suas células. Umas aspas por fechar escondiam linhas inteiras: são um erro. */
export function celulas(texto: string, sep: string): string[][] {
  if (!texto.includes('"'))
    return texto.split(/\r\n|\r|\n/).map((l) => (sep ? l.split(sep).map(aparar) : [aparar(l)]));
  const fimDeCelula = new RegExp(`[${sep}\r\n]`, "g");
  const linhas: string[][] = [];
  let linha: string[] = [];
  let i = 0;
  for (;;) {
    let j = i;
    while (j < texto.length && " \u00a0\ufeff".includes(texto.charAt(j))) j++;
    let celula = "";
    if (texto[j] === '"') {
      i = j + 1;
      for (;;) {
        const f = texto.indexOf('"', i);
        if (f < 0) throw new ErroLista("aspas por fechar");
        celula += texto.slice(i, f);
        i = f + 1;
        if (texto[i] !== '"') break;
        celula += '"';
        i++;
      }
      while (texto[i] === " " || texto[i] === "\u00a0") i++;
      if (i < texto.length && !["\r", "\n", sep].includes(texto.charAt(i)))
        throw new ErroLista("texto depois das aspas");
    } else {
      fimDeCelula.lastIndex = i;
      const f = fimDeCelula.exec(texto)?.index ?? texto.length;
      celula = texto.slice(i, f);
      i = f;
    }
    linha.push(aparar(celula));
    if (i < texto.length && texto[i] === sep) {
      i++;
      continue;
    }
    linhas.push(linha);
    linha = [];
    if (i >= texto.length) return linhas;
    i += texto.startsWith("\r\n", i) ? 2 : 1;
  }
}
