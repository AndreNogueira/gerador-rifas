import { useCallback, useEffect, useRef, useState } from "react";
import { api, type Calculo, type Campos, type Sessao } from "./api";
import { useI18n } from "./i18n";
import { identificadorValido } from "./identificador";
import { lerPasso } from "./passo";
import { galeriaNoEndereco, semPrefixo } from "./rota";

export const PAPEIS = ["A4", "A3", "A5", "Letter", "Legal"] as const;

/** As folhas já picotadas (`core.picotadas.FORMATOS`): medidas do cartão em mm e quantos leva a folha. */
export const PICOTADAS = [
  { id: "a4-85x54", w: 85, h: 54, n: 10, papel: "A4", talao: false },
  { id: "a4-148x105", w: 148.5, h: 105, n: 4, papel: "A4", talao: false },
  { id: "carta-140x43", w: 139.7, h: 43.2, n: 10, papel: "Letter", talao: true },
  { id: "carta-51x89", w: 50.8, h: 88.9, n: 10, papel: "Letter", talao: false },
] as const;

/** Carateres do texto do verso (`core.verso.MAX_TEXTO`). */
export const MAX_VERSO = 600;

/** Os valores iniciais são os da app Windows. */
export const PADRAO: Campos = {
  nome: "",
  inicio: "1",
  fim: "1000",
  digitos: "4",
  modo: "varios",
  max_ficheiro: "300",
  papel: "A4",
  margem: "5",
  porfolha: "",
  prefixos: "",
  saltar: "",
  passo: "1",
  sufixo: "",
  verso: "",
  cor_serie: "",
  por_pilha: "",
  marcas: "",
  picotada: "",
  desvio_x: "",
  desvio_y: "",
  logo_posicao: "",
  logo_tamanho: "25",
  cor_numeros: "",
  qr: "",
  qr_posicao: "",
  qr_tamanho: "28",
  qr_id: "",
  barras: "",
  assinatura: "",
  preco: "",
};

// O que se lembra entre visitas. NUNCA o nome dos ficheiros (cada rifa tem o seu) nem os algarismos/folha (vêm do template).
const LEMBRAR = [
  "inicio",
  "fim",
  "modo",
  "max_ficheiro",
  "papel",
  "margem",
  "picotada",
  "desvio_x",
  "desvio_y",
] as const;
const CHAVE = "rifas.campos";

function lembrados(): Partial<Campos> {
  try {
    const d = JSON.parse(localStorage.getItem(CHAVE) ?? "{}") as Record<string, unknown>;
    const saida: Record<string, string> = {};
    for (const k of LEMBRAR) {
      const v = d[k];
      if (typeof v === "string" && v.length <= 20) saida[k] = v;
    }
    if (saida.modo !== undefined && saida.modo !== "varios" && saida.modo !== "unico") delete saida.modo;
    return saida as Partial<Campos>;
  } catch {
    return {};
  }
}

// Ao recarregar a página o template continua carregado: os campos TODOS têm de continuar também, senão gera-se outra coisa sem se dar por isso
// (issue #295). Ficam só neste separador (`sessionStorage`), com o id da sessão a que pertencem.
const CHAVE_DA_SESSAO = "rifas.campos.sessao";
const MAX_VALOR = 1000; // mais do que qualquer campo aceita

interface CamposDaSessao {
  sessao: string;
  /** A `chaveTemplate` do template a que os algarismos e as rifas por folha dizem respeito. */
  template: string;
  campos: Partial<Campos>;
}

/** Os campos que este separador guardou para a sessão `id`; `null` se são de outra (ou não há nenhuns). */
function camposDaSessao(id: string): CamposDaSessao | null {
  try {
    const d = JSON.parse(sessionStorage.getItem(CHAVE_DA_SESSAO) ?? "null") as CamposDaSessao | null;
    if (d?.sessao !== id || !d.campos) return null;
    const campos: Record<string, string> = {};
    for (const k of Object.keys(PADRAO)) {
      const v: unknown = d.campos[k as keyof Campos];
      if (typeof v === "string" && v.length <= MAX_VALOR) campos[k] = v;
    }
    if (campos.modo !== "varios" && campos.modo !== "unico") delete campos.modo;
    return { sessao: id, template: String(d.template), campos: campos as Partial<Campos> };
  } catch {
    return null;
  }
}

