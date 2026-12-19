// Calculadora de rentabilidade da rifa: aritmética pura no browser (nada vai ao servidor). Dinheiro em cêntimos inteiros
// (nunca `float`, como `core/moeda.py` faz no servidor) para não acumular erros de arredondamento.

export interface CamposCalculadora {
  custoPremios: string;
  outrosCustos: string;
  precoBilhete: string;
  nBilhetes: string;
  percentagem: string;
}

export interface ResultadoCalculadora {
  custosTotais: number; // cêntimos
  receitaTotal: number; // cêntimos
  lucroTotal: number; // cêntimos
  equilibrio: number | null; // bilhetes; null sem preço
  receitaPercentagem: number; // cêntimos
  lucroPercentagem: number; // cêntimos
  prejuizo: boolean;
}

/** "1,5" ou "1.5" -> 150 (cêntimos); negativo ou inválido -> 0. */
export function centavos(v: string): number {
  const n = Number(v.trim().replace(",", "."));
  return Number.isFinite(n) && n > 0 ? Math.round(n * 100) : 0;
}

export function inteiroPositivo(v: string): number {
  const n = Math.trunc(Number(v.trim().replace(",", ".")));
  return Number.isFinite(n) && n > 0 ? n : 0;
}

export function calcular(c: CamposCalculadora): ResultadoCalculadora {
  const custosTotais = centavos(c.custoPremios) + centavos(c.outrosCustos);
  const precoBilhete = centavos(c.precoBilhete);
  const nBilhetes = inteiroPositivo(c.nBilhetes);
  const pct = Math.min(100, Math.max(0, inteiroPositivo(c.percentagem)));
  const receitaTotal = precoBilhete * nBilhetes;
  const lucroTotal = receitaTotal - custosTotais;
  const receitaPercentagem = Math.round((receitaTotal * pct) / 100);
  return {
    custosTotais,
    receitaTotal,
    lucroTotal,
    equilibrio: precoBilhete > 0 ? Math.ceil(custosTotais / precoBilhete) : null,
    receitaPercentagem,
    lucroPercentagem: receitaPercentagem - custosTotais,
    prejuizo: lucroTotal < 0,
  };
}

export const MOEDAS = [
  "EUR",
  "USD",
  "GBP",
  "BRL",
  "PLN",
  "SEK",
  "CZK",
  "RON",
  "RUB",
  "TRY",
  "CNY",
  "JPY",
  "KRW",
  "INR",
  "UAH",
  "IDR",
  "VND",
  "CHF",
  "CAD",
  "AUD",
  "MXN",
] as const;

const MOEDA_DA_LINGUA: Record<string, string> = {
  "pt-br": "BRL",
  en: "USD",
  pl: "PLN",
  sv: "SEK",
  cs: "CZK",
  ro: "RON",
  ru: "RUB",
  tr: "TRY",
  zh: "CNY",
  ja: "JPY",
  ko: "KRW",
  hi: "INR",
  uk: "UAH",
  id: "IDR",
  vi: "VND",
};

/** A moeda inicial razoável para a língua escolhida (o euro para as línguas da zona euro, cada uma com a sua). */
export function moedaPadrao(lingua: string): string {
  return MOEDA_DA_LINGUA[lingua] ?? "EUR";
}
