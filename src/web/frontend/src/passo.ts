// «De quanto em quanto» (#503): o mesmo campo no gerador, na ligação partilhada e no sorteio.

/** O maior «De quanto em quanto» (`core.series.MAX_PASSO`). */
export const MAX_PASSO = 1000;

/** «De quanto em quanto»: vazio é 1; null se não é um inteiro de 1 a `MAX_PASSO` (`core.series.ler_passo`). */
export function lerPasso(txt: string): number | null {
  const n = txt.trim() ? (/^\d{1,9}$/.test(txt.trim()) ? Number(txt) : 0) : 1;
  return n >= 1 && n <= MAX_PASSO ? n : null;
}
