// O desvio do fuso para o ficheiro da agenda (#517): o servidor não sabe o fuso de quem pede, o browser sabe. Vai em minutos a leste de UTC, calculado
// para o próprio dia da festa (a hora de verão muda-o). Ver `core/agenda.py`.

/** Os minutos a leste de UTC neste aparelho em `data` (AAAA-MM-DD) às `hora` (HH:MM), `dias` dias depois. */
function desvio(data: string, hora: string, dias = 0): number {
  const [ano = 0, mes = 1, dia = 1] = data.split("-").map(Number);
  const [h = 0, m = 0] = hora.split(":").map(Number);
  const momento = new Date(ano, mes - 1, dia + dias, h, m);
  return -momento.getTimezoneOffset() || 0; // sem «-0»
}

/** Os dois desvios do pedido; um fim igual ou anterior ao começo é no dia seguinte (como em `core/agenda.py`). Sem hora não há fusos. */
export function desvios(
  data: string,
  inicio: string,
  fim: string,
): { desvio_inicio: number; desvio_fim: number } {
  if (!data || !inicio) return { desvio_inicio: 0, desvio_fim: 0 };
  return {
    desvio_inicio: desvio(data, inicio),
    desvio_fim: desvio(data, fim || inicio, fim && fim <= inicio ? 1 : 0),
  };
}
