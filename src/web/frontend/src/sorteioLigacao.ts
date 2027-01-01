// O que vai na ligação de um sorteio de números e como se lê (docs/SORTEIO.md): a mesma para a página do sorteio e para a que se põe noutros
// sites (#512).
import { lerFragmento, lerProva, ligacaoTemLista, type ProvaDaLista, provaEmTexto } from "./listaSorteio";
import { type Intervalo, lerExcluir, MAX_PREMIOS, MAX_SEMENTE } from "./sorteador";

export interface Campos {
  de: string;
  ate: string;
  n: string;
  s: string;
  x: string;
}

function lerPesquisa(pesquisa: string): Inicial {
  const p = new URLSearchParams(pesquisa);
  const saida: Inicial = {};
  for (const k of ["de", "ate", "n"] as const) {
    const v = p.get(k);
    if (v && /^-?\d{1,15}$/.test(v)) saida[k] = v;
  }
  const s = p.get("s");
  if (s && s.length <= MAX_SEMENTE) saida.s = s;
  const x = p.get("x");
  if (x && /^[0-9 ,-]{1,1100}$/.test(x)) saida.x = x;
  saida.passo = p.get("ps")?.slice(0, 20); // o que não serve fica à vista e dá o aviso: nunca se sorteia de 1 em 1 em silêncio
  // B11.5: varios premios independentes, cada um com a sua semente (um "p" por premio, pela ordem)
  const premios = p
    .getAll("p")
    .filter((v) => v && v.length <= MAX_SEMENTE)
    .slice(0, MAX_PREMIOS);
  if (premios.length) saida.premios = premios;
  return saida;
}

export interface Inicial extends Partial<Campos> {
  /** #503: de quanto em quanto se numerou a rifa */
  passo?: string;
  premios?: string[];
  /** #500: só entraram estes números, que vieram na ligação */
  lista?: number[];
  /** a lista não coube na ligação: falta o ficheiro com esta impressão digital */
  pedida?: ProvaDaLista;
  /** a ligação está cortada ou foi mexida: não se usa nada dela */
  estragada?: boolean;
}

/** O que a ligação traz. Se diz que houve uma lista, ou se confirma tudo ou não se usa nada: nunca se sorteia entre outros números em silêncio. */
export function lerEndereco(pesquisa: string, fragmento: string): Inicial {
  const i = lerPesquisa(pesquisa);
  if (!ligacaoTemLista(pesquisa, fragmento)) return i;
  const prova = lerProva(new URLSearchParams(pesquisa).get("l"));
  const excluir = lerExcluir(i.x ?? "");
  const porSortear = !i.premios && !i.n && !i.s; // a lista vem do quadro de números (#502): falta sortear
  if (!prova || !excluir || !i.de || !i.ate || !(porSortear || i.premios || (i.n && i.s)))
    return { estragada: true };
  const refeita = pesquisaDoSorteio(
    Number(i.de),
    Number(i.ate),
    excluir,
    i.premios ?? (porSortear ? [] : [i.s ?? ""]),
    i.premios || porSortear ? undefined : Number(i.n),
    prova,
  );
  const lista = lerFragmento(fragmento, refeita, prova);
  if (lista === null || (porSortear && lista === "ficheiro")) return { estragada: true };
  return lista === "ficheiro" ? { ...i, pedida: prova } : { ...i, lista };
}

/**
 * A pesquisa do endereço que repete um sorteio, a partir dos valores já lidos e não do que está escrito nos campos («1e3» sai «1000»), para
 * `lerPesquisa` a aceitar sempre. Com `n` é uma só semente para todos os números; sem ele (B11.5) é um «p» por prémio, pela ordem.
 * A prova da lista (#500) e o «de quanto em quanto» (#503, só sem lista) vão à frente: uma ligação cortada continua a dizer que houve uma lista ou que faltam números.
 */
export function pesquisaDoSorteio(
  de: number,
  ate: number,
  excluir: Intervalo[],
  sementes: string[],
  n?: number,
  prova?: ProvaDaLista | null,
  passo: number | null = 1,
): string {
  const p = new URLSearchParams(prova ? { l: provaEmTexto(prova) } : {});
  if (!prova && passo && passo !== 1) p.set("ps", String(passo));
  p.set("de", String(de));
  p.set("ate", String(ate));
  if (n !== undefined) {
    p.set("n", String(n));
    p.set("s", (sementes[0] ?? "").trim());
  } else for (const s of sementes) p.append("p", s.trim());
  if (excluir.length) p.set("x", excluir.map(([a, b]) => (a === b ? `${a}` : `${a}-${b}`)).join(","));
  return `?${p.toString()}`;
}

/** O número de um campo; vazio não é 0 (`Number("")` é 0): é inválido, para o aviso aparecer. */
export const numeroDe = (v: string) => (v.trim() ? Number(v) : Number.NaN);

/**
 * O sorteio que está no ecrã, tudo num sítio só: os números que saíram, a lista que entrou (#500; null = entraram todos os do intervalo) e a
 * pesquisa e o fragmento do endereço (`?de=…#lista=…`) que o repetem, feitos com os valores que o deram.
 */
export interface Sorteado {
  numeros: number[];
  lista: (ProvaDaLista & { numeros: number[]; cabe: boolean }) | null;
  pesquisa: string;
  fragmento: string;
  vez: number; // muda a cada sorteio, para o mesmo resultado voltar a ser anunciado
  aqui: boolean; // sorteado a pedido neste aparelho, e não ao abrir uma ligação (#511)
}
