// A cadeia por omissão do drand (a de `/public/latest`): a ronda 1 saiu em `GENESE` e há uma a cada `PERIODO` segundos, por isso a ronda de uma
// hora calcula-se sem perguntar nada a ninguém. Espelhado em `core/sorteio.py` (a app Windows), com os mesmos casos nos testes.
const GENESE = 1595431050;
const PERIODO = 30;

/** A primeira ronda publicada a partir de `momento` (segundos Unix): antes da hora anunciada ninguém a podia conhecer. */
export const rondaDoDrand = (momento: number) => Math.max(1, Math.ceil((momento - GENESE) / PERIODO) + 1);
/** Quando saiu (ou vai sair) a ronda, em segundos Unix. */
export const horaDaRonda = (ronda: number) => GENESE + (ronda - 1) * PERIODO;

/** O código do sorteio que o drand (fonte pública de números ao acaso) dá: «drand:<ronda>:<aleatoriedade>». Sem `ronda`, a mais recente. Falha se não responder. */
export async function codigoDoDrand(ronda?: number): Promise<string> {
  const r = await fetch(`https://api.drand.sh/public/${ronda ?? "latest"}`);
  const d = (await r.json()) as { round?: number; randomness?: string };
  if (
    !r.ok ||
    typeof d.round !== "number" ||
    typeof d.randomness !== "string" ||
    (ronda && d.round !== ronda)
  )
    throw new Error("resposta inesperada");
  return `drand:${d.round}:${d.randomness}`;
}
