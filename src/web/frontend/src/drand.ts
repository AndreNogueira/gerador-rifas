/** O código do sorteio que o drand (fonte pública de números ao acaso) dá agora: «drand:<ronda>:<aleatoriedade>». Falha se não responder. */
export async function codigoDoDrand(): Promise<string> {
  const r = await fetch("https://api.drand.sh/public/latest");
  const d = (await r.json()) as { round?: number; randomness?: string };
  if (!r.ok || typeof d.round !== "number" || typeof d.randomness !== "string")
    throw new Error("resposta inesperada");
  return `drand:${d.round}:${d.randomness}`;
}
