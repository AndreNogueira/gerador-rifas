import { type ReactNode, useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
import { flushSync } from "react-dom";
import { BLOG } from "./caminhos";
import { Donativo } from "./Donativo";
import { useI18n } from "./i18n";
import { Icone, type NomeIcone } from "./icones";
import { useMenuFlutuante } from "./menu";
import { Partilhar } from "./Partilhar";
import { Ligacao, useLocalizacao } from "./rota";
import type { Tema } from "./tema";
import { VISUAIS, type Visual } from "./temas";

/** As páginas soltas do cabeçalho: o que sobra depois de «Criar», «Aprender» e «Ferramentas» agruparem o resto. */
const PAGINAS: readonly {
  para: string;
  chave: string;
  icone: NomeIcone;
  id: "sobre" | "comentarios" | "reportar";
}[] = [
  { para: "/sobre", chave: "mi_sobre", icone: "info", id: "sobre" },
  { para: "/comentarios", chave: "web_comentarios", icone: "comentario", id: "comentarios" },
  { para: "/reportar-problema", chave: "web_reportar", icone: "bug", id: "reportar" },
];

/**
 * O grupo «Criar» (B5c): Rifas e Preçário são páginas; Etiquetas e Vales vivem dentro do Preçário (ainda não têm
 * rota própria, por isso levam `nota` a dizer onde aparecem) e Calendário (bloco B7) é a página `/calendario-de-atividades`.
 * Um item sem `para` fica «reservado», visível mas sem destino, até a página existir.
 */
const CRIAR: readonly {
  id: string;
  para?: string;
  chave: string;
  icone?: NomeIcone;
  nota?: string;
}[] = [
  { id: "rifas", para: "/criar", chave: "web_menu_rifas", icone: "bilhete" },
  { id: "cartela", para: "/cartela-de-rifa", chave: "web_cartela_titulo", icone: "grelha" },
  { id: "etiquetas", para: "/precario", chave: "web_etiquetas_titulo", nota: "web_menu_no_precario" },
  { id: "vales", para: "/precario", chave: "web_vales_titulo", nota: "web_menu_no_precario" },
  { id: "precario", para: "/precario", chave: "web_precario", icone: "lista" },
  { id: "calendario", para: "/calendario-de-atividades", chave: "web_menu_calendario", icone: "calendario" },
  { id: "cartaz", para: "/cartaz", chave: "web_cartaz_titulo", icone: "cartaz" },
  { id: "crachas", para: "/crachas-e-certificados", chave: "web_crachas_titulo", icone: "cartaz" },
  { id: "organizacao", para: "/folhas-de-organizacao", chave: "web_org_titulo", icone: "lista" },
  { id: "bingo", para: "/cartoes-de-bingo", chave: "web_bingo_titulo", icone: "grelha" },
  { id: "mesas", para: "/mapa-de-mesas", chave: "web_mesas_titulo", icone: "grelha" },
];

/** O grupo «Ferramentas» (B5c): o quadro de números (#502), o sorteio e a calculadora. */
const FERRAMENTAS: readonly { id: string; para: string; chave: string; icone: NomeIcone }[] = [
  { id: "quadro", para: "/quadro-de-numeros", chave: "web_quadro_titulo", icone: "grelha" },
  { id: "sorteio", para: "/sorteio", chave: "web_sorteio", icone: "faiscas" },
  { id: "calculadora", para: "/calculadora-de-rifa", chave: "web_calculadora", icone: "calculadora" },
];

/** O que o menu «Aprender» abre à frente dos guias: o tutorial e o vídeo. */
const AJUDA: readonly { para: string; chave: string; icone: NomeIcone }[] = [
  { para: "/tutorial", chave: "tut_titulo", icone: "livro" },
  { para: "/video", chave: "mi_video", icone: "video" },
  { para: "/perguntas-frequentes", chave: "web_faq", icone: "pergunta" },
  { para: "/blog", chave: "web_menu_blog", icone: "template" },
];

/** Os guias «como fazer» (o servidor tem a mesma tabela em `guias.CAMINHOS`): a segunda parte do menu «Ajuda». */
export const MENU_COMO_FAZER: readonly { para: string; chave: string }[] = [
  { para: "/rifas-para-escolas", chave: "web_guia_escolas" },
  { para: "/rifas-para-associacoes", chave: "web_guia_associacoes" },
  { para: "/rifas-para-clubes", chave: "web_guia_clubes" },
  { para: "/rifas-para-bombeiros", chave: "web_guia_bombeiros" },
  { para: "/rifas-para-festas", chave: "web_guia_festas" },
  { para: "/rifas-para-igrejas", chave: "web_guia_igrejas" },
];

export type ItemId =
  | "criar"
  | "aprender"
  | "ferramentas"
  | "sobre"
  | "comentarios"
  | "reportar"
  | "donativo"
  | "partilhar"
  | "lingua"
  | "visual"
  | "tema";
/** A ordem em que se vêem, da esquerda para a direita. */
const ORDEM: readonly ItemId[] = [
  "criar",
  "aprender",
  "ferramentas",
  "sobre",
  "comentarios",
  "reportar",
  "donativo",
  "partilhar",
  "lingua",
  "visual",
  "tema",
];
/** A ordem em que saem do cabeçalho para o menu «hambúrguer» quando o ecrã estreita («Comentários» e «Reportar problema» já lá estão sempre: `SO_NO_MENU`). */
export const SAI_PRIMEIRO: readonly ItemId[] = [
  "tema",
  "visual",
  "sobre",
  "ferramentas",
  "lingua",
  "aprender",
  "partilhar",
  "criar",
  "reportar",
  "comentarios",
  "donativo",
];
/** Nunca estão no cabeçalho, sempre no menu «hambúrguer» (e no rodapé): no topo competiam com as ações principais (#573). */
const SO_NO_MENU: readonly ItemId[] = ["comentarios", "reportar"];
const FOLGA_ENTRE_ITENS = 8; // px: o `gap` do `.cluster`
const LARGURA_DO_BURGER = 46; // px (44 mais o contorno)

/** Arredondada para cima: `offsetWidth` arredonda para o mais próximo, e as frações de seis botões somadas chegavam para partir a linha. */
const larguraPorExcesso = (x: HTMLElement) =>
  Math.max(x.offsetWidth, Math.ceil(x.getBoundingClientRect().width));

/**
 * Quais dos itens não cabem ao lado do nome da app. Usa as larguras reais (todos desenhados no medidor invisível, ver `Cabecalho`) e vai tirando por
 * `SAI_PRIMEIRO` até o resto, mais o botão do menu, caber. Em testes (sem layout) nem se chama.
 */
export function calcularOcultos(
  disponivel: number,
  larguras: ReadonlyMap<ItemId, number>,
  existentes: readonly ItemId[],
): ItemId[] {
  const total = (ids: readonly ItemId[]) =>
    ids.reduce((soma, id) => soma + (larguras.get(id) ?? 0), 0) +
    FOLGA_ENTRE_ITENS * Math.max(0, ids.length - 1);
  let visiveis = [...existentes];
  if (total(visiveis) <= disponivel) return [];
  const ocultos: ItemId[] = [];
  for (const id of SAI_PRIMEIRO) {
    if (!visiveis.includes(id)) continue;
    visiveis = visiveis.filter((x) => x !== id);
    ocultos.push(id);
    if (total(visiveis) + FOLGA_ENTRE_ITENS + LARGURA_DO_BURGER <= disponivel) break;
  }
  // as sobras de espaço aproveitam-se: volta ao cabeçalho, dos mais importantes para os menos, o que ainda couber (sem buracos)
  for (const id of [...ocultos].reverse()) {
    const com = ORDEM.filter((x) => x === id || visiveis.includes(x));
    if (total(com) + FOLGA_ENTRE_ITENS + LARGURA_DO_BURGER <= disponivel) {
      visiveis = com;
      ocultos.splice(ocultos.indexOf(id), 1);
    }
  }
  return ocultos;
}

/** Um item sem destino ainda (infraestrutura para um bloco futuro): visível já, para dar a conhecer, mas «brevemente». */
function ItemReservado({ chave, icone, testid }: { chave: string; icone?: NomeIcone; testid?: string }) {
  const { t } = useI18n();
  return (
    <li className="item-reservado">
      <span className="nav-botao-reservado" aria-disabled="true" data-testid={testid}>
        {icone && <Icone nome={icone} tamanho={18} />}
        {t(chave)}
        <span className="rotulo-brevemente">{t("web_brevemente")}</span>
      </span>
    </li>
  );
}

function ItensDeCriar({
  caminho,
  aoEscolher,
  testidDe,
}: {
  caminho: string;
  aoEscolher: () => void;
  testidDe: (id: string) => string;
}) {
  const { t } = useI18n();
  return (
    <>
      {CRIAR.map((it) =>
        it.para ? (
          <li key={it.id}>
            <Ligacao
              para={it.para}
              onClick={aoEscolher}
              aria-current={caminho === it.para && !it.nota ? "page" : undefined}
              data-testid={testidDe(it.id)}
            >
              {it.icone && <Icone nome={it.icone} tamanho={18} />}
              <span className="item-texto">
                {t(it.chave)}
                {it.nota && <span className="item-nota">{t(it.nota)}</span>}
              </span>
            </Ligacao>
          </li>
        ) : (
          <ItemReservado key={it.id} chave={it.chave} icone={it.icone} testid={testidDe(it.id)} />
        ),
      )}
    </>
  );
}

const estaEmCriar = (caminho: string) =>
  caminho === "/criar" ||
  caminho === "/precario" ||
  caminho === "/calendario-de-atividades" ||
  caminho === "/cartaz" ||
  caminho === "/cartela-de-rifa" ||
  caminho === "/crachas-e-certificados" ||
  caminho === "/folhas-de-organizacao" ||
  caminho === "/cartoes-de-bingo" ||
  caminho === "/mapa-de-mesas";

function ItensDeFerramentas({
  caminho,
  aoEscolher,
  testidDe,
}: {
  caminho: string;
  aoEscolher: () => void;
  testidDe: (id: string) => string;
}) {
  const { t } = useI18n();
  return (
    <>
      {FERRAMENTAS.map((it) => (
        <li key={it.id}>
          <Ligacao
            para={it.para}
            onClick={aoEscolher}
            aria-current={caminho === it.para ? "page" : undefined}
            data-testid={testidDe(it.id)}
          >
            <Icone nome={it.icone} tamanho={18} />
            {t(it.chave)}
          </Ligacao>
        </li>
      ))}
    </>
  );
}

const estaEmFerramentas = (caminho: string) => FERRAMENTAS.some((it) => it.para === caminho);

function LigacoesDeAprender({
  caminho,
  aoEscolher,
  testidDe,
}: {
  caminho: string;
  aoEscolher: () => void;
  testidDe: (para: string) => string;
}) {
  const { t } = useI18n();
  return (
    <>
      {AJUDA.map((g) => (
        <li key={g.para}>
          <Ligacao
            para={g.para}
            onClick={aoEscolher}
            aria-current={caminho === g.para ? "page" : undefined}
            data-testid={testidDe(g.para)}
          >
            <Icone nome={g.icone} tamanho={18} />
            {t(g.chave).replace(/…$/, "")}
          </Ligacao>
        </li>
      ))}
      <li className="menu-titulo" role="presentation">
        {t("web_como_fazer")}
      </li>
      <li>
        <Ligacao
          para="/como-fazer"
          onClick={aoEscolher}
          aria-current={caminho === "/como-fazer" ? "page" : undefined}
          data-testid="guia-como-fazer"
        >
          {t("web_guia_todos")}
        </Ligacao>
      </li>
      {MENU_COMO_FAZER.map((g) => (
        <li key={g.para}>
          <Ligacao
            para={g.para}
            onClick={aoEscolher}
            aria-current={caminho === g.para ? "page" : undefined}
            data-testid={`guia-${g.para.slice(1)}`}
          >
            {t(g.chave)}
          </Ligacao>
        </li>
      ))}
      <li>
        <Ligacao
          para="/glossario-de-rifas"
          onClick={aoEscolher}
          aria-current={caminho === "/glossario-de-rifas" ? "page" : undefined}
          data-testid={testidDe("/glossario-de-rifas")}
        >
          {t("web_glossario")}
        </Ligacao>
      </li>
    </>
  );
}

const estaEmAprender = (caminho: string) =>
  AJUDA.some((g) => g.para === caminho) ||
  caminho === "/como-fazer" ||
  caminho === "/glossario-de-rifas" ||
  !!BLOG[caminho] ||
  MENU_COMO_FAZER.some((g) => g.para === caminho);

/**
 * Um grupo do cabeçalho com um painel flutuante por baixo (B5c: «Criar», «Aprender», «Ferramentas»): o
 * botão tem o aspeto das outras páginas do cabeçalho; o conteúdo vem de `children`, que recebe `fechar`
 * para os seus próprios itens fecharem o painel ao escolher.
 */
function GrupoMenu({
  id,
  caminho,
  titulo,
  icone,
  ativo,
  children,
}: {
  id: string;
  caminho: string;
  titulo: string;
  icone: NomeIcone;
  ativo: boolean;
  children: (fechar: () => void) => ReactNode;
}) {
  const menu = useMenuFlutuante("esq");
  const { fechar } = menu;
  // biome-ignore lint/correctness/useExhaustiveDependencies: fecha-se quando a página muda
  useEffect(() => fechar(), [caminho, fechar]);
  return (
    <div className="grupo-menu">
      <button
        type="button"
        ref={menu.refBotao}
        className="nav-botao"
        aria-expanded={menu.aberto}
        aria-controls={`menu-${id}`}
        aria-current={ativo ? "page" : undefined}
        onClick={menu.alternar}
        data-testid={`nav-${id}`}
      >
        <Icone nome={icone} tamanho={18} />
        {titulo}
        <Icone nome="baixo" tamanho={14} />
      </button>
      {menu.aberto && (
        <ul id={`menu-${id}`} ref={menu.refPainel} className="painel-flutuante" style={menu.estilo}>
          {children(fechar)}
        </ul>
      )}
    </div>
  );
}

const ICONE_DO_TEMA: Record<Tema, NomeIcone> = { auto: "auto", claro: "sol", escuro: "lua" };

interface Props {
  tema: Tema;
  mudarTema: (t: Tema) => void;
  visual: Visual;
  mudarVisual: (v: Visual) => void;
  /** O `DONATIVO_URL` do servidor: vazio = sem botão de donativo. */
  donativoUrl?: string;
}

export function Cabecalho({ tema, mudarTema, visual, mudarVisual, donativoUrl = "" }: Props) {
  const { t, lingua, linguas, mudarLingua } = useI18n();
  const caminho = useLocalizacao().split("?")[0] ?? "";
  const topo = useRef<HTMLElement>(null);
  // as larguras reais vêm de um medidor sempre invisível e fora do fluxo (`medidorRef`, no fim do JSX), nunca do `.cluster`
  // visível: assim o cabeçalho que se vê nunca precisa de mostrar-se por completo só para se medir a si próprio (era a
  // causa real de um CLS medido em produção, ~0.14, não os anúncios — ver `_cabecalho.scss`, `.cluster-medidor`).
  const medidorRef = useRef<HTMLDivElement>(null);
  const [ocultos, setOcultos] = useState<ItemId[]>([]);
  const [pedidos, setPedidos] = useState(0); // um contador: pedir uma nova medição (o medidor já está sempre lá, só se lê de novo)
  const remedir = useCallback(() => setPedidos((n) => n + 1), []);
  const existentes = ORDEM.filter((id) => !SO_NO_MENU.includes(id) && (id !== "donativo" || donativoUrl));

  // biome-ignore lint/correctness/useExhaustiveDependencies: `existentes` só muda com o donativo, que já faz medir de novo
  useLayoutEffect(() => {
    const el = topo.current;
    const medidor = medidorRef.current;
    const marca = el?.querySelector<HTMLElement>(".marca");
    if (!el || !medidor || !marca) return;
    const css = getComputedStyle(el);
    const disponivel =
      el.clientWidth -
      (Number.parseFloat(css.paddingLeft) || 0) -
      (Number.parseFloat(css.paddingRight) || 0) -
      larguraPorExcesso(marca) -
      (Number.parseFloat(css.columnGap) || 0);
    const larguras = new Map<ItemId, number>();
    for (const item of medidor.querySelectorAll<HTMLElement>("[data-item]"))
      larguras.set(item.dataset.item as ItemId, larguraPorExcesso(item));
    // o botão do menu está sempre: o lugar dele sai à partida
    const livre = disponivel - LARGURA_DO_BURGER - FOLGA_ENTRE_ITENS;
    setOcultos(el.clientWidth ? calcularOcultos(livre, larguras, existentes) : []);
  }, [pedidos]);

  // volta a medir quando o espaço muda (largura da janela) ou o que se desenha muda (textos de outra língua, donativo, letras a carregar)
  // biome-ignore lint/correctness/useExhaustiveDependencies: estes valores só servem para disparar a nova medição
  useEffect(remedir, [remedir, lingua, visual, tema, donativoUrl]);
  // biome-ignore lint/correctness/useExhaustiveDependencies: o donativo acrescenta um item ao medidor, que também se observa
  useEffect(() => {
    const el = topo.current;
    const medidor = medidorRef.current;
    const marca = el?.querySelector<HTMLElement>(".marca");
    if (!el || !medidor || !marca || typeof ResizeObserver === "undefined") return;
    // também os itens e a marca: uma letra que chega depois de medir alarga-os e o cabeçalho partia para duas linhas (e em alguns temas
    // ficava assim). `flushSync`: o observador corre antes de o browser pintar, por isso as duas linhas nunca chegam ao ecrã
    const partes = [el, marca, ...medidor.querySelectorAll<HTMLElement>("[data-item]")];
    const larguras = () => partes.map((x) => x.offsetWidth).join("|");
    let antes = larguras();
    const observador = new ResizeObserver(() => {
      const agora = larguras();
      if (agora === antes) return;
      antes = agora;
      flushSync(remedir);
    });
    for (const x of partes) observador.observe(x);
    return () => observador.disconnect();
  }, [remedir, donativoUrl]);

  const burger = useMenuFlutuante("dir", 320, 200);
  const fecharBurger = burger.fechar;
  // biome-ignore lint/correctness/useExhaustiveDependencies: fecha-se quando a página muda
  useEffect(() => fecharBurger(), [caminho, fecharBurger]);

  const visivel = (id: ItemId) => existentes.includes(id) && !ocultos.includes(id);
  const escondido = (id: ItemId) =>
    SO_NO_MENU.includes(id) || (existentes.includes(id) && ocultos.includes(id));
  const item = (id: ItemId, filho: ReactNode) =>
    visivel(id) ? (
      <div className="item-cab" data-item={id} key={id}>
        {filho}
      </div>
    ) : null;

  // no cabeçalho vê-se só o código («PT»): a lista, transparente por cima, mantém os nomes completos e é o que se abre ao tocar
  const codigo = lingua.toUpperCase();
  const nomeLingua = linguas.find((l) => l.codigo === lingua)?.nome ?? codigo;
  const nomeSeletorLingua = `${t("m_idioma")}: ${nomeLingua} (${codigo})`;
  const seletorLingua = (
    <label className="seletor seletor-lingua" title={nomeLingua}>
      <Icone nome="globo" tamanho={18} />
      <span className="codigo-lingua" aria-hidden="true">
        {codigo}
      </span>
      <select
        value={lingua}
        onChange={(e) => mudarLingua(e.target.value)}
        data-testid="lingua"
        aria-label={nomeSeletorLingua}
      >
        {linguas.map((l) => (
          <option key={l.codigo} value={l.codigo}>
            {l.nome}
          </option>
        ))}
      </select>
    </label>
  );
  const seletorVisual = (
    <label className="seletor">
      <Icone nome="paleta" tamanho={18} />
      <span className="so-leitores">{t("web_visual")}</span>
      <select
        value={visual}
        onChange={(e) => mudarVisual(e.target.value as Visual)}
        data-testid="visual"
        aria-label={t("web_visual")}
      >
        {VISUAIS.map((v) => (
          <option key={v.id} value={v.id} title={v.descricao}>
            {v.nome}
          </option>
        ))}
      </select>
    </label>
  );
  const seletorTema = (
    <label className="seletor modo-tema">
      <Icone nome={ICONE_DO_TEMA[tema]} tamanho={18} />
      <span className="so-leitores">{t("mi_tema")}</span>
      <select
        value={tema}
        onChange={(e) => mudarTema(e.target.value as Tema)}
        data-testid="tema"
        aria-label={t("mi_tema")}
      >
        <option value="auto">{t("web_tema_auto")}</option>
        <option value="claro">{t("mi_tema_claro")}</option>
        <option value="escuro">{t("mi_tema_escuro")}</option>
      </select>
    </label>
  );

  const paginasVisiveis = PAGINAS.filter((p) => visivel(p.id));
  // qual dos três grupos é o primeiro item do menu «hambúrguer» (para lhe tirar a margem/borda do topo)
  const primeiroGrupoEscondido = (["criar", "aprender", "ferramentas"] as const).find(escondido);

  return (
    <header className="topo" ref={topo}>
      <Ligacao para="/" className="marca">
        <img src="/icone.svg" alt="" width={46} height={46} />
        {/* só em "/criar" (a ferramenta, desde o B5b): essa página não tem h1 próprio, usa este. A landing ("/") já tem o seu
            (`Landing.tsx`), e repetir aqui duplicava o h1 da página. */}
        {caminho === "/criar" ? (
          <h1 className="nome">{t("app_nome")}</h1>
        ) : (
          <p className="nome">{t("app_nome")}</p>
        )}
      </Ligacao>
      <div className="cluster">
        {(visivel("criar") ||
          visivel("aprender") ||
          visivel("ferramentas") ||
          paginasVisiveis.length > 0) && (
          <nav className="navegacao" aria-label={t("app_nome")}>
            {item(
              "criar",
              <GrupoMenu
                id="criar"
                caminho={caminho}
                titulo={t("web_menu_criar")}
                icone="bilhete"
                ativo={estaEmCriar(caminho)}
              >
                {(fechar) => (
                  <ItensDeCriar caminho={caminho} aoEscolher={fechar} testidDe={(id) => `nav-criar-${id}`} />
                )}
              </GrupoMenu>,
            )}
            {item(
              "aprender",
              <GrupoMenu
                id="aprender"
                caminho={caminho}
                titulo={t("web_menu_aprender")}
                icone="livro"
                ativo={estaEmAprender(caminho)}
              >
                {(fechar) => (
                  <LigacoesDeAprender
                    caminho={caminho}
                    aoEscolher={fechar}
                    testidDe={(para) => `nav-${para.slice(1)}`}
                  />
                )}
              </GrupoMenu>,
            )}
            {item(
              "ferramentas",
              <GrupoMenu
                id="ferramentas"
                caminho={caminho}
                titulo={t("web_menu_ferramentas")}
                icone="faiscas"
                ativo={estaEmFerramentas(caminho)}
              >
                {(fechar) => (
                  <ItensDeFerramentas
                    caminho={caminho}
                    aoEscolher={fechar}
                    testidDe={(id) => `nav-ferramentas-${id}`}
                  />
                )}
              </GrupoMenu>,
            )}
            {paginasVisiveis.map((p) =>
              item(
                p.id,
                <Ligacao
                  para={p.para}
                  aria-current={caminho === p.para ? "page" : undefined}
                  data-testid={`nav-${p.para.slice(1)}`}
                >
                  <Icone nome={p.icone} tamanho={18} />
                  {t(p.chave).replace(/…$/, "")}
                </Ligacao>,
              ),
            )}
          </nav>
        )}
        {item("donativo", <Donativo url={donativoUrl} variante="topo" />)}
        {item("partilhar", <Partilhar variante="topo" />)}
        {item("lingua", seletorLingua)}
        {item("visual", seletorVisual)}
        {item("tema", seletorTema)}
        {
          <div className="item-cab">
            <button
              type="button"
              ref={burger.refBotao}
              className="burger"
              aria-expanded={burger.aberto}
              aria-controls="menu-burger"
              aria-label={t("web_menu")}
              onClick={burger.alternar}
              data-testid="nav-burger"
            >
              <Icone nome="menu" tamanho={22} />
            </button>
            {burger.aberto && (
              <ul
                id="menu-burger"
                ref={burger.refPainel}
                className="painel-flutuante menu-burger"
                style={burger.estilo}
                aria-label={t("web_menu")}
              >
                {escondido("criar") && (
                  <>
                    <li
                      className={`menu-titulo ${primeiroGrupoEscondido === "criar" ? "menu-titulo-primeiro" : ""}`}
                      role="presentation"
                    >
                      {t("web_menu_criar")}
                    </li>
                    <ItensDeCriar
                      caminho={caminho}
                      aoEscolher={burger.fechar}
                      testidDe={(id) => `burger-criar-${id}`}
                    />
                  </>
                )}
                {escondido("aprender") && (
                  <>
                    <li
                      className={`menu-titulo ${primeiroGrupoEscondido === "aprender" ? "menu-titulo-primeiro" : ""}`}
                      role="presentation"
                    >
                      {t("web_menu_aprender")}
                    </li>
                    <LigacoesDeAprender
                      caminho={caminho}
                      aoEscolher={burger.fechar}
                      testidDe={(para) => `burger-${para.slice(1)}`}
                    />
                  </>
                )}
                {escondido("ferramentas") && (
                  <>
                    <li
                      className={`menu-titulo ${primeiroGrupoEscondido === "ferramentas" ? "menu-titulo-primeiro" : ""}`}
                      role="presentation"
                    >
                      {t("web_menu_ferramentas")}
                    </li>
                    <ItensDeFerramentas
                      caminho={caminho}
                      aoEscolher={burger.fechar}
                      testidDe={(id) => `burger-ferramentas-${id}`}
                    />
                  </>
                )}
                {PAGINAS.filter((p) => escondido(p.id)).map((p) => (
                  <li key={p.id}>
                    <Ligacao
                      para={p.para}
                      onClick={burger.fechar}
                      aria-current={caminho === p.para ? "page" : undefined}
                      data-testid={`burger-${p.id}`}
                    >
                      <Icone nome={p.icone} tamanho={18} />
                      {t(p.chave).replace(/…$/, "")}
                    </Ligacao>
                  </li>
                ))}
                {escondido("donativo") && (
                  <li>
                    <Donativo url={donativoUrl} variante="menu" />
                  </li>
                )}
                {escondido("partilhar") && <Partilhar variante="menu" aoEscolher={burger.fechar} />}
                {escondido("lingua") && (
                  <li>
                    <label className="seletor-menu">
                      {t("m_idioma")}
                      <select
                        value={lingua}
                        onChange={(e) => mudarLingua(e.target.value)}
                        data-testid="burger-lingua"
                      >
                        {linguas.map((l) => (
                          <option key={l.codigo} value={l.codigo}>
                            {l.nome}
                          </option>
                        ))}
                      </select>
                    </label>
                  </li>
                )}
                {escondido("visual") && (
                  <li>
                    <label className="seletor-menu">
                      {t("web_visual")}
                      <select
                        value={visual}
                        onChange={(e) => mudarVisual(e.target.value as Visual)}
                        data-testid="burger-visual"
                      >
                        {VISUAIS.map((v) => (
                          <option key={v.id} value={v.id}>
                            {v.nome}
                          </option>
                        ))}
                      </select>
                    </label>
                  </li>
                )}
                {escondido("tema") && (
                  <li>
                    <label className="seletor-menu">
                      {t("mi_tema")}
                      <select
                        value={tema}
                        onChange={(e) => mudarTema(e.target.value as Tema)}
                        data-testid="burger-tema"
                      >
                        <option value="auto">{t("web_tema_auto")}</option>
                        <option value="claro">{t("mi_tema_claro")}</option>
                        <option value="escuro">{t("mi_tema_escuro")}</option>
                      </select>
                    </label>
                  </li>
                )}
              </ul>
            )}
          </div>
        }
      </div>
      {/* Mede as larguras reais de TODOS os itens (mesmo os que não cabem) para o `useLayoutEffect` acima decidir o que
          sai para o menu. Fica sempre invisível e fora do fluxo (`.cluster-medidor`, CSS em `_cabecalho.scss`): o
          `.cluster` visível NUNCA precisa de se mostrar por completo só para se medir a si próprio — isso já chegou a
          quebrar para 2 linhas por um instante e empurrar o resto da página (um CLS medido em produção, ~0.14, que
          não era dos anúncios). Sem `data-testid` nem `onChange` a sério, de propósito: nunca pode duplicar o que os
          testes (e os leitores de ecrã) veem no `.cluster` real. */}
      <div className="cluster-medidor" ref={medidorRef} aria-hidden="true">
        {(existentes.includes("criar") ||
          existentes.includes("aprender") ||
          existentes.includes("ferramentas") ||
          PAGINAS.some((p) => existentes.includes(p.id))) && (
          <nav className="navegacao">
            {existentes.includes("criar") && (
              <div className="item-cab" data-item="criar">
                <button type="button" className="nav-botao" tabIndex={-1}>
                  <Icone nome="bilhete" tamanho={18} />
                  {t("web_menu_criar")}
                  <Icone nome="baixo" tamanho={14} />
                </button>
              </div>
            )}
            {existentes.includes("aprender") && (
              <div className="item-cab" data-item="aprender">
                <button type="button" className="nav-botao" tabIndex={-1}>
                  <Icone nome="livro" tamanho={18} />
                  {t("web_menu_aprender")}
                  <Icone nome="baixo" tamanho={14} />
                </button>
              </div>
            )}
            {existentes.includes("ferramentas") && (
              <div className="item-cab" data-item="ferramentas">
                <button type="button" className="nav-botao" tabIndex={-1}>
                  <Icone nome="faiscas" tamanho={18} />
                  {t("web_menu_ferramentas")}
                  <Icone nome="baixo" tamanho={14} />
                </button>
              </div>
            )}
            {PAGINAS.filter((p) => existentes.includes(p.id)).map((p) => (
              <div className="item-cab" data-item={p.id} key={p.id}>
                <span className="nav-botao" tabIndex={-1}>
                  <Icone nome={p.icone} tamanho={18} />
                  {t(p.chave).replace(/…$/, "")}
                </span>
              </div>
            ))}
          </nav>
        )}
        {existentes.includes("donativo") && (
          <div className="item-cab" data-item="donativo">
            <div className="donativo donativo-topo">
              <span className="donativo-botao" tabIndex={-1}>
                <Icone nome="coracao" />
                <span className="donativo-texto">{t("web_donativo")}</span>
              </span>
            </div>
          </div>
        )}
        <div className="item-cab" data-item="partilhar">
          <div className="partilhar partilhar-topo">
            <button type="button" className="partilhar-botao" tabIndex={-1}>
              <Icone nome="partilhar" />
              <span className="partilhar-texto">{t("web_partilhar")}</span>
            </button>
          </div>
        </div>
        <div className="item-cab" data-item="lingua">
          <span className="seletor seletor-lingua">
            <Icone nome="globo" tamanho={18} />
            <span className="codigo-lingua">{codigo}</span>
          </span>
        </div>
        <div className="item-cab" data-item="visual">
          <label className="seletor">
            <Icone nome="paleta" tamanho={18} />
            <span className="so-leitores">{t("web_visual")}</span>
            <select value={visual} onChange={() => undefined} tabIndex={-1}>
              {VISUAIS.map((v) => (
                <option key={v.id} value={v.id}>
                  {v.nome}
                </option>
              ))}
            </select>
          </label>
        </div>
        <div className="item-cab" data-item="tema">
          <label className="seletor modo-tema">
            <Icone nome={ICONE_DO_TEMA[tema]} tamanho={18} />
            <span className="so-leitores">{t("mi_tema")}</span>
            <select value={tema} onChange={() => undefined} tabIndex={-1}>
              <option value="auto">{t("web_tema_auto")}</option>
              <option value="claro">{t("mi_tema_claro")}</option>
              <option value="escuro">{t("mi_tema_escuro")}</option>
            </select>
          </label>
        </div>
      </div>
    </header>
  );
}