/** Os campos que vão na ligação para partilhar (nunca ficheiros; os algarismos e a folha vêm do template). */
const NA_LIGACAO = {
  de: "inicio",
  ate: "fim",
  modo: "modo",
  max: "max_ficheiro",
  papel: "papel",
  margem: "margem",
  nome: "nome",
  pre: "prefixos",
  saltar: "saltar",
  cor: "cor_serie",
  pi: "por_pilha",
  ps: "passo",
  suf: "sufixo",
  mc: "marcas",
  pc: "picotada",
  cn: "cor_numeros",
  qr: "qr",
  qi: "qr_id",
  cb: "barras",
} as const satisfies Record<string, keyof Campos>;

/** A ligação (`/?de=1&ate=100&…`) que repõe estes valores noutro browser. `base` = o endereço do site, com barra final. */
export function ligacaoDosCampos(campos: Campos, base: string): string {
  const p = new URLSearchParams();
  for (const [curto, campo] of Object.entries(NA_LIGACAO)) {
    const v = campos[campo as keyof Campos];
    const deSempre = campo === "passo" && v.trim() === "1";
    if (v !== "" && !deSempre && (campo !== "qr_id" || campos.qr === "1")) p.set(curto, v);
  }
  // o texto do verso pode ter contactos: vai depois do «#», que o browser não envia ao servidor
  const verso = campos.verso.trim() ? `#v=${encodeURIComponent(campos.verso)}` : "";
  return `${base}?${p.toString()}${verso}`;
}

