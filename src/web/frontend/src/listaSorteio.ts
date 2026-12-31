// Sortear só entre os números de uma lista (#500): lê-se aqui, no browser, sem nada ir ao servidor. A leitura é a de
// `src/core/sorteio_lista.py` (a referência, que a app Windows usa), com os mesmos casos de teste (`listaSorteio.casos.json`); a segunda metade,
// a lista dentro da ligação, só existe no site. As regras e o formato estão em docs/SORTEIO.md.
import { foraDosSaltos, type Intervalo, MAX_NUMEROS, sha256Hex } from "./sorteador";

export const MAX_MB = 8;
const MAX_COLUNAS = 30; // as que se podem escolher numa tabela
const MAX_CELULAS_TABELA = 10; // uma só linha com mais células do que isto é uma lista com algum erro, não um registo
const MAX_EXEMPLOS = 5;
const MAX_TEXTO = 20; // carateres de cada exemplo
/** «Todas as colunas»: só se oferece quando todas as células são números. */
export const TODAS = -1;

/** Não se consegue ler: não é texto, é grande demais ou tem aspas por fechar. */
export class ErroLista extends Error {}

/** Uma escolha de linhas da tabela: todas (`id` vazio), as que têm algo na `coluna` («2») ou as que lá têm esse `valor` («4=sim»). */
export interface Linhas {
  id: string;
  coluna: number | null;
  valor: string;
  n: number;
}

export interface Leitura {
  /** título e exemplo de cada coluna; vazio = uma lista simples */
  colunas: { titulo: string; exemplo: string }[];
  coluna: number | null;
  /** pode escolher-se `TODAS` */
  todas: boolean;
  opcoes: Linhas[];
  linhas: string | null;
  /** o que a pessoa ainda tem de escolher */
  falta: "" | "coluna" | "linhas";
  /** os números, pela ordem da lista e com os repetidos */
  lidos: number[];
  ilegiveis: string[];
  /** os prefixos, se houver mais de um: não se sorteia */
  series: string[];
}

export interface Aviso {
  n: number;
  exemplos: string[];
}

/** O que entra no sorteio (`numeros`: por ordem e sem repetidos) e o que ficou de fora. */
export interface Apurada {
  numeros: number[];
  repetidos: Aviso;
  fora: Aviso;
  ilegiveis: Aviso;
}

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

const aparar = (s: string) => s.replace(/^[ \t\r\n\u00a0\ufeff]+|[ \t\r\n\u00a0\ufeff]+$/g, "");

/**
 * Prefixo e número de uma célula, ou null. O apóstrofo é o que a nossa lista põe antes de um prefixo que começa por «-»: sem ele, «-5» é um
 * número negativo. Um prefixo nosso nunca acaba em espaço: «Rua 5» não é uma rifa.
 */
