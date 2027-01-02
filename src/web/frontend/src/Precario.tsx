import { type MouseEvent, useCallback, useEffect, useMemo, useRef, useState } from "react";
import { api, mesAtual, type PedidoPrecario, type PrecarioCatalogo } from "./api";
import { CHAVE_LIGACAO_PRECARIO } from "./Cartaz";
import { CoresELogo } from "./CoresELogo";
import { CriarCombo } from "./CriarCombo";
import { guardarBlob, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { Etiquetas } from "./Etiquetas";
import { MAX_ORIGINAL_MB, prepararFoto } from "./foto";
import { IconesArtigo, Miniatura } from "./IconesArtigo";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { Back, LigacaoParaRifas } from "./paginas";
import { AvisoRascunhoAnterior, useRascunhoAnterior } from "./RascunhoAnterior";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";
import { enderecoPublico } from "./rota";
import { Vales } from "./Vales";

/** Uma linha do preçário: um artigo do catálogo (`artigo`) ou um texto livre (`nome`); `preco` é o que a pessoa escreveu. */
interface Linha {
  chave: string;
  artigo: string;
  nome: string;
  categoria: string;
  emoji: string;
  preco: string;
  /** O segundo preço (só com «dois tamanhos»); os rascunhos antigos não o têm. */
  preco2?: string;
  /** A foto própria (`data:image/…`, já reduzida): só vive nesta página (nem no rascunho nem na ligação partilhada). */
  foto?: string;
  /** Os artigos de um combo (2 a 4 ids do catálogo); a linha não tem `artigo`. */
  combo?: string[];
}

interface Estado {
  ocasiao: string;
  desenho: string;
  linhas: Linha[];
  titulo: string;
  subtitulo: string;
  rodape: string;
  pais: string;
  moeda: string;
  inventada: boolean;
  invNome: string;
  invAntes: boolean;
  invCasas: number;
  formato: string;
  orientacao: string;
  colunas: number;
  imagens: boolean;
  /** Dois preços por artigo e os nomes das duas colunas (vazios = os da língua). */
  tamanhos: boolean;
  rotulo1: string;
  rotulo2: string;
  /** As cores mudadas (principal, destaque, papel; vazio = a do desenho). */
  cores: string[];
  /** O logótipo (`data:image/…`, já reduzido): só vive nesta página (nem no rascunho nem na ligação partilhada). */
  logo?: string;
  logoLugar: string;
}

const CHAVE = "rifas.precario";
const ATRASO_MS = 450;

const semAcentos = (s: string) => s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();

/** O país da região do idioma do browser (`en-GB` → GB) se for um que conhecemos; senão o que o servidor sugere para a língua. Nada vai ao servidor. */
export function paisDoBrowser(paises: Record<string, string>, padrao: string): string {
  try {
    const r = new Intl.Locale(navigator.language).region;
    if (r && paises[r]) return r;
  } catch {
    /* sem Intl.Locale */
  }
  return padrao;
}

function nomeDoPais(codigo: string, lingua: string): string {
  try {
    return new Intl.DisplayNames([lingua], { type: "region" }).of(codigo) ?? codigo;
  } catch {
    return codigo;
  }
}

/** As imagens que o catálogo oferece a cada artigo (a 1.ª é a de omissão). */
function iconesDosArtigos(cat: PrecarioCatalogo): Map<string, string[]> {
  return new Map(cat.categorias.flatMap((c) => c.artigos.map((a) => [a.id, a.icones] as const)));
}

/** A imagem escolhida para um artigo, só se o catálogo a oferece (um rascunho ou uma ligação antigos podem trazer outra): senão fica a de omissão (vazio). */
function iconeValido(icones: Map<string, string[]>, artigo: string, emoji: string): string {
  return artigo && emoji && icones.get(artigo)?.includes(emoji) ? emoji : artigo ? "" : emoji;
}

/** Os artigos que um combo pode ter: também os que a língua não oferece (o combo mantém-se ao mudar de língua ou ao abrir). */
const idsDosCombos = (cat: PrecarioCatalogo) =>
  new Set([...cat.categorias.flatMap((c) => c.artigos), ...(cat.fora ?? [])].map((a) => a.id));

/** Um combo guardado que ainda serve: 2 a 4 artigos diferentes que o catálogo conhece. */
function comboValido(c: unknown, ids: Set<string>): boolean {
  return (
    Array.isArray(c) &&
    c.length >= 2 &&
    c.length <= 4 &&
    new Set(c).size === c.length &&
    c.every((a) => typeof a === "string" && ids.has(a))
  );
}

/** O estado de partida: o rascunho do browser se existir e servir, senão a ocasião sugerida para o mês (ou a festa popular). */
export function estadoInicial(cat: PrecarioCatalogo, mes: number, guardado: unknown): Estado {
  const ids = new Set(cat.categorias.flatMap((c) => c.artigos.map((a) => a.id)));
  const icones = iconesDosArtigos(cat);
  const g = (guardado ?? {}) as Partial<Estado> & { tituloDaOcasiao?: boolean };
  if (g && Array.isArray(g.linhas) && g.linhas.length > 0 && typeof g.titulo === "string") {
    const linhas = g.linhas.filter(
      (l): l is Linha =>
        !!l &&
        typeof l.chave === "string" &&
        typeof l.preco === "string" &&
        typeof l.nome === "string" &&
        (!l.artigo || ids.has(l.artigo)) &&
        (!l.combo || comboValido(l.combo, idsDosCombos(cat))),
    );
    if (linhas.length > 0)
      return {
        ...base(cat, mes),
        ...g,
        // o título que ninguém mudou segue a língua
        titulo: (g.tituloDaOcasiao ? nomeDaOcasiao(cat, g.ocasiao) : undefined) ?? g.titulo,
        tituloDaOcasiao: undefined,
        cores: coresValidas(g.cores),
        logo: undefined, // o logótipo nunca fica no rascunho
        linhas: linhas.map((l) => ({ ...l, emoji: iconeValido(icones, l.artigo, l.emoji) })),
      } as Estado;
  }
  return base(cat, mes);
}

const PRECO_TETO = 10_000_000; // `core/moeda.py::MAX_VALOR`

/**
 * O que se escreveu não é um preço para o servidor (`core/moeda.py::valor_de_texto`): sem algarismos, com «-» ou grande demais. Em branco serve.
 * Nunca recusa o que ele aceita: quando a língua decide se um separador é de milhares, conta-se o valor mais pequeno.
 */
export function precoInvalido(texto: string): boolean {
  const t = texto.trim();
  if (!t) return false;
  if (t.includes("-") || !/\p{Nd}/u.test(t)) return true;
  const n = t.replace(/[^\p{Nd}.,]/gu, "");
  const ultimo = Math.max(n.lastIndexOf(","), n.lastIndexOf("."));
  const doisSeparadores = n.includes(",") && n.includes(".");
  const soMilhares = !doisSeparadores && ultimo >= 0 && n.indexOf(n[ultimo] as string) !== ultimo;
  const inteiros = ultimo < 0 || soMilhares ? n : n.slice(0, ultimo);
  return Number(inteiros.replace(/[.,]/g, "")) >= PRECO_TETO;
}

/** Os milésimos de um preço como o texto que se escreve na língua (sem milhares): 1500 → «1,5» em português. */
function textoDoPreco(milesimos: unknown, lingua: string): string {
  if (typeof milesimos !== "number" || !Number.isFinite(milesimos)) return "";
  return (milesimos / 1000).toLocaleString(lingua, { useGrouping: false, maximumFractionDigits: 3 });
}

/** O estado de um preçário partilhado (`para_dict` do servidor); `null` se não se reconhece. Só se aproveita o que a página conhece. */
export function estadoDePartilha(
  cat: PrecarioCatalogo,
  antes: Estado,
  d: unknown,
  lingua: string,
): Estado | null {
  const p = d as Record<string, unknown> | null;
  if (!p || typeof p !== "object" || !Array.isArray(p.linhas) || p.linhas.length === 0) return null;
  const ids = new Set(cat.categorias.flatMap((c) => c.artigos.map((a) => a.id)));
  const icones = iconesDosArtigos(cat);
  const texto = (v: unknown) => (typeof v === "string" ? v : "");
  const linhas: Linha[] = [];
  p.linhas.forEach((x: unknown, i: number) => {
    const l = (x ?? {}) as Record<string, unknown>;
    const artigo = texto(l.artigo);
    if (artigo && !ids.has(artigo)) return;
    const combo = Array.isArray(l.combo) && l.combo.length > 0 ? (l.combo as string[]) : undefined;
    if (combo && !comboValido(combo, idsDosCombos(cat))) return;
    linhas.push({
      ...(combo ? { combo } : {}),
      chave: artigo || (combo ? `m${i}` : `c${i}`),
      artigo,
      nome: texto(l.nome),
      categoria: texto(l.categoria),
      emoji: iconeValido(icones, artigo, texto(l.emoji)),
      preco: textoDoPreco(l.preco, lingua),
      preco2: textoDoPreco(l.preco2, lingua),
    });
  });
  if (linhas.length === 0) return null;
  const m = (p.moeda ?? {}) as Record<string, unknown>;
  const inventada = texto(m.nome).trim() !== "";
  const codigo = texto(m.codigo);
  const pais =
    !inventada && codigo
      ? cat.paises[antes.pais] === codigo
        ? antes.pais
        : (Object.keys(cat.paises).find((k) => cat.paises[k] === codigo) ?? antes.pais)
      : antes.pais;
  const rotulos = Array.isArray(p.rotulos) ? p.rotulos : [];
  return {
    ...antes,
    ocasiao: "",
    desenho: texto(p.desenho) || antes.desenho,
    linhas,
    titulo: texto(p.titulo),
    subtitulo: texto(p.subtitulo),
    rodape: texto(p.rodape),
    pais,
    moeda: !inventada && codigo ? codigo : (cat.paises[pais] ?? antes.moeda),
    inventada,
    invNome: inventada ? texto(m.nome) : "",
    invAntes: m.antes === true,
    invCasas: typeof m.decimais === "number" ? m.decimais : 0,
    formato: texto(p.formato) || "A4",
    orientacao: texto(p.orientacao) || "vertical",
    colunas: typeof p.colunas === "number" ? p.colunas : 0,
    imagens: p.imagens !== false,
    tamanhos: p.tamanhos === true,
    rotulo1: texto(rotulos[0]),
    rotulo2: texto(rotulos[1]),
    cores: coresValidas(p.cores),
    logo: undefined,
    logoLugar: texto(p.logo_lugar) || "esquerda",
  };
}

/** O preçário como vem ao escolher uma ocasião (sem dizer qual, a do mês), antes de a pessoa mexer em nada. */
function base(cat: PrecarioCatalogo, mes: number, ocasiao = ""): Estado {
  const oc =
    cat.ocasioes.find((o) => o.id === ocasiao) ??
    cat.ocasioes.find((o) => o.id === cat.sugerida) ??
    cat.ocasioes.find((o) => o.meses.includes(mes)) ??
    cat.ocasioes[0];
  const nome = oc?.titulo ?? oc?.nome ?? "";
  return {
    ocasiao: oc?.id ?? "",
    desenho: oc?.desenho ?? "quermesse",
    linhas: (oc?.artigos ?? []).map((a) => ({
      chave: a,
      artigo: a,
      nome: "",
      categoria: "",
      emoji: "",
      preco: "",
    })),
    titulo: nome.slice(0, cat.limites.titulo),
    subtitulo: "",
    rodape: "",
    pais: paisDoBrowser(cat.paises, cat.pais),
    moeda: cat.paises[paisDoBrowser(cat.paises, cat.pais)] ?? cat.moeda,
    inventada: false,
    invNome: "",
    invAntes: false,
    invCasas: 0,
    formato: "A4",
    orientacao: "vertical",
    colunas: 0,
    imagens: true,
    tamanhos: false,
    rotulo1: "",
    rotulo2: "",
    cores: ["", "", ""],
    logoLugar: "esquerda",
  };
}

/** O estado inteiro num só texto, para comparar (as linhas antigas não têm todos os campos). */
const assinatura = (e: Estado) =>
  JSON.stringify({
    ...e,
    logo: e.logo || undefined,
    linhas: e.linhas.map((l) => [
      ...[l.artigo, l.nome, l.categoria, l.emoji, l.preco, l.preco2 ?? "", l.foto ?? ""],
      l.combo ?? [],
    ]),
  });

/** O título que uma ocasião traz neste catálogo; `undefined` se ele não a tem. */
function nomeDaOcasiao(cat: PrecarioCatalogo, id?: string): string | undefined {
  const o = cat.ocasioes.find((x) => x.id === id);
  return o && (o.titulo ?? o.nome).slice(0, cat.limites.titulo);
}

/** O preçário quando o catálogo muda de língua: o que ninguém mexeu passa todo para a nova; no resto, só o título que ainda era o da ocasião. */
function naNovaLingua(antigo: PrecarioCatalogo, cat: PrecarioCatalogo, mes: number, e: Estado): Estado {
  if (!temTrabalho(antigo, mes, e)) return base(cat, mes, e.ocasiao);
  const ids = new Set(cat.categorias.flatMap((x) => x.artigos.map((a) => a.id)));
  const novo = e.titulo === nomeDaOcasiao(antigo, e.ocasiao) ? nomeDaOcasiao(cat, e.ocasiao) : undefined;
  // um artigo de uma região que a língua nova não vê sai
  return { ...e, titulo: novo ?? e.titulo, linhas: e.linhas.filter((l) => !l.artigo || ids.has(l.artigo)) };
}

/** O que fica neste browser: tudo menos as fotos e o logótipo (e a nota de que o título é o da ocasião, para seguir a língua). */
const paraGuardar = (cat: PrecarioCatalogo, e: Estado): Estado & { tituloDaOcasiao?: boolean } => ({
  ...e,
  tituloDaOcasiao: e.titulo === nomeDaOcasiao(cat, e.ocasiao) || undefined,
  logo: undefined,
  linhas: e.linhas.map(({ foto: _foto, ...resto }) => resto),
});

/** A pessoa mudou alguma coisa além de escolher a ocasião? */
export const temTrabalho = (cat: PrecarioCatalogo, mes: number, e: Estado) =>
  assinatura(e) !== assinatura(base(cat, mes, e.ocasiao));

/** Outra ocasião: trocam-se só os artigos sugeridos em que a pessoa não pôs preço nem foto (nunca se perdem os outros, nem os textos livres e combos). */
export function trocarOcasiao(cat: PrecarioCatalogo, e: Estado, id: string): Estado {
  const o = cat.ocasioes.find((x) => x.id === id);
  if (!o) return e;
  const anteriores = new Map(e.linhas.filter((l) => l.artigo).map((l) => [l.artigo, l]));
  const comTrabalho = (l: Linha | undefined) => !!l && !!(l.preco.trim() || l.preco2?.trim() || l.foto);
  const mantidas = e.linhas.filter((l) => !l.artigo || (comTrabalho(l) && !o.artigos.includes(l.artigo)));
  // a lista tem um limite: se não couber tudo, ficam de fora sugestões novas
  let espaco =
    cat.limites.linhas - mantidas.length - o.artigos.filter((a) => comTrabalho(anteriores.get(a))).length;
  const sugeridas = o.artigos
    .filter((a) => comTrabalho(anteriores.get(a)) || espaco-- > 0)
    .map((a) => anteriores.get(a) ?? { chave: a, artigo: a, nome: "", categoria: "", emoji: "", preco: "" });
  const nomeAntigo = nomeDaOcasiao(cat, e.ocasiao) ?? "";
  return {
    ...e,
    ocasiao: id,
    desenho: o.desenho,
    cores: ["", "", ""],
    linhas: [...sugeridas, ...mantidas],
    titulo: !e.titulo.trim() || e.titulo === nomeAntigo ? (nomeDaOcasiao(cat, id) ?? e.titulo) : e.titulo,
  };
}

/** As três cores de um rascunho ou de uma ligação (`#rrggbb` ou vazio); qualquer outra coisa volta às cores do desenho. */
function coresValidas(v: unknown): string[] {
  return Array.isArray(v) &&
    v.length === 3 &&
    v.every((c) => typeof c === "string" && /^(#[0-9a-fA-F]{6})?$/.test(c))
    ? (v as string[])
    : ["", "", ""];
}

export function pedidoDoEstado(e: Estado, padroes: [string, string] = ["P", "G"]): PedidoPrecario {
  return {
    linhas: e.linhas.map((l) => ({
      artigo: l.artigo,
      nome: l.artigo ? "" : l.nome,
      preco: l.preco.trim(),
      preco2: e.tamanhos ? (l.preco2 ?? "").trim() : "",
      ...(l.foto ? { foto: l.foto } : {}),
      ...(l.combo?.length ? { combo: l.combo } : {}),
      categoria: l.artigo ? "" : l.categoria,
      emoji: l.emoji,
    })),
    titulo: e.titulo.trim(),
    subtitulo: e.subtitulo.trim(),
    rodape: e.rodape.trim(),
    desenho: e.desenho,
    formato: e.formato,
    orientacao: e.orientacao,
    colunas: e.colunas,
    imagens: e.imagens,
    tamanhos: e.tamanhos,
    rotulos: [e.rotulo1.trim() || padroes[0], e.rotulo2.trim() || padroes[1]],
    cores: e.cores,
    ...(e.logo ? { logotipo: e.logo } : {}),
    logo_lugar: e.logoLugar,
    moeda:
      e.inventada && e.invNome.trim()
        ? { nome: e.invNome.trim(), antes: e.invAntes, decimais: e.invCasas }
        : { codigo: e.moeda },
  };
}

/** Quantos tamanhos de uma linha dão etiqueta: os que têm preço ou, sem nenhum preço, os dois (a mesma conta de `core/etiquetas.py`). */
export const tamanhosDaLinha = (l: Pick<Linha, "preco" | "preco2">, tamanhos: boolean) =>
  tamanhos && !l.preco.trim() === !l.preco2?.trim() ? 2 : 1;

/**
 * O gerador de preçários: escolhe-se a ocasião (e o tema), os artigos, os preços (na moeda do país ou numa inventada) e o aspeto; a pré-visualização
 * desenha-se no servidor a cada alteração e o PDF (ou a imagem) descarrega-se. Nada se guarda no servidor; o rascunho fica só neste browser.
 */
export function Precario({ partilha = false }: { partilha?: boolean }) {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const mes = useMemo(mesAtual, []);
  const [cat, setCat] = useState<PrecarioCatalogo | null>(null);
  const [e, setE] = useState<Estado | null>(null);
  const [pesquisa, setPesquisa] = useState("");
  const [meu, setMeu] = useState("");
  const [previa, setPrevia] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const [erroDoCatalogo, setErroDoCatalogo] = useState("");
  const [tentativaDoCatalogo] = useTentarDeNovo(!!erroDoCatalogo);
  const [aDesenhar, setADesenhar] = useState(false);
  // a ligação copiada só se mostra enquanto for a do que está no ecrã (#529)
  const [ligacao, setLigacao] = useState({ url: "", pedido: "" });
  // o aviso de uma ligação que não abriu fica até a pessoa mexer em alguma coisa (a pré-visualização não o apaga)
  const [semLigacao, setSemLigacao] = useState({ texto: "", visto: "" });
  // o que se escreveu em «preço da categoria»: vai para todos os artigos dela
  const [precosDeCategoria, setPrecosDeCategoria] = useState<Record<string, string>>({});
  const [iconesAbertos, setIconesAbertos] = useState(""); // a chave da linha cujas imagens estão à vista
  const contador = useRef(0);

  const catalogo = useRef<PrecarioCatalogo | null>(null);

  // o catálogo na língua do site (muda quando a língua muda)
  // biome-ignore lint/correctness/useExhaustiveDependencies: o catálogo pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    api
      .precarioCatalogo(mes)
      .then((c) => {
        if (!ativo) return;
        setCat(c);
        setErroDoCatalogo("");
        let guardado: unknown = null;
        try {
          // primeiro o deste separador: outro separador aberto não troca o que aqui se escreveu (#535)
          guardado = JSON.parse(sessionStorage.getItem(CHAVE) ?? localStorage.getItem(CHAVE) ?? "null");
        } catch {
          /* sem armazenamento ou rascunho estragado */
        }
        const antigo = catalogo.current;
        catalogo.current = c;
        setE((antes) =>
          antes && antigo ? naNovaLingua(antigo, c, mes, antes) : estadoInicial(c, mes, guardado),
        );
      })
      .catch((x: unknown) => ativo && setErroDoCatalogo(textoDoErro(x, t)));
    return () => {
      ativo = false;
    };
  }, [lingua, mes, tentativaDoCatalogo]);

  // abrir uma ligação partilhada (`/precario?p=<id>`): só uma vez, quando o catálogo já chegou; depois a ligação sai do endereço
  const idPartilha = useRef(new URLSearchParams(window.location.search).get("p"));
  const eAtual = useRef(e); // o que a pessoa escrever enquanto a ligação se abre também conta
  eAtual.current = e;
  // biome-ignore lint/correctness/useExhaustiveDependencies: só depois de o catálogo chegar
  useEffect(() => {
    const id = idPartilha.current;
    if (!id || !cat || !e) return;
    idPartilha.current = null;
    api
      .precarioPartilhado(id)
      .then((r) => {
        const meu = eAtual.current ?? e;
        const aberto = estadoDePartilha(cat, meu, r.precario, lingua);
        if (aberto) {
          anterior.guardar(
            temTrabalho(cat, mes, meu) ? paraGuardar(cat, meu) : null,
            assinatura(meu),
            assinatura(aberto),
          );
          setE(aberto);
        } else setSemLigacao({ texto: t("web_precario_ligacao_invalida"), visto: assinatura(meu) });
        window.history.replaceState({}, "", window.location.pathname);
      })
      .catch((x: unknown) =>
        setSemLigacao({ texto: textoDoErro(x, t), visto: assinatura(eAtual.current ?? e) }),
      );
  }, [cat, e]);

  const artigos = useMemo(() => {
    const m = new Map<string, { nome: string; emoji: string; categoria: string; icones: string[] }>();
    for (const c of cat?.categorias ?? [])
      for (const a of c.artigos)
        m.set(a.id, { nome: a.nome, emoji: a.emoji, categoria: c.id, icones: a.icones });
    for (const a of cat?.fora ?? []) m.set(a.id, { ...a, icones: [] }); // só para os combos que já os têm
    return m;
  }, [cat]);

  const padroes = useMemo<[string, string]>(
    () => [t("web_precario_tamanho_1"), t("web_precario_tamanho_2")],
    [t],
  );
  const pedido = useMemo(() => (e ? pedidoDoEstado(e, padroes) : null), [e, padroes]);
  const chavePedido = pedido ? JSON.stringify(pedido) : "";
  // o primeiro preço que o servidor recusaria: diz-se junto ao campo, sem lhe pedir nada
  const precoMau = pedido?.linhas.flatMap((l) => [l.preco, l.preco2 ?? ""]).find(precoInvalido) ?? "";
  const editor = useRef<HTMLDivElement>(null);
  const tituloDaLista = useRef<HTMLHeadingElement>(null);

  // o rascunho: só neste browser
  useEffect(() => {
    if (!e || !catalogo.current) return;
    try {
      const rascunho = JSON.stringify(paraGuardar(catalogo.current, e));
      sessionStorage.setItem(CHAVE, rascunho); // o deste separador
      localStorage.setItem(CHAVE, rascunho); // e o último, para a próxima visita
    } catch {
      /* sem armazenamento */
    }
  }, [e]);

  const anterior = useRascunhoAnterior<Estado>(CHAVE);

  // a pré-visualização (desenhada no servidor, sem guardar nada), com um pequeno atraso para não pedir a cada tecla
  // biome-ignore lint/correctness/useExhaustiveDependencies: `chavePedido` resume o pedido inteiro
  useEffect(() => {
    if (!pedido || pedido.linhas.length === 0) {
      setPrevia("");
      setErro("");
      return;
    }
    if (precoMau) {
      contador.current++; // uma resposta que ainda venha a caminho já não conta
      setErro("");
      setADesenhar(false);
      return;
    }
    const ctl = new AbortController();
    const eu = ++contador.current;
    const espera = setTimeout(() => {
      setADesenhar(true);
      api
        .precarioPrevia(pedido, ctl.signal)
        .then((b) => {
          if (eu !== contador.current) return;
          setPrevia((antes) => {
            if (antes) URL.revokeObjectURL(antes);
            return URL.createObjectURL(b);
          });
          setErro("");
        })
        .catch((x: unknown) => {
          if (x instanceof DOMException && x.name === "AbortError") return;
          if (eu !== contador.current) return;
          setErro(textoDoErro(x, t));
          setPassageira(!erroDeConteudo(x));
        })
        .finally(() => eu === contador.current && setADesenhar(false));
    }, ATRASO_MS);
    return () => {
      clearTimeout(espera);
      ctl.abort();
    };
  }, [chavePedido, lingua, tentativa]);

  const mudar = useCallback(
    (campos: Partial<Estado>) => setE((antes) => (antes ? { ...antes, ...campos } : antes)),
    [],
  );

  // o título e a introdução não dependem do catálogo: vêem-se logo
  const topo = (
    <article className="cartao texto-pagina" data-testid="precario">
      <h1>{t("web_precario_titulo")}</h1>
      <p className="texto-longo">{t("web_precario_intro")}</p>
      <p>
        <Back /> <LigacaoParaRifas />
      </p>
    </article>
  );
  if (!cat || !e)
    return (
      <div className="pagina precario">
        {topo}
        {erroDoCatalogo ? <p role="alert">{erroDoCatalogo}</p> : <p aria-busy="true">…</p>}
      </div>
    );

  const ocasiaoAtual = (id: string) => {
    setPrecosDeCategoria({});
    setE(trocarOcasiao(cat, e, id));
  };
  const alternar = (id: string) => {
    const ja = e.linhas.some((l) => l.artigo === id);
    mudar({
      linhas: ja
        ? e.linhas.filter((l) => l.artigo !== id)
        : [...e.linhas, { chave: id, artigo: id, nome: "", categoria: "", emoji: "", preco: "" }],
    });
  };
  const juntar = () => {
    const nome = meu.trim().slice(0, cat.limites.nome);
    if (!nome || e.linhas.length >= cat.limites.linhas) return;
    mudar({
      linhas: [
        ...e.linhas,
        { chave: `c${Date.now()}`, artigo: "", nome, categoria: "extras", emoji: "", preco: "" },
      ],
    });
    setMeu("");
  };
  const mudarPreco = (chave: string, preco: string) =>
    mudar({ linhas: e.linhas.map((l) => (l.chave === chave ? { ...l, preco } : l)) });
  const mudarIcone = (chave: string, emoji: string) =>
    mudar({ linhas: e.linhas.map((l) => (l.chave === chave ? { ...l, emoji } : l)) });
  // parte do estado mais recente: a foto chega depois de um `await` e entretanto pode ter-se escrito mais
  const mudarFoto = (chave: string, foto: string) =>
    setE(
      (antes) =>
        antes && { ...antes, linhas: antes.linhas.map((l) => (l.chave === chave ? { ...l, foto } : l)) },
    );
  const escolherFoto = async (chave: string, ficheiro: File | undefined) => {
    if (!ficheiro) return;
    try {
      mudarFoto(chave, await prepararFoto(ficheiro));
    } catch {
      aviso(t("err_foto", { mb: MAX_ORIGINAL_MB }));
    }
  };
  /** Tira a linha e deixa o foco no «Tirar» do artigo seguinte (ou no título da lista, se era o último): o botão carregado desaparece. */
  const tirar = (chave: string, ev: MouseEvent<HTMLButtonElement>) => {
    const botoes = [...(editor.current?.querySelectorAll<HTMLElement>(".precario-tirar") ?? [])];
    const seguinte = botoes[botoes.indexOf(ev.currentTarget) + 1] ?? tituloDaLista.current;
    seguinte?.focus({ preventScroll: ev.detail > 0 }); // com o rato ou o dedo a página não salta
    mudar({ linhas: e.linhas.filter((x) => x.chave !== chave) });
  };
  const mudarPreco2 = (chave: string, preco2: string) =>
    mudar({ linhas: e.linhas.map((l) => (l.chave === chave ? { ...l, preco2 } : l)) });
  const precoDaCategoria = (id: string, preco: string) => {
    setPrecosDeCategoria((antes) => ({ ...antes, [id]: preco }));
    mudar({
      linhas: e.linhas.map((l) =>
        (l.artigo ? artigos.get(l.artigo)?.categoria : l.categoria) === id ? { ...l, preco } : l,
      ),
    });
  };
  const nomeDe = (l: Linha) =>
    l.nome ||
    (l.combo ? l.combo.map((a) => artigos.get(a)?.nome ?? a).join(" + ") : artigos.get(l.artigo)?.nome) ||
    l.artigo;
  const emojiDe = (l: Linha) =>
    l.emoji || artigos.get(l.artigo)?.emoji || (l.combo?.[0] ? (artigos.get(l.combo[0])?.emoji ?? "") : "");
  const categoriaDe = (l: Linha) =>
    (l.combo ? "menus" : l.artigo ? artigos.get(l.artigo)?.categoria : l.categoria) || "extras";
  // as secções que as etiquetas levam (as dos artigos escolhidos e as dos artigos dos combos) e quantos artigos dão etiqueta
  const usadas = new Set<string>();
  let totalSenhas = 0;
  for (const l of e.linhas) {
    for (const a of l.combo ?? [l.artigo]) {
      usadas.add(l.combo ? (artigos.get(a)?.categoria ?? "extras") : categoriaDe(l));
      totalSenhas += tamanhosDaLinha(l, e.tamanhos);
    }
  }
  const secoes = cat.categorias.filter((c) => usadas.has(c.id)).map(({ id, nome }) => ({ id, nome }));
  const juntarCombo = (ids: string[], nome: string) => {
    if (e.linhas.length >= cat.limites.linhas) return;
    mudar({
      linhas: [
        ...e.linhas,
        {
          chave: `m${Date.now()}`,
          artigo: "",
          nome: nome.slice(0, cat.limites.nome),
          categoria: "menus",
          emoji: "",
          preco: "",
          combo: ids,
        },
      ],
    });
  };
  const filtro = semAcentos(pesquisa.trim());
  const sugerida = cat.ocasioes.find((o) => o.id === cat.sugerida);
  const moedaAtual = cat.moedas.find((m) => m.codigo === e.moeda);

  /** Com um preço que não serve não se pede nada: leva-se a pessoa ao primeiro campo por corrigir. */
  const irAoPrecoMau = () => {
    if (precoMau) editor.current?.querySelector<HTMLInputElement>('input[aria-invalid="true"]')?.focus();
    return !!precoMau;
  };

  const voltarAoMeu = async () => {
    // só pergunta se já mexeu no que abriu
    const mexido = assinatura(e) !== anterior.aberto && temTrabalho(cat, mes, e);
    if (mexido && !(await confirmar(t("web_confirmar_apagar"), t("web_partilha_voltar")))) return;
    setPrecosDeCategoria({});
    setE(estadoInicial(cat, mes, anterior.meu));
    anterior.largar();
  };

  const recomecar = async () => {
    const rotulo = t("web_precario_recomecar");
    if (temTrabalho(cat, mes, e) && !(await confirmar(t("web_confirmar_apagar"), rotulo))) return;
    setE(base(cat, mes)); // o rascunho guardado segue-o
    setPrecosDeCategoria({});
    setPesquisa("");
  };

  const partilharLigacao = async () => {
    if (!pedido || irAoPrecoMau()) return;
    try {
      const r = await api.partilharPrecario(pedido);
      const url = enderecoPublico(`/precario?p=${r.id}`);
      setLigacao({ url, pedido: chavePedido });
      setErro("");
      try {
        localStorage.setItem(CHAVE_LIGACAO_PRECARIO, url); // o atalho do cartaz (B10) lê esta ligação
      } catch {
        /* sem armazenamento */
      }
      await navigator.clipboard?.writeText(url).catch(() => undefined);
    } catch (x) {
      setErro(textoDoErro(x, t));
    }
  };

  const descarregar = async (fazer: (p: PedidoPrecario) => Promise<Blob>, nome: string, ficheiro: string) => {
    if (!pedido || irAoPrecoMau()) return;
    await correr(nome, async () => {
      try {
        guardarBlob(await fazer(pedido), ficheiro);
      } catch (x) {
        aviso(textoDoErro(x, t));
      }
    });
  };

  return (
    <div className="pagina precario">
      {topo}
      {anterior.meu && (
        <AvisoRascunhoAnterior aoVoltar={() => void voltarAoMeu()} aoFicar={anterior.largar} />
      )}
      <div className="precario-grelha">
        <div className="precario-editor" ref={editor}>
          <section className="cartao texto-pagina">
            <h2>{t("web_precario_ocasiao")}</h2>
            <label>
              <span className="so-leitores">{t("web_precario_ocasiao")}</span>
              <select
                data-testid="precario-ocasiao"
                value={nomeDaOcasiao(cat, e.ocasiao) === undefined ? "" : e.ocasiao}
                onChange={(ev) => ocasiaoAtual(ev.target.value)}
              >
                {/* uma ligação partilhada não diz a ocasião: não se mostra uma errada */}
                {nomeDaOcasiao(cat, e.ocasiao) === undefined && <option value="">—</option>}
                {cat.ocasioes.map((o) => (
                  <option key={o.id} value={o.id}>
                    {o.id === cat.sugerida ? `★ ${o.nome}` : o.nome}
                  </option>
                ))}
              </select>
            </label>
            {sugerida && sugerida.id !== e.ocasiao && (
              <p>
                <button
                  type="button"
                  className="botao secundario"
                  data-testid="precario-sugerida"
                  onClick={() => ocasiaoAtual(sugerida.id)}
                >
                  {t("web_precario_sugerida")}: {sugerida.nome}
                </button>
              </p>
            )}
            <label>
              {t("web_precario_aspeto")}
              <select
                data-testid="precario-desenho"
                value={e.desenho}
                onChange={(ev) => mudar({ desenho: ev.target.value, cores: ["", "", ""] })}
              >
                {cat.desenhos.map((d) => (
                  <option key={d.id} value={d.id}>
                    {d.nome}
                  </option>
                ))}
              </select>
            </label>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_precario_artigos")}</h2>
            <input
              type="search"
              data-testid="precario-pesquisa"
              placeholder={t("web_precario_pesquisar")}
              aria-label={t("web_precario_pesquisar")}
              value={pesquisa}
              onChange={(ev) => setPesquisa(ev.target.value)}
            />
            {cat.categorias.map((c) => {
              const lista = c.artigos.filter((a) => !filtro || semAcentos(a.nome).includes(filtro));
              if (lista.length === 0) return null;
              return (
                <fieldset key={c.id} className="precario-categoria">
                  <legend>{c.nome}</legend>
                  <div className="precario-fichas">
                    {lista.map((a) => {
                      const ligado = e.linhas.some((l) => l.artigo === a.id);
                      return (
                        <button
                          key={a.id}
                          type="button"
                          className={`precario-ficha${ligado ? " ligada" : ""}`}
                          aria-pressed={ligado}
                          data-testid={`precario-artigo-${a.id}`}
                          onClick={() => alternar(a.id)}
                        >
                          <Miniatura emoji={a.emoji} />
                          <span>{a.nome}</span>
                        </button>
                      );
                    })}
                  </div>
                </fieldset>
              );
            })}
            <CriarCombo
              cat={cat}
              limiteNome={cat.limites.nome}
              cheio={e.linhas.length >= cat.limites.linhas}
              aoJuntar={juntarCombo}
            />
            <div className="precario-meu">
              <input
                data-testid="precario-meu-nome"
                placeholder={t("web_precario_nome_artigo")}
                aria-label={t("web_precario_nome_artigo")}
                maxLength={cat.limites.nome}
                value={meu}
                onChange={(ev) => setMeu(ev.target.value)}
                onKeyDown={(ev) => ev.key === "Enter" && juntar()}
              />
              <button
                type="button"
                className="botao secundario"
                data-testid="precario-meu-juntar"
                onClick={juntar}
                disabled={!meu.trim()}
              >
                {t("web_precario_meu_artigo")}
              </button>
            </div>
          </section>

          <section className="cartao texto-pagina">
            <h2 ref={tituloDaLista} tabIndex={-1}>
              {t("web_precario_escolhidos", { n: e.linhas.length })}
            </h2>
            <p className="suave">{t("web_precario_dica_preco")}</p>
            <p className="suave">{t("web_precario_icones_dica")}</p>
            <p className="suave">{t("web_precario_fotos_dica")}</p>
            {cat.categorias.map((c) => {
              const dela = e.linhas.filter((l) => categoriaDe(l) === c.id);
              if (dela.length === 0) return null;
              return (
                <fieldset key={c.id} className="precario-categoria">
                  <legend>{c.nome}</legend>
                  <label className="precario-linha precario-linha-categoria">
                    <span>{t("web_precario_preco_categoria")}</span>
                    <input
                      inputMode="decimal"
                      data-testid={`precario-preco-categoria-${c.id}`}
                      placeholder={t("web_precario_preco")}
                      maxLength={24}
                      value={precosDeCategoria[c.id] ?? ""}
                      aria-invalid={precoInvalido(precosDeCategoria[c.id] ?? "")}
                      onChange={(ev) => precoDaCategoria(c.id, ev.target.value)}
                    />
                  </label>
                  {dela.map((l) => {
                    const oferta = l.artigo ? (artigos.get(l.artigo)?.icones ?? []) : [];
                    const mau1 = precoInvalido(l.preco);
                    const mau2 = e.tamanhos && precoInvalido(l.preco2 ?? "");
                    return (
                      <div className="precario-item" key={l.chave}>
                        <div className={`precario-linha${e.tamanhos ? " com-dois" : ""}`}>
                          {oferta.length > 1 ? (
                            <button
                              type="button"
                              className="precario-mini precario-mini-botao"
                              data-testid={`precario-icone-${l.chave}`}
                              title={t("web_precario_icone")}
                              aria-label={`${t("web_precario_icone")}: ${nomeDe(l)}`}
                              aria-expanded={iconesAbertos === l.chave}
                              onClick={() => setIconesAbertos(iconesAbertos === l.chave ? "" : l.chave)}
                            >
                              <Miniatura emoji={emojiDe(l)} />
                            </button>
                          ) : (
                            <Miniatura emoji={emojiDe(l)} className="precario-mini" />
                          )}
                          <span className="precario-nome">{nomeDe(l)}</span>
                          {/* o mesmo botão com e sem foto: ao juntá-la ou tirá-la o foco fica onde estava */}
                          <button
                            type="button"
                            className="precario-foto"
                            data-testid={
                              l.foto ? `precario-foto-tirar-${l.chave}` : `precario-foto-botao-${l.chave}`
                            }
                            title={t(l.foto ? "web_precario_foto_tirar" : "web_precario_foto")}
                            aria-label={`${t(l.foto ? "web_precario_foto_tirar" : "web_precario_foto")}: ${nomeDe(l)}`}
                            onClick={(ev) => {
                              if (l.foto) mudarFoto(l.chave, "");
                              else (ev.currentTarget.nextElementSibling as HTMLInputElement | null)?.click();
                            }}
                          >
                            {l.foto ? (
                              <img src={l.foto} alt="" width={32} height={32} />
                            ) : (
                              <Icone nome="camara" tamanho={18} />
                            )}
                          </button>
                          {!l.foto && (
                            <input
                              type="file"
                              accept="image/png,image/jpeg"
                              hidden
                              data-testid={`precario-foto-${l.chave}`}
                              aria-label={`${t("web_precario_foto")}: ${nomeDe(l)}`}
                              onChange={(ev) => {
                                void escolherFoto(l.chave, ev.target.files?.[0]);
                                ev.target.value = "";
                              }}
                            />
                          )}
                          <input
                            className="precario-p1"
                            inputMode="decimal"
                            data-testid={`precario-preco-${l.chave}`}
                            aria-label={`${t("web_precario_preco")}: ${nomeDe(l)}`}
                            placeholder={t("web_precario_preco")}
                            maxLength={24}
                            value={l.preco}
                            aria-invalid={mau1}
                            aria-describedby={mau1 ? `precario-mau-${l.chave}` : undefined}
                            onChange={(ev) => mudarPreco(l.chave, ev.target.value)}
                          />
                          {e.tamanhos && (
                            <input
                              className="precario-p2"
                              inputMode="decimal"
                              data-testid={`precario-preco2-${l.chave}`}
                              aria-label={`${e.rotulo2.trim() || padroes[1]}: ${nomeDe(l)}`}
                              placeholder={e.rotulo2.trim() || padroes[1]}
                              maxLength={24}
                              value={l.preco2 ?? ""}
                              aria-invalid={mau2}
                              aria-describedby={mau2 ? `precario-mau2-${l.chave}` : undefined}
                              onChange={(ev) => mudarPreco2(l.chave, ev.target.value)}
                            />
                          )}
                          <button
                            type="button"
                            className="precario-tirar"
                            title={t("web_precario_tirar")}
                            aria-label={`${t("web_precario_tirar")}: ${nomeDe(l)}`}
                            onClick={(ev) => tirar(l.chave, ev)}
                          >
                            <Icone nome="fechar" tamanho={16} />
                          </button>
                        </div>
                        {mau1 && (
                          <p
                            id={`precario-mau-${l.chave}`}
                            className="cor-aviso"
                            data-testid={`precario-mau-${l.chave}`}
                          >
                            {t("err_precario_preco", { car: l.preco.trim() })}
                          </p>
                        )}
                        {mau2 && (
                          <p
                            id={`precario-mau2-${l.chave}`}
                            className="cor-aviso"
                            data-testid={`precario-mau2-${l.chave}`}
                          >
                            {t("err_precario_preco", { car: (l.preco2 ?? "").trim() })}
                          </p>
                        )}
                        {iconesAbertos === l.chave && oferta.length > 1 && (
                          <IconesArtigo
                            chave={l.chave}
                            nome={nomeDe(l)}
                            icones={oferta}
                            atual={emojiDe(l)}
                            aoEscolher={(codigo) => mudarIcone(l.chave, codigo === oferta[0] ? "" : codigo)}
                          />
                        )}
                      </div>
                    );
                  })}
                </fieldset>
              );
            })}
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_precario_moeda")}</h2>
            <label>
              {t("web_precario_pais")}
              <select
                data-testid="precario-pais"
                value={e.pais}
                onChange={(ev) =>
                  mudar({ pais: ev.target.value, moeda: cat.paises[ev.target.value] ?? e.moeda })
                }
              >
                {Object.keys(cat.paises)
                  .sort((a, b) => nomeDoPais(a, lingua).localeCompare(nomeDoPais(b, lingua), lingua))
                  .map((p) => (
                    <option key={p} value={p}>
                      {nomeDoPais(p, lingua)}
                    </option>
                  ))}
              </select>
            </label>
            <label>
              {t("web_precario_moeda")}
              <select
                data-testid="precario-moeda"
                value={e.moeda}
                onChange={(ev) => mudar({ moeda: ev.target.value })}
                disabled={e.inventada}
              >
                {cat.moedas.map((m) => (
                  <option key={m.codigo} value={m.codigo}>
                    {m.codigo} ({m.simbolo})
                  </option>
                ))}
              </select>
            </label>
            <label className="precario-caixa">
              <input
                type="checkbox"
                data-testid="precario-inventada"
                checked={e.inventada}
                onChange={(ev) => mudar({ inventada: ev.target.checked })}
              />
              {t("web_precario_moeda_inventada")}
            </label>
            {e.inventada && (
              <div className="precario-inventada">
                <label>
                  {t("web_precario_inventada_nome")}
                  <input
                    data-testid="precario-inv-nome"
                    maxLength={cat.limites.moeda_inventada}
                    value={e.invNome}
                    onChange={(ev) => mudar({ invNome: ev.target.value })}
                  />
                </label>
                <label className="precario-caixa">
                  <input
                    type="checkbox"
                    checked={e.invAntes}
                    onChange={(ev) => mudar({ invAntes: ev.target.checked })}
                  />
                  {t("web_precario_inventada_antes")}
                </label>
                <label>
                  {t("web_precario_inventada_casas")}
                  <select value={e.invCasas} onChange={(ev) => mudar({ invCasas: Number(ev.target.value) })}>
                    {[0, 1, 2].map((n) => (
                      <option key={n} value={n}>
                        {n}
                      </option>
                    ))}
                  </select>
                </label>
              </div>
            )}
            {moedaAtual && !e.inventada && (
              <p className="suave">{`${nomeDoPais(e.pais, lingua)} · ${moedaAtual.codigo} ${moedaAtual.simbolo}`}</p>
            )}
          </section>

          {e.inventada && e.invNome.trim() && (
            <Vales desenho={e.desenho} moeda={e.invNome.trim()} organizacao={e.subtitulo} />
          )}

          <section className="cartao texto-pagina">
            <h2>{t("web_precario_aspeto")}</h2>
            <label>
              {t("web_precario_campo_titulo")}
              <input
                data-testid="precario-titulo"
                maxLength={cat.limites.titulo}
                value={e.titulo}
                onChange={(ev) => mudar({ titulo: ev.target.value })}
              />
            </label>
            <label>
              {t("web_precario_campo_subtitulo")}
              <input
                data-testid="precario-subtitulo"
                maxLength={cat.limites.subtitulo}
                value={e.subtitulo}
                onChange={(ev) => mudar({ subtitulo: ev.target.value })}
              />
            </label>
            <label>
              {t("web_precario_campo_rodape")}
              <input
                data-testid="precario-rodape"
                maxLength={cat.limites.rodape}
                value={e.rodape}
                onChange={(ev) => mudar({ rodape: ev.target.value })}
              />
            </label>
            <div className="precario-opcoes">
              <label>
                {t("web_precario_formato")}
                <select
                  data-testid="precario-formato"
                  value={e.formato}
                  onChange={(ev) => mudar({ formato: ev.target.value })}
                >
                  {cat.formatos.map((f) => (
                    <option key={f} value={f}>
                      {f === "A6x4" ? t("web_precario_cartoes") : f}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                {t("web_precario_vertical")} / {t("web_precario_horizontal")}
                <select
                  data-testid="precario-orientacao"
                  disabled={e.formato === "A6x4"}
                  value={e.orientacao}
                  onChange={(ev) => mudar({ orientacao: ev.target.value })}
                >
                  <option value="vertical">{t("web_precario_vertical")}</option>
                  <option value="horizontal">{t("web_precario_horizontal")}</option>
                </select>
              </label>
              <label>
                {t("web_precario_colunas")}
                <select
                  data-testid="precario-colunas"
                  value={e.colunas}
                  onChange={(ev) => mudar({ colunas: Number(ev.target.value) })}
                >
                  <option value={0}>{t("web_precario_auto")}</option>
                  {[1, 2, 3].map((n) => (
                    <option key={n} value={n}>
                      {n}
                    </option>
                  ))}
                </select>
              </label>
            </div>
            <CoresELogo
              cores={e.cores}
              padroes={
                cat.desenhos.find((d) => d.id === e.desenho)?.cores ?? ["#000000", "#000000", "#ffffff"]
              }
              logo={e.logo ?? ""}
              lugar={e.logoLugar}
              lugares={cat.logo_lugares}
              aoMudarCores={(cores) => mudar({ cores })}
              aoMudarLogo={(logo) => mudar({ logo })}
              aoMudarLugar={(logoLugar) => mudar({ logoLugar })}
            />
            <label className="precario-caixa">
              <input
                type="checkbox"
                data-testid="precario-imagens"
                checked={e.imagens}
                onChange={(ev) => mudar({ imagens: ev.target.checked })}
              />
              {t("web_precario_imagens")}
            </label>
            <label className="precario-caixa">
              <input
                type="checkbox"
                data-testid="precario-tamanhos"
                checked={e.tamanhos}
                onChange={(ev) => mudar({ tamanhos: ev.target.checked })}
              />
              {t("web_precario_tamanhos")}
            </label>
            {e.tamanhos && (
              <fieldset className="precario-rotulos">
                <legend>{t("web_precario_rotulos")}</legend>
                <input
                  data-testid="precario-rotulo-1"
                  aria-label={`${t("web_precario_rotulos")} 1`}
                  placeholder={padroes[0]}
                  maxLength={10}
                  value={e.rotulo1}
                  onChange={(ev) => mudar({ rotulo1: ev.target.value })}
                />
                <input
                  data-testid="precario-rotulo-2"
                  aria-label={`${t("web_precario_rotulos")} 2`}
                  placeholder={padroes[1]}
                  maxLength={10}
                  value={e.rotulo2}
                  onChange={(ev) => mudar({ rotulo2: ev.target.value })}
                />
              </fieldset>
            )}
          </section>

          <Etiquetas pedido={pedido} secoes={secoes} total={totalSenhas} />
        </div>

        <aside className="precario-previa cartao texto-pagina" aria-live="polite">
          <h2>{t("web_precario_previa")}</h2>
          {e.linhas.length === 0 ? (
            <p data-testid="precario-vazio">{t("web_precario_vazio")}</p>
          ) : previa ? (
            <img
              className={`precario-imagem${aDesenhar ? " a-desenhar" : ""}`}
              src={previa}
              alt={t("web_precario_previa")}
              data-testid="precario-previa-img"
              width={595}
              height={842}
            />
          ) : (
            !precoMau && <p aria-busy="true">{t("web_precario_a_desenhar")}</p>
          )}
          {semLigacao.texto && semLigacao.visto === assinatura(e) && (
            <p role="alert" className="cor-aviso" data-testid="precario-ligacao-aviso">
              {semLigacao.texto}
            </p>
          )}
          {(precoMau || erro) && (
            <p role="alert" data-testid="precario-erro">
              {precoMau ? t("err_precario_preco", { car: precoMau }) : erro}
            </p>
          )}
          {ligacao.url && ligacao.pedido === chavePedido && (
            <p role="status" data-testid="precario-ligacao">
              {t("web_precario_partilha_ok")} <code>{ligacao.url}</code>
            </p>
          )}
          <div className="precario-acoes">
            <button
              type="button"
              className="botao"
              data-testid="precario-pdf"
              disabled={e.linhas.length === 0}
              {...estado("precario.pdf")}
              onClick={() =>
                void descarregar(api.precarioPdf, "precario.pdf", `${t("web_fich_precario")}.pdf`)
              }
            >
              {t("web_precario_pdf")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="precario-imagem"
              disabled={e.linhas.length === 0}
              {...estado("precario.png")}
              onClick={() =>
                void descarregar(api.precarioImagem, "precario.png", `${t("web_fich_precario")}.png`)
              }
            >
              {t("web_precario_imagem")}
            </button>
            {partilha && (
              <button
                type="button"
                className="botao secundario"
                data-testid="precario-partilhar"
                disabled={e.linhas.length === 0}
                {...estado("partilhar")}
                onClick={() => void correr("partilhar", partilharLigacao)}
              >
                {t("web_editor_partilhar")}
              </button>
            )}
            <button
              type="button"
              className="botao secundario"
              data-testid="precario-recomecar"
              onClick={() => void recomecar()}
            >
              {t("web_precario_recomecar")}
            </button>
          </div>
        </aside>
      </div>
    </div>
  );
}
