// «Os meus guardados»: guardar e repor o template, os algarismos e as opções entre sessões, com nome, sem contas
// (docs/PLANO_GUARDADOS.md). Tudo fica só neste browser (IndexedDB) - nunca no servidor; o código opcional do
// servidor (api.ts: criarCodigoGuardado/obterCodigoGuardado) leva só as opções para outro aparelho, nunca ficheiros.
//
// Sempre explícito (botões «Guardar para a próxima vez» / «Os meus guardados»), nunca automático: por isso é uma
// base de dados à parte da memória automática e silenciosa do ficheiro dos algarismos (memoria.ts, «F4»), que
// continua a funcionar exatamente como antes.
import type { Campos } from "./api";

const BASE = "rifas-guardados";
const LOJA = "guardados";

export const MAX_NOME = 60; // carateres no nome de cada guardado (core.guardados.MAX_NOME, confirmado com o dono)
export const MAX_GUARDADOS = 20; // guardados por utilizador/dispositivo (core.guardados.MAX_GUARDADOS, idem)

/** As opções de um guardado - nunca ficheiros (espelha core.guardados.Guardado / web.modelos.GuardadoCampos). */
export interface OpcoesGuardado {
  nome_saida: string;
  inicio: string;
  fim: string;
  digitos: string;
  modo: Campos["modo"];
  por_ficheiro: string;
  papel: string;
  margem: string;
  prefixos: string;
  saltar: string;
  cor_serie: string;
  cor_numeros: string;
  por_pilha?: string; // falta num guardado antigo, que é «folha a folha»
  passo?: string; // idem: de 1 em 1
  sufixo?: string; // idem: nenhum
  verso?: string; // idem: sem verso
  // só nos guardados mais recentes: num antigo, sem eles, estes campos do formulário ficam como estão
  porfolha?: string;
  marcas?: string;
  picotada?: string; // falta num guardado antigo, que é «para cortar»
  logo_posicao?: string;
  logo_tamanho?: string;
  qr?: string;
  qr_posicao?: string;
  qr_tamanho?: string;
  qr_id?: string;
  barras?: string;
  assinatura?: string;
  preco?: string;
}

/** O campo do formulário a que corresponde cada opção. */
const CAMPO = {
  nome_saida: "nome",
  inicio: "inicio",
  fim: "fim",
  digitos: "digitos",
  modo: "modo",
  por_ficheiro: "max_ficheiro",
  papel: "papel",
  margem: "margem",
  prefixos: "prefixos",
  saltar: "saltar",
  cor_serie: "cor_serie",
  cor_numeros: "cor_numeros",
  por_pilha: "por_pilha",
  passo: "passo",
  sufixo: "sufixo",
  verso: "verso",
  porfolha: "porfolha",
  marcas: "marcas",
  picotada: "picotada",
  logo_posicao: "logo_posicao",
  logo_tamanho: "logo_tamanho",
  qr: "qr",
  qr_posicao: "qr_posicao",
  qr_tamanho: "qr_tamanho",
  qr_id: "qr_id",
  barras: "barras",
  assinatura: "assinatura",
  preco: "preco",
} as const satisfies Record<keyof OpcoesGuardado, keyof Campos>;

interface FicheiroGuardado {
  nome: string;
  tipo: string;
  dados: ArrayBuffer;
}

interface Registo {
  nome: string;
  atualizadoEm: number;
  opcoes: OpcoesGuardado;
  template: FicheiroGuardado | null;
  algarismos: FicheiroGuardado | null;
}

export interface InfoGuardado {
  nome: string;
  atualizadoEm: number;
}

export type ResultadoGuardar = "ok" | "nome_invalido" | "limite" | "indisponivel";

function abrir(): Promise<IDBDatabase | null> {
  return new Promise((resolver) => {
    try {
      if (typeof indexedDB === "undefined") return resolver(null);
      const pedido = indexedDB.open(BASE, 1);
      pedido.onupgradeneeded = () => pedido.result.createObjectStore(LOJA, { keyPath: "nome" });
      pedido.onsuccess = () => resolver(pedido.result);
      pedido.onerror = () => resolver(null);
      pedido.onblocked = () => resolver(null);
    } catch {
      resolver(null);
    }
  });
}

async function usar<T>(
  modo: IDBTransactionMode,
  fazer: (loja: IDBObjectStore) => IDBRequest<T>,
): Promise<T | null> {
  const bd = await abrir();
  if (!bd) return null;
  try {
    return await new Promise<T | null>((resolver) => {
      const pedido = fazer(bd.transaction(LOJA, modo).objectStore(LOJA));
      pedido.onsuccess = () => resolver(pedido.result);
      pedido.onerror = () => resolver(null);
    });
  } catch {
    return null;
  } finally {
    bd.close();
  }
}