/** Lê uma ligação partilhada: só valores que o formulário aceitaria; tudo o resto ignora-se (o servidor valida outra vez). */
export function camposDaLigacao(pesquisa: string, ancora = ""): Partial<Campos> {
  const p = new URLSearchParams(pesquisa);
  const saida: Partial<Campos> = {};
  const numero = (v: string | null, max: number) =>
    v !== null && /^\d{1,9}$/.test(v) && v.length <= max ? v : null;
  const de = numero(p.get("de"), 9);
  const ate = numero(p.get("ate"), 9);
  const maximo = numero(p.get("max"), 9);
  const margem = numero(p.get("margem"), 3);
  if (de) saida.inicio = de;
  if (ate) saida.fim = ate;
  if (maximo) saida.max_ficheiro = maximo;
  if (margem) saida.margem = margem;
  const modo = p.get("modo");
  if (modo === "varios" || modo === "unico") saida.modo = modo;
  const papel = p.get("papel");
  if (papel && (PAPEIS as readonly string[]).includes(papel)) saida.papel = papel;
  const prefixos = p.get("pre");
  if (prefixos && /^[A-Za-z .\-/,]{1,120}$/.test(prefixos)) saida.prefixos = prefixos;
  const saltar = p.get("saltar");
  if (saltar && /^[0-9 ,-]{1,300}$/.test(saltar)) saida.saltar = saltar;
  const passo = p.get("ps");
  if (passo && lerPasso(passo)) saida.passo = passo;
  const sufixo = p.get("suf");
  if (sufixo && /^[A-Za-z .\-/]{1,6}$/.test(sufixo)) saida.sufixo = sufixo;
  if (p.get("cor") === "1") saida.cor_serie = "1";
  if (p.get("pi") === "1") saida.por_pilha = "1";
  if (p.get("mc") === "1") saida.marcas = "1";
  const picotada = p.get("pc");
  if (picotada && PICOTADAS.some((f) => f.id === picotada)) saida.picotada = picotada;
  if (p.get("qr") === "1") {
    saida.qr = "1";
    const qi = p.get("qi"); // a mesma rifa leva o mesmo identificador; uma ligação antiga não o traz e fica sem ele
    if (qi && identificadorValido(qi)) saida.qr_id = qi;
  }
  if (p.get("cb") === "1") saida.barras = "1";
  const cn = p.get("cn");
  if (cn && /^#[0-9A-Fa-f]{6}$/.test(cn)) saida.cor_numeros = cn.toUpperCase();
  const nome = p.get("nome");
  if (nome && nome.length <= 80 && [...nome].every((c) => c >= " " && c !== "<" && c !== ">"))
    saida.nome = nome; // sem controlo nem HTML
  const verso = new URLSearchParams(ancora.replace(/^#/, "")).get("v");
  if (verso?.trim() && verso.length <= MAX_VERSO && [...verso].every((c) => c >= " " || c === "\n"))
    saida.verso = verso;
  return saida;
}

/** O que a ligação trouxe, lido uma única vez ao arrancar (e logo apagado do endereço). */
function daLigacaoDeArranque(): Partial<Campos> {
  try {
    if (semPrefixo(window.location.pathname) !== "/criar" || !window.location.search) return {};
    const campos = camposDaLigacao(window.location.search, window.location.hash);
    // o desenho pedido fica: é o gerador, que só se carrega a seguir, quem o lê e apaga
    const galeria = galeriaNoEndereco();
    const resto = galeria ? `?${new URLSearchParams({ galeria })}` : "";
    window.history.replaceState(null, "", window.location.pathname + resto);
    return campos;
  } catch {
    return {};
  }
}

export interface Formulario {
  campos: Campos;
  /** O painel da folha e o resumo, calculados pelo servidor (null até chegar o primeiro). */
  calculo: Calculo | null;
  mudar: (campo: keyof Campos, valor: string) => void;
  /**
   * Repõe de uma vez os valores de um guardado. `sessao` = a que está carregada (com os ficheiros do guardado, se os tinha): o template dela já
   * não volta a pôr os seus algarismos nem a folha. Sem template, esses dois ficam à espera do primeiro que se carregar.
   */
  repor: (valores: Partial<Campos>, sessao: Sessao | null) => void;
  /** «Limpar tudo»: volta aos valores iniciais. */
  reiniciar: () => void;
}

/** O que distingue um template de outro ("" = nenhum que se leia). */
const chaveDoTemplate = (s: Sessao | null): string =>
  s?.info ? `${s.template.nome}|${s.info.primeiro}|${s.info.n_campos}` : "";

export function useFormulario(
  sessao: Sessao | null,
  ativo: boolean,
  aoFalhar: (e: unknown, sid: string) => void,
  aoResponder: (sid: string) => void,
  /** Quantas linhas tem a lista de textos (#507); 0 = não há lista. */
  linhas = 0,
): Formulario {
  const { lingua } = useI18n();
  const [daLigacao] = useState(daLigacaoDeArranque);
  const [campos, setCampos] = useState<Campos>(() => ({ ...PADRAO, ...lembrados(), ...daLigacao }));
  const [calculo, setCalculo] = useState<Calculo | null>(null);
  const visto = useRef(""); // só se esquece em «Limpar tudo»: se a sessão se perder, o mesmo template volta sem trocar o que se escreveu (issue #443)
  const porRepor = useRef(Object.keys(daLigacao).length === 0); // uma ligação partilhada ganha ao que este separador tinha
  const aEspera = useRef<Partial<Campos>>({}); // de um guardado sem template: os algarismos e a folha para o que se carregar a seguir
  const mexidos = useRef<Partial<Campos>>({}); // o que a pessoa escreveu antes de a sessão chegar: não se lhe troca

  useEffect(() => {
    try {
      localStorage.setItem(CHAVE, JSON.stringify(Object.fromEntries(LEMBRAR.map((k) => [k, campos[k]]))));
    } catch {
      /* sem armazenamento */
    }
  }, [campos]);

  const id = sessao?.sessao;
  const chaveTemplate = chaveDoTemplate(sessao);

  // Recarregou-se a página e o servidor devolveu a mesma sessão: repõe os campos. Só na primeira sessão do separador.
  useEffect(() => {
    if (!id || !porRepor.current) return;
    porRepor.current = false;
    const guardados = camposDaSessao(id);
    if (!guardados) return;
    visto.current = guardados.template; // o mesmo template: os algarismos e a folha mudados à mão ficam como estavam
    setCampos((c) => ({ ...c, ...guardados.campos, ...mexidos.current }));
  }, [id]);

  useEffect(() => {
    if (!id) return;
    try {
      const d: CamposDaSessao = { sessao: id, template: visto.current, campos };
      sessionStorage.setItem(CHAVE_DA_SESSAO, JSON.stringify(d));
    } catch {
      /* sem armazenamento */
    }
  }, [id, campos]);

  // Template novo: os algarismos passam a ser os do desenho (0001 -> 4) e a folha volta ao máximo.
  const digitos = sessao?.info?.digitos;
  useEffect(() => {
    if (chaveTemplate && chaveTemplate !== visto.current) {
      visto.current = chaveTemplate;
      const guardados = aEspera.current;
      aEspera.current = {};
      setCampos((c) => ({ ...c, digitos: String(digitos), porfolha: "", ...guardados }));
    }
  }, [chaveTemplate, digitos]);

  // O resumo e a folha recalculam-se a cada alteração (com uma pequena espera para não pedir a cada tecla).
  const gatilho = `${lingua}|${chaveTemplate}`; // outra língua ou outro template: o texto e os bilhetes por página mudam
  useEffect(() => {
    // fora de "/criar" (a landing, o tutorial, ...) o resumo não aparece em lado nenhum: pedir à mesma só atrasava
    // essas páginas (era o pedido mais longo da carga — issue #225)
    if (!id || !gatilho || !ativo) return;
    const controlo = new AbortController();
    const espera = setTimeout(() => {
      api
        .calcular(id, campos, controlo.signal, linhas)
        .then((c) => {
          setCalculo(c);
          aoResponder(id);
        })
        .catch((e) => aoFalhar(e, id)); // um cálculo perdido não é um erro (o seguinte corrige), mas a sessão pode já não existir
    }, 250);
    return () => {
      clearTimeout(espera);
      controlo.abort();
    };
  }, [id, campos, gatilho, ativo, aoFalhar, aoResponder, linhas]);

  const mudar = useCallback((campo: keyof Campos, valor: string) => {
    if (porRepor.current) mexidos.current = { ...mexidos.current, [campo]: valor };
    if (campo in aEspera.current) aEspera.current = { ...aEspera.current, [campo]: valor };
    setCampos((c) => ({ ...c, [campo]: valor }));
  }, []);
  const repor = useCallback((valores: Partial<Campos>, s: Sessao | null) => {
    porRepor.current = false;
    const chave = chaveDoTemplate(s);
    const novo = chave !== "" && chave !== visto.current;
    visto.current = chave;
    aEspera.current = {};
    if (!chave)
      for (const k of ["digitos", "porfolha"] as const)
        if (valores[k] !== undefined) aEspera.current[k] = valores[k];
    const doTemplate = novo ? { digitos: String(s?.info?.digitos), porfolha: "" } : {};
    setCampos((c) => ({ ...c, ...doTemplate, ...valores }));
  }, []);
  const reiniciar = useCallback(() => {
    porRepor.current = false;
    aEspera.current = {};
    visto.current = "";
    // o desvio é da impressora deste aparelho (#505): não se apaga com o resto
    setCampos((c) => ({ ...PADRAO, desvio_x: c.desvio_x, desvio_y: c.desvio_y }));
  }, []);
  return { campos, calculo, mudar, repor, reiniciar };
}
