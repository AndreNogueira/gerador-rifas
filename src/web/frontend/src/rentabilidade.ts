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
  percentagem: number; // a que se usou nas contas (nunca acima de 100)
  receitaPercentagem: number; // cêntimos
  lucroPercentagem: number; // cêntimos
  prejuizo: boolean;
}

/** As línguas que escrevem o decimal com ponto; as outras usam a vírgula (a mesma tabela de `core/moeda.py::CONVENCOES`). */
export const DECIMAL_COM_PONTO: ReadonlySet<string> = new Set(["en", "zh", "ja", "ko", "hi"]);

// o que se pode escrever junto ao número: a mesma lista de `core/moeda.py::ESCRITAS` (um teste compara-as). Outras letras não se percebem.
const MOEDAS_ESCRITAS =
  "aed aoa ars aud bob brl bs cad chf clp cny cop cve czk db dkk eur euro euros fr ft gbp hkd huf idr ils inr isk jpy kc kr krw kz kč lei mop mt mxn myr mzn nok nzd pen php pln r rm rmb ron rp rs rub s/ sek sfr sgd stn tl try twd uah usd uyu vnd vnđ zar zl zł đ đồng ευρω ευρώ гривень гривні грн евро р руб рублей рубля євро रु रुपये रू 元 円 원";
// as mais compridas primeiro («ron» antes de «r»)
const PALAVRA = MOEDAS_ESCRITAS.split(" ")
  .sort((a, b) => b.length - a.length)
  .join("|");