async function paraFicheiroGuardado(f: File | null): Promise<FicheiroGuardado | null> {
  if (!f) return null;
  return { nome: f.name, tipo: f.type, dados: await f.arrayBuffer() };
}

function deFicheiroGuardado(f: FicheiroGuardado | null | undefined): File | null {
  if (!f || typeof f.nome !== "string" || Object.prototype.toString.call(f.dados) !== "[object ArrayBuffer]")
    return null; // sem instanceof: o ArrayBuffer pode vir de outro contexto (testes)
  return new File([f.dados], f.nome, { type: f.tipo });
}

/** A lista (nome + data), mais recente primeiro. [] se não houver nenhum ou o IndexedDB estiver indisponível. */
export async function listar(): Promise<InfoGuardado[]> {
  const todos = await usar<Registo[]>("readonly", (l) => l.getAll());
  if (!todos) return [];
  return todos
    .map((r) => ({ nome: r.nome, atualizadoEm: r.atualizadoEm }))
    .sort((a, b) => b.atualizadoEm - a.atualizadoEm);
}

/**
 * Guarda (ou substitui, pelo nome) um guardado novo. `nome` sem espaços nas pontas, não vazio, até MAX_NOME
 * carateres; `"limite"` se a lista já tem MAX_GUARDADOS e o nome é novo; `"indisponivel"` sem IndexedDB
 * (navegação privada, bloqueado) ou se a escrita falhar por outro motivo (p.ex. sem espaço).
 */
export async function guardar(
  nome: string,
  opcoes: OpcoesGuardado,
  template: File | null,
  algarismos: File | null,
): Promise<ResultadoGuardar> {
  const limpo = nome.trim();
  if (!limpo || limpo.length > MAX_NOME) return "nome_invalido";
  const existentes = await listar();
  const jaExiste = existentes.some((g) => g.nome === limpo);
  if (!jaExiste && existentes.length >= MAX_GUARDADOS) return "limite";
  const registo: Registo = {
    nome: limpo,
    atualizadoEm: Date.now(),
    opcoes,
    template: await paraFicheiroGuardado(template),
    algarismos: await paraFicheiroGuardado(algarismos),
  };
  const r = await usar("readwrite", (l) => l.put(registo));
  return r !== null ? "ok" : "indisponivel";
}

/** As opções e os ficheiros de um guardado (os ficheiros são `null` se nunca se chegaram a guardar), ou `null`. */
export async function obter(
  nome: string,
): Promise<{ opcoes: OpcoesGuardado; template: File | null; algarismos: File | null } | null> {
  const r = await usar<Registo | undefined>("readonly", (l) => l.get(nome));
  if (!r) return null;
  return {
    opcoes: r.opcoes,
    template: deFicheiroGuardado(r.template),
    algarismos: deFicheiroGuardado(r.algarismos),
  };
}

export async function apagar(nome: string): Promise<void> {
  await usar("readwrite", (l) => l.delete(nome));
}

/** O que vai para o servidor num código: tudo menos o texto do verso, que pode ter contactos. */
export function opcoesDoCodigo({ verso: _, ...resto }: OpcoesGuardado): Omit<OpcoesGuardado, "verso"> {
  return resto;
}

/** As opções de `Campos` que um guardado leva consigo (nunca o template/algarismos: esses vêm à parte). */
export function opcoesDosCampos(c: Campos): OpcoesGuardado {
  return Object.fromEntries(
    Object.entries(CAMPO).map(([opcao, campo]) => [opcao, c[campo]]),
  ) as unknown as OpcoesGuardado;
}

/** Os campos do formulário que o guardado define (e só esses). */
export function camposDasOpcoes(o: OpcoesGuardado): Partial<Campos> {
  const campos: Record<string, string> = {};
  for (const [opcao, campo] of Object.entries(CAMPO)) {
    const valor: unknown = o[opcao as keyof OpcoesGuardado];
    if (typeof valor === "string") campos[campo] = valor;
  }
  // um guardado com QR anterior ao identificador é de uma rifa sem ele: não pode ficar o que estava no formulário
  if (campos.qr !== undefined && campos.qr_id === undefined) campos.qr_id = "";
  campos.passo ??= "1";
  campos.sufixo ??= "";
  campos.verso ??= "";
  campos.picotada ??= "";
  campos.por_pilha ??= ""; // anterior à ordem dos números: folha a folha, esteja o formulário como estiver
  return campos as Partial<Campos>;
}
