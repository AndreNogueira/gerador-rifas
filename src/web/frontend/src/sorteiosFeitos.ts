// Os sorteios feitos neste aparelho (#511): só no `localStorage`, os últimos 20, nunca vão ao servidor e nunca levam nomes de compradores.
// Armazenamento bloqueado, cheio ou estragado não parte o sorteio: a lista fica vazia ou mais curta.
import { MAX_QUANTOS } from "./sorteador";

export const CHAVE = "rifas.sorteios";
export const MAX_FEITOS = 20;

export interface SorteioFeito {
  /** quando se fez, em milissegundos */
  data: number;
  titulo: string;
  numeros: number[];
  /** a pesquisa e o fragmento da ligação (`?de=…#lista=…`) que repetem o sorteio; nunca um endereço completo */
  ligacao: string;
}

function valido(e: unknown): e is SorteioFeito {
  const s = e as SorteioFeito | null;
  return (
    !!s &&
    Number.isFinite(new Date(s.data).getTime()) &&
    typeof s.titulo === "string" &&
    typeof s.ligacao === "string" &&
    s.ligacao.startsWith("?") &&
    Array.isArray(s.numeros) &&
    s.numeros.length > 0 &&
    s.numeros.length <= MAX_QUANTOS &&
    s.numeros.every(Number.isSafeInteger)
  );
}

export function lerFeitos(): SorteioFeito[] {
  try {
    const g: unknown = JSON.parse(localStorage.getItem(CHAVE) ?? "[]");
    return Array.isArray(g) ? g.filter(valido).slice(0, MAX_FEITOS) : [];
  } catch {
    return [];
  }
}

/** Grava a lista; sem espaço, larga os mais antigos até caber. Devolve o que ficou mesmo gravado. */
function gravar(lista: SorteioFeito[]): SorteioFeito[] {
  for (let n = lista.length; n > 0; n--) {
    try {
      localStorage.setItem(CHAVE, JSON.stringify(lista.slice(0, n)));
      return lista.slice(0, n);
    } catch {
      /* cheio ou bloqueado */
    }
  }
  try {
    localStorage.removeItem(CHAVE);
  } catch {
    /* bloqueado */
  }
  return lerFeitos();
}

/** Junta um sorteio à frente. O mesmo (a mesma ligação) não se repete: fica onde estava, com a data de quando se fez. */
export function juntarFeito(novo: SorteioFeito): SorteioFeito[] {
  const lista = lerFeitos();
  if (lista.some((s) => s.ligacao === novo.ligacao))
    return novo.titulo ? mudarTitulo(novo.ligacao, novo.titulo) : lista;
  return gravar([novo, ...lista].slice(0, MAX_FEITOS));
}

/** O título pode ser escrito depois do sorteio. Não volta a juntar o que se apagou. */
export const mudarTitulo = (ligacao: string, titulo: string): SorteioFeito[] =>
  gravar(lerFeitos().map((s) => (s.ligacao === ligacao ? { ...s, titulo } : s)));

export const apagarFeito = (ligacao: string): SorteioFeito[] =>
  gravar(lerFeitos().filter((s) => s.ligacao !== ligacao));

export const apagarFeitos = (): SorteioFeito[] => gravar([]);

export const dataDeFeito = (ligacao: string): number | undefined =>
  lerFeitos().find((s) => s.ligacao === ligacao)?.data;
