// B11.1: reconciliar vendas em numerário, comparando quanto o vendedor entregou com quanto devia ter. Espelha
// `core/reconciliacao.py` (mesmos vetores de teste em `reconciliacao.test.ts`): inteiros (cêntimos), nunca float.

export interface Reconciliacao {
  esperado: number;
  diferenca: number; // negativo = falta, positivo = sobra
}

export function reconciliar(precoBilhete: number, vendidos: number, entregue: number): Reconciliacao {
  if (precoBilhete < 0 || vendidos < 0 || entregue < 0) {
    throw new Error("valor negativo");
  }
  const esperado = precoBilhete * vendidos;
  return { esperado, diferenca: entregue - esperado };
}