const COM_SINAL = String.raw`[A-Z]{0,3}\p{Sc}[A-Z]{0,3}`;
// a moeda antes ou depois do número («2 €», «R$ 1,50», «EUR 5», «5грн»). O ponto de uma abreviatura não é o decimal («Rs.500»); depois de um código
// de três letras é («EUR.50»)
const MOEDA_NAS_PONTAS = new RegExp(
  String.raw`^(?:${COM_SINAL}|(?![a-z]{3}\.)(?:${PALAVRA})\.|${PALAVRA})\s*|\s*(?:${COM_SINAL}|(?:${PALAVRA})\.?)$`,
  "giu",
);
// o que separa milhares sem ambiguidade: espaços (os vários que o browser escreve) e o apóstrofo suíço
const ESPACOS = /[\s'’]+/g;
const AGRUPADO = {
  ",": /^[1-9]\d{0,2}(,\d{3})+$|^[1-9]\d?(,\d{2})*,\d{3}$/, // o 2.º: o agrupamento indiano («1,00,000»)
  ".": /^[1-9]\d{0,2}(\.\d{3})+$/,
  " ": /^[1-9]\d{0,2}( \d{3})+$/,
} as const;

/** Os algarismos de uma parte inteira, com ou sem separadores de milhares; `null` se os grupos não fazem sentido. */
function inteiro(texto: string): string | null {
  if (/^\d+$/.test(texto)) return texto;
  const separadores = [...new Set(texto.replace(/\d/g, ""))];
  const s = separadores[0] as keyof typeof AGRUPADO;
  if (separadores.length !== 1 || !AGRUPADO[s]?.test(texto)) return null;
  return texto.replaceAll(s, "");
}

/**
 * O que a pessoa escreveu num campo de dinheiro -> cêntimos; vazio -> 0; `null` se não se percebe (nunca se adivinha um zero).
 * Regra de `core/moeda.py::valor_de_texto`: com os dois separadores, o último é o decimal; com um só, repetido é de milhares, e
 * seguido de 3 algarismos depende da língua («1.500» é 1500 em português e 1,5 em inglês).
 */
export function lerDinheiro(v: string, lingua = "pt"): number | null {
  const t = v.trim().replace(MOEDA_NAS_PONTAS, "").trim().replace(ESPACOS, " ");
  if (t === "") return v.trim() === "" ? 0 : null;
  if (!/^[\d., ]+$/.test(t) || !/\d/.test(t)) return null;
  const decimal = DECIMAL_COM_PONTO.has(lingua) ? "." : ",";
  let ultimo = Math.max(t.lastIndexOf(","), t.lastIndexOf("."));
  if (ultimo >= 0) {
    const s = t[ultimo] as string;
    const doisSeparadores = t.includes(s === "," ? "." : ",");
    const repetido = t.indexOf(s) !== ultimo;
    const milhares = s !== decimal && /^[1-9]\d{0,2}[.,]\d{3}$/.test(t);
    // «1500.000» em português: nem milhares bem agrupados nem um preço com três casas
    const duvidoso = s !== decimal && !milhares && /^[1-9]\d{3,}[.,]\d{3}$/.test(t);
    if (!doisSeparadores && (repetido || milhares)) ultimo = -1;
    else if (repetido || (!doisSeparadores && duvidoso)) return null;
  }
  const antes = ultimo < 0 ? t : t.slice(0, ultimo);
  const depois = ultimo < 0 ? "" : t.slice(ultimo + 1);
  const parte = antes === "" ? "0" : inteiro(antes);
  if (parte === null || !/^\d*$/.test(depois)) return null;
  const n = Math.round(Number(`${parte}.${depois || "0"}`) * 100);
  return n <= MAX_CENTIMOS ? n : null;
}

const MAX_CENTIMOS = 999_999_999_900; // custos e totais: em dongs ou rupias, dezenas de milhões são valores normais
const MAX_PRECO = 999_999_999; // o de um bilhete: o teto de `core/moeda.py::MAX_VALOR` (milésimos), em cêntimos

/** O preço de um bilhete: como `lerDinheiro`, com o teto que o servidor aceita. */
export function lerPreco(v: string, lingua = "pt"): number | null {
  const n = lerDinheiro(v, lingua);
  return n !== null && n <= MAX_PRECO ? n : null;
}

/** Uma quantidade (bilhetes, percentagem): não tem decimais, por isso qualquer separador de milhares sai. Vazio -> 0. */
export function lerInteiro(v: string): number | null {
  const t = v.trim().replace(ESPACOS, " ");
  if (t === "") return 0;
  const digitos = inteiro(t);
  return digitos !== null && digitos.length <= 9 ? Number(digitos) : null;
}

/** Os campos da calculadora que têm texto que não se percebe. */
export function camposIlegiveis(c: CamposCalculadora, lingua = "pt"): (keyof CamposCalculadora)[] {
  return (Object.keys(c) as (keyof CamposCalculadora)[]).filter((k) => {
    if (k === "nBilhetes") return lerInteiro(c[k]) === null;
    if (k === "percentagem") return lerPercentagem(c[k]) === null;
    return (k === "precoBilhete" ? lerPreco : lerDinheiro)(c[k], lingua) === null;
  });
}

/** A percentagem vendida («80» ou «80 %»); vazio conta como 100, como o rótulo do resultado diz. */
export function lerPercentagem(v: string): number | null {
  const t = v.trim().replace(/\s*%$/, "");
  return t === "" ? 100 : lerInteiro(t);
}

/** Para as contas: o que não se percebe conta como 0, mas quem mostra o resultado vê primeiro `camposIlegiveis`. */
export const centavos = (v: string, lingua = "pt"): number => lerDinheiro(v, lingua) ?? 0;
export const inteiroPositivo = (v: string): number => lerInteiro(v) ?? 0;

export function calcular(c: CamposCalculadora, lingua = "pt"): ResultadoCalculadora {
  const custosTotais = centavos(c.custoPremios, lingua) + centavos(c.outrosCustos, lingua);
  const precoBilhete = centavos(c.precoBilhete, lingua);
  const nBilhetes = inteiroPositivo(c.nBilhetes);
  const pct = Math.min(100, lerPercentagem(c.percentagem) ?? 0);
  const receitaTotal = precoBilhete * nBilhetes;
  const lucroTotal = receitaTotal - custosTotais;
  const receitaPercentagem = Math.round((receitaTotal * pct) / 100);
  return {
    custosTotais,
    receitaTotal,
    lucroTotal,
    equilibrio: precoBilhete > 0 ? Math.ceil(custosTotais / precoBilhete) : null,
    percentagem: pct,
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