function lerNumero(celula: string): [string, number] | null {
  const m = /^('?)([A-Za-z .\-/]{0,6})([0-9]{1,9})$/.exec(celula);
  const prefixo = m?.[2] ?? "";
  if (!m || prefixo.endsWith(" ") || (prefixo.startsWith("-") && !m[1])) return null;
  return [prefixo, Number(m[3])];
}

/**
 * `lerNumero` de uma célula da coluna «Número» do nosso CSV, que pode ter sufixo («0001-A», #503): noutro sítio qualquer «24-Dez» ou «12a» passavam por
 * rifas. Um sufixo diferente conta como outra série: duas rifas misturadas não se sorteiam juntas.
 */
function lerNumeroComSufixo(celula: string): [string, number] | null {
  const m = /^(.*[0-9])([A-Za-z.\-/][A-Za-z .\-/]{0,5})$/.exec(celula);
  const lido = m && lerNumero(m[1] as string);
  return lido ? [`${lido[0]}…${m[2]}`, lido[1]] : lerNumero(celula);
}

function lerIntervalo(celula: string): Intervalo | null {
  const m = /^([0-9]{1,9})[ \t]*[-–][ \t]*([0-9]{1,9})$/.exec(celula);
  return m && Number(m[1]) <= Number(m[2]) ? [Number(m[1]), Number(m[2])] : null;
}

const soNumeros = (celula: string) => /^[0-9]{1,9}$/.test(celula) || lerIntervalo(celula) !== null;

/** O separador que aparece em mais linhas (em caso de empate, por esta ordem); «» se não há nenhum. */
function separador(linhas: string[]): string {
  let melhor = "";
  let max = 0;
  for (const s of ["\t", ";", ","]) {
    const n = linhas.filter((l) => l.includes(s)).length;
    if (n > max) [melhor, max] = [s, n];
  }
  return melhor;
}

/** As linhas do CSV, cada uma com as suas células. Umas aspas por fechar escondiam linhas inteiras: são um erro. */
function celulas(texto: string, sep: string): string[][] {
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

const VAZIA: Leitura = {
  colunas: [],
  coluna: null,
  todas: false,
  opcoes: [],
  linhas: null,
  falta: "",
  lidos: [],
  ilegiveis: [],
  series: [],
};

/** Os números das células: `lidos`, `ilegiveis` e `series`. `nossa`: a coluna «Número» do nosso CSV, que pode ter sufixo. */
function somar(
  todas: string[],
  intervalos: boolean,
  nossa = false,
): Pick<Leitura, "lidos" | "ilegiveis" | "series"> {
  const lidos: number[] = [];
  const ilegiveis: string[] = [];
  const prefixos = new Set<string>();
  for (const c of todas) {
    const varios = intervalos ? lerIntervalo(c) : null;
    const lido = varios ? null : (nossa ? lerNumeroComSufixo : lerNumero)(c);
    if (varios) {
      if (varios[1] - varios[0] >= MAX_NUMEROS) throw new ErroLista("números a mais");
      prefixos.add("");
      for (let n = varios[0]; n <= varios[1]; n++) lidos.push(n);
    } else if (lido) {
      prefixos.add(lido[0]);
      lidos.push(lido[1]);
    } else ilegiveis.push(c || "—");
    if (lidos.length > MAX_NUMEROS) throw new ErroLista("números a mais");
  }
  return { lidos, ilegiveis, series: prefixos.size > 1 ? [...prefixos].map((p) => p || "—") : [] };
}

/** As escolhas de linhas, se alguma coluna tem células por preencher e quantas linhas preenchidas há em cada coluna. */
function opcoesDeLinhas(dados: string[][], colunas: Leitura["colunas"], coluna: number, nossa: boolean) {
  const opcoes: Linhas[] = [{ id: "", coluna: null, valor: "", n: dados.length }];
  let emBranco = false;
  const cheias: number[] = [];
  colunas.forEach(({ titulo }, i) => {
    const valores = dados.map((l) => l[i] ?? "").filter(Boolean);
    cheias.push(valores.length);
    if (i === coluna) return;
    if (valores.length < dados.length && (titulo || valores.length)) emBranco = true;
    if (valores.length > 0 && valores.length < dados.length)
      opcoes.push({ id: String(i), coluna: i, valor: "", n: valores.length });
    const distintos = new Map<string, Linhas>();
    for (const v of valores) {
      const id = `${i}=${v.toLowerCase()}`;
      const ja = distintos.get(id);
      if (ja) ja.n++;
      else distintos.set(id, { id, coluna: i, valor: v, n: 1 });
    }
    const poucos = distintos.size >= 2 && distintos.size <= 4 && valores.length > distintos.size;
    if (poucos && !(nossa && (i === 2 || i === 3))) opcoes.push(...distintos.values()); // «sim»/«não»: nunca os nomes da nossa lista
  });
  return { opcoes, emBranco, cheias };
}

/**
 * Na nossa lista, a coluna que diz quem comprou: nome, senão contacto, senão pago. null na dúvida: ninguém preenchido, uma venda que essa coluna
 * deixava de fora (só com o contacto, p. ex.) ou um «pago» com valores diferentes («sim» e «não»).
 */
function colunaDeQuemComprou(dados: string[][], cheias: number[], opcoes: Linhas[]): number | null {
  const i = [2, 3, 4].find((k) => cheias[k]);
  if (i === undefined || dados.some((l) => !l[i] && (l[2] || l[3] || l[4]))) return null;
  return i === 4 && opcoes.some((o) => o.coluna === 4 && o.valor) ? null : i;
}

/**
 * Lê a lista. `cabecalho` = `web_csv_cabecalho` na língua em uso («Série;Número;Nome;Contacto;Pago»); `coluna` e `linhas` = o que a pessoa
 * escolheu numa tabela (uma escolha que já não existe é como se não houvesse). `ErroLista` se não se consegue ler.
 */
export function lerLista(
  texto: string,
  cabecalho: string,
  coluna: number | null = null,
  linhas: string | null = null,
): Leitura {
  const brutas = texto.split(/\r\n|\r|\n/).filter((l) => aparar(l));
  let tabela = celulas(texto, separador(brutas)).filter((l) => l.some(Boolean));
  if (tabela.every((l) => l.length === 1)) {
    // sem separador: pode ser «1 2 3»
    const partidas = tabela.map((l) =>
      (l[0] as string)
        .replace(/([0-9]{1,9})[ \t]*[-–][ \t]*([0-9]{1,9})/g, "$1-$2")
        .split(/\s+/)
        .filter(Boolean),
    );
    if (partidas.every((l) => l.every(soNumeros))) tabela = partidas;
  }
  const primeira = tabela[0];
  if (!primeira) return VAZIA;
  const preenchidas = tabela.map((l) => l.filter(Boolean));
  const pura = preenchidas.every((l) => l.every(soNumeros));
  const largura = tabela.reduce((max, l) => Math.max(max, l.findLastIndex(Boolean) + 1), 0);
  if (largura === 1 || (tabela.length === 1 && (pura || largura > MAX_CELULAS_TABELA))) {
    const todas = preenchidas.flat();
    if (tabela.length > 1 && !/[0-9]/.test(todas[0] as string)) todas.shift(); // o título da coluna
    return { ...VAZIA, ...somar(todas, true) };
  }

  const titulos = tabela.length > 1 && !primeira.some((c) => /[0-9]/.test(c)) ? primeira : [];
  const dados = titulos.length ? tabela.slice(1) : tabela;
  const colunas = Array.from({ length: Math.min(largura, MAX_COLUNAS) }, (_, i) => ({
    titulo: titulos[i] ?? "",
    exemplo: (dados.find((l) => l[i])?.[i] ?? "").slice(0, MAX_TEXTO),
  }));
  const esperados = cabecalho.toLowerCase().split(";");
  const escritos = colunas.map((c) => c.titulo.toLowerCase());
  const nossa = esperados.every((e, i) => escritos[i] === e);
  let escolhida = coluna;
  if (
    escolhida !== null &&
    !((escolhida >= 0 && escolhida < colunas.length) || (escolhida === TODAS && pura))
  )
    escolhida = null;
  const doNumero = escritos.indexOf(esperados[1] ?? "");
  if (escolhida === null && doNumero >= 0 && escritos.lastIndexOf(esperados[1] ?? "") === doNumero)
    escolhida = doNumero;
  const base = { ...VAZIA, colunas, coluna: escolhida, todas: pura };
  if (escolhida === null) return { ...base, falta: "coluna" };
  if (escolhida === TODAS) return { ...base, ...somar(preenchidas.flat(), true) };
  const c = escolhida;
  const { opcoes, emBranco, cheias } = opcoesDeLinhas(dados, colunas, c, nossa);
  let entram = opcoes.find((o) => o.id === linhas);
  if (!entram && nossa && c === 1) {
    const i = colunaDeQuemComprou(dados, cheias, opcoes);
    if (i !== null) entram = opcoes.find((o) => o.id === (cheias[i] === dados.length ? "" : String(i)));
  } else if (!entram && !emBranco) entram = opcoes[0];
  if (!entram) return { ...base, opcoes, falta: "linhas" };
  const { coluna: k, valor } = entram;
  const linhasQueEntram = dados.filter((l) => {
    const v = k === null ? "" : (l[k] ?? "");
    return k === null || (v && (!valor || v.toLowerCase() === valor.toLowerCase()));
  });
  return {
    ...base,
    opcoes,
    linhas: entram.id,
    ...somar(
      linhasQueEntram.map((l) => l[c] ?? ""),
      false,
      nossa && c === 1,
    ),
  };
}

const avisoDe = (n: number, exemplos: (string | number)[]): Aviso => ({
  n,
  exemplos: exemplos.slice(0, MAX_EXEMPLOS).map((x) => String(x).slice(0, MAX_TEXTO)),
});

/** Os números da lista que entram no sorteio: de `de` a `ate`, sem os de `excluir`, por ordem e uma só vez. Com mais de uma série, nenhum. */
export function apurar(leitura: Leitura, de: number, ate: number, excluir: readonly Intervalo[]): Apurada {
  const contagem = new Map<number, number>();
  const lidos = leitura.series.length ? [] : leitura.lidos;
  for (const n of lidos) contagem.set(n, (contagem.get(n) ?? 0) + 1);
  const todos = [...contagem.keys()].sort((a, b) => a - b);
  const numeros = foraDosSaltos(
    todos.filter((n) => de <= n && n <= ate),
    excluir,
  );
  const entram = new Set(numeros);
  const fora = todos.filter((n) => !entram.has(n));
  return {
    numeros,
    repetidos: avisoDe(
      lidos.length - todos.length,
      todos.filter((n) => (contagem.get(n) ?? 0) > 1),
    ),
    fora: avisoDe(fora.length, fora),
    ilegiveis: avisoDe(leitura.ilegiveis.length, leitura.ilegiveis),
  };
}

/** O ficheiro «só números» de uma lista já por ordem e sem repetidos: um por linha, cada linha acabada em LF. */
export const canonica = (numeros: readonly number[]): string => numeros.map((n) => `${n}\n`).join("");

/** A impressão digital da lista: o SHA-256 (hexadecimal) do ficheiro «só números», o mesmo que `sha256sum` dá. */
export const impressao = (numeros: readonly number[]): string => sha256Hex(canonica(numeros));

/** A impressão digital em 8 grupos de 8, para se ler e comparar. */
export const legivel = (hexadecimal: string): string => (hexadecimal.match(/.{1,8}/g) ?? []).join(" ");

/** Os números por ordem, juntos em intervalos: [1,2,3,7] -> [[1,3],[7,7]]. */
export function emIntervalos(numeros: readonly number[]): Intervalo[] {
  const saida: Intervalo[] = [];
  for (const n of numeros) {
    const ultimo = saida.at(-1);
    if (ultimo && ultimo[1] === n - 1) ultimo[1] = n;
    else saida.push([n, n]);
  }
  return saida;
}

// ------------------------------------------------------------------ a lista dentro da ligação
// `?l=<quantos>-<impressão digital>&de=…#lista=<dados>.<conferência>`. A quantidade e a impressão digital vêm primeiro na pesquisa: uma ligação
// cortada continua a dizer que houve uma lista. Os números vão só no fragmento (`#…`), que o browser nunca envia ao servidor.

/** Acima disto há apps de mensagens que cortam a ligação ou a deixam de reconhecer: a lista passa a ir à parte, em ficheiro. */
export const MAX_LIGACAO = 2000;
const MARCA = "#lista=";
/** Em vez dos números: a lista não coube e quem abre a ligação precisa do ficheiro «só números». */
const EM_FICHEIRO = "f";
const ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";

/** Os números num texto curto: «i» + intervalos (distância ao anterior, em base 36) ou «b» + mapa de bits (base64url), o que for menor. */
export function codificar(numeros: readonly number[]): string {
  let anterior = -1;
  const partes = emIntervalos(numeros).map(([a, b]) => {
    const texto = (a - anterior).toString(36) + (b > a ? `-${(b - a).toString(36)}` : "");
    anterior = b;
    return texto;
  });
  const intervalos = `i${partes.join(".")}`;
  const primeiro = numeros[0] ?? 0;
  const grupos = new Uint8Array(Math.floor(((numeros.at(-1) ?? 0) - primeiro) / 6) + 1);
  const inicio = `b${primeiro.toString(36)}.`;
  if (inicio.length + grupos.length >= intervalos.length) return intervalos;
  for (const n of numeros) {
    const k = n - primeiro;
    grupos[Math.floor(k / 6)] = (grupos[Math.floor(k / 6)] ?? 0) | (32 >> (k % 6));
  }
  return inicio + Array.from(grupos, (g) => ALFABETO[g]).join("");
}

/** O contrário de `codificar`; null se o texto não serve. */
export function descodificar(texto: string): number[] | null {
  const numeros: number[] = [];
  if (/^i[0-9a-z]{1,6}(-[0-9a-z]{1,6})?(\.[0-9a-z]{1,6}(-[0-9a-z]{1,6})?)*$/.test(texto)) {
    let n = -1;
    for (const parte of texto.slice(1).split(".")) {
      const [salto = "", mais = "0"] = parte.split("-");
      n += Number.parseInt(salto, 36);
      const fim = n + Number.parseInt(mais, 36);
      if (numeros.length + fim - n >= MAX_NUMEROS) return null;
      for (; n <= fim; n++) numeros.push(n);
      n = fim;
    }
    return numeros;
  }
  const m = /^b([0-9a-z]{1,6})\.([\w-]+)$/.exec(texto);
  if (!m) return null;
  const primeiro = Number.parseInt(m[1] as string, 36);
  [...(m[2] as string)].forEach((c, i) => {
    const g = ALFABETO.indexOf(c);
    for (let k = 0; k < 6; k++) if (g & (32 >> k)) numeros.push(primeiro + i * 6 + k);
  });
  return numeros;
}

/** O que vai em `l=`: a quantidade e a impressão digital da lista. */
export interface ProvaDaLista {
  quantos: number;
  impressao: string;
}

export const provaEmTexto = (p: ProvaDaLista): string => `${p.quantos}-${p.impressao}`;

export function lerProva(texto: string | null): ProvaDaLista | null {
  const m = /^([1-9][0-9]{0,6})-([0-9a-f]{64})$/.exec(texto ?? "");
  return m && { quantos: Number(m[1]), impressao: m[2] as string };
}

// a conferência apanha uma ligação cortada ou mexida em qualquer ponto (o código, os números, a lista), e não só na lista
const conferencia = (pesquisa: string, dados: string) => sha256Hex(pesquisa + dados).slice(0, 8);

/** O fragmento a juntar a `endereco + pesquisa`: com os números, se a ligação inteira couber em `MAX_LIGACAO`; senão só a dizer que falta o ficheiro. */
export function fragmentoDaLista(
  endereco: string,
  pesquisa: string,
  numeros: readonly number[],
): { fragmento: string; cabe: boolean } {
  const com = (dados: string) => `${MARCA}${dados}.${conferencia(pesquisa, dados)}`;
  const fragmento = com(codificar(numeros));
  const cabe = (endereco + pesquisa + fragmento).length <= MAX_LIGACAO;
  return { fragmento: cabe ? fragmento : com(EM_FICHEIRO), cabe };
}

/** Se a ligação diz que houve uma lista: nunca se sorteia entre todos os números quando isto é verdade. */
export const ligacaoTemLista = (pesquisa: string, fragmento: string): boolean =>
  new URLSearchParams(pesquisa).has("l") || fragmento.startsWith(MARCA);

/**
 * Os números que vêm no fragmento, «ficheiro» se a lista vai à parte, ou null se a ligação está cortada ou foi mexida. `pesquisa` é a que os
 * valores lidos dão (`pesquisaDoSorteio`), não a do endereço, para uma app que reescreva os «%3A» ou junte parâmetros não a estragar.
 */
export function lerFragmento(
  fragmento: string,
  pesquisa: string,
  prova: ProvaDaLista,
): number[] | "ficheiro" | null {
  const fim = fragmento.lastIndexOf(".");
  if (!fragmento.startsWith(MARCA) || fim < 0) return null;
  const dados = fragmento.slice(MARCA.length, fim);
  if (fragmento.slice(fim + 1) !== conferencia(pesquisa, dados)) return null;
  if (dados === EM_FICHEIRO) return "ficheiro";
  const numeros = descodificar(dados);
  return numeros?.length === prova.quantos && impressao(numeros) === prova.impressao ? numeros : null;
}

/**
 * A pesquisa e o fragmento que abrem o sorteio com estes números já postos e **ainda por sortear** (#502, o quadro de números): o mesmo formato de
 * cima, sem quantos se sorteiam nem código. Leva só números e, por ir no endereço, recarregar a página não os perde nem os troca. Fica undefined
 * se não coubesse numa ligação.
 */
export function ligacaoPorSortear(de: number, ate: number, numeros: readonly number[]): string | undefined {
  const l = provaEmTexto({ quantos: numeros.length, impressao: impressao(numeros) });
  const pesquisa = `?${new URLSearchParams({ l, de: String(de), ate: String(ate) })}`;
  const { fragmento, cabe } = fragmentoDaLista(`${window.location.origin}/pt-br/sorteio`, pesquisa, numeros);
  return cabe ? pesquisa + fragmento : undefined;
}
