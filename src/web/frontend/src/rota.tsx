import { type AnchorHTMLAttributes, type MouseEvent, useSyncExternalStore } from "react";
import { INCORPORADO } from "./caminhos";

// Um router mínimo: usa o History API. O FastAPI devolve o index.html para qualquer caminho que não seja da API.
// A língua vive no URL (SEO por língua, `docs/SEO.md`): o português sem prefixo (`/tutorial`) e as outras 21 com ele (`/en/tutorial`). Para o resto da
// app o caminho é sempre o «de dentro» (`/tutorial`): `useLocalizacao()` tira o prefixo e `navegar`/`Ligacao` põem o da língua atual.
const EVENTO = "rifas:navegar";

/** As línguas com prefixo no URL, pela ordem de `core.i18n.LINGUAS` sem o português (um teste confere com o servidor: `seo.LINGUAS_URL`). */
export const LINGUAS_COM_PREFIXO = [
  "pt-br",
  "en",
  "es",
  "fr",
  "de",
  "it",
  "nl",
  "pl",
  "sv",
  "cs",
  "ro",
  "el",
  "ru",
  "tr",
  "zh",
  "ja",
  "ko",
  "hi",
  "ca",
  "uk",
  "id",
  "vi",
];
/** Quantas línguas tem o site: as que levam prefixo e o português. */
export const N_LINGUAS = LINGUAS_COM_PREFIXO.length + 1;

const PREFIXO = new RegExp(`^/(${LINGUAS_COM_PREFIXO.join("|")})(?=/|$)`);
let linguaAtual: string | null = null;

/** A língua do prefixo do caminho (`/en/tutorial` → «en»), ou null se não tem (português). */
export function linguaDoCaminho(caminho: string = window.location.pathname): string | null {
  return PREFIXO.exec(caminho)?.[1] ?? null;
}

/** `/en/tutorial` → `/tutorial`; `/en` → `/`. */
export function semPrefixo(caminho: string): string {
  const resto = caminho.replace(PREFIXO, "");
  return resto === "" ? "/" : resto;
}

/** `/tutorial?p=2` → `/en/tutorial?p=2` (o português, o painel e o sorteio para outros sites não levam prefixo). */
export function comPrefixo(para: string, lingua: string | null): string {
  const i = para.search(/[?#]/);
  const caminho = i < 0 ? para : para.slice(0, i);
  const cauda = i < 0 ? "" : para.slice(i);
  if (!lingua || lingua === "pt" || !LINGUAS_COM_PREFIXO.includes(lingua)) return para;
  if (caminho.startsWith("/admin") || caminho === INCORPORADO) return para;
  return `/${lingua}${caminho === "/" ? "" : caminho}${cauda}`;
}

// A página de onde a pessoa veio dentro do site (só o caminho, sem língua nem parâmetros): `document.referrer` não muda na navegação interna.
let vista = semPrefixo(window.location.pathname);
let anterior = "";
function anotarPagina(): void {
  const atual = semPrefixo(window.location.pathname);
  if (atual === vista) return;
  anterior = vista;
  vista = atual;
}
window.addEventListener("popstate", anotarPagina);
window.addEventListener(EVENTO, anotarPagina);

/** A última página do site antes desta, ou "" se a pessoa chegou agora. */
export function paginaAnterior(): string {
  anotarPagina();
  return anterior;
}

/** O endereço completo de uma página nossa, para dar a outra pessoa: abre na língua em que se está (`https://…/en/criar`; em português sem prefixo). */
export function enderecoPublico(para: string): string {
  return window.location.origin + comPrefixo(para, linguaAtual ?? linguaDoCaminho());
}

/** Diz ao router a língua da interface: o URL passa a ter o prefixo certo (sem criar entrada no histórico) e as ligações atualizam-se. */
export function definirLinguaDaRota(lingua: string): void {
  linguaAtual = lingua;
  const alvo =
    comPrefixo(semPrefixo(window.location.pathname), lingua) + window.location.search + window.location.hash;
  if (alvo !== window.location.pathname + window.location.search + window.location.hash)
    window.history.replaceState(null, "", alvo);
  window.dispatchEvent(new Event(EVENTO));
}

function subscrever(aviso: () => void): () => void {
  window.addEventListener("popstate", aviso);
  window.addEventListener(EVENTO, aviso);
  return () => {
    window.removeEventListener("popstate", aviso);
    window.removeEventListener(EVENTO, aviso);
  };
}
const lerLocalizacao = () => semPrefixo(window.location.pathname) + window.location.search;
const lerBruta = () => window.location.pathname + window.location.search;
const lerLingua = () => linguaAtual;

/** O caminho atual, p.ex. «/tutorial?p=3». */
export function useLocalizacao(): string {
  return useSyncExternalStore(subscrever, lerLocalizacao, () => "/");
}

export function navegar(para: string, substituir = false): void {
  const destino = comPrefixo(para, linguaAtual ?? linguaDoCaminho());
  if (destino === lerBruta()) return;
  if (substituir) window.history.replaceState(null, "", destino);
  else window.history.pushState(null, "", destino);
  window.dispatchEvent(new Event(EVENTO));
}

/** O desenho da galeria pedido no endereço (`/criar?galeria=natal`); "" se nenhum. */
export function galeriaNoEndereco(pesquisa: string = window.location.search): string {
  return new URLSearchParams(pesquisa).get("galeria") ?? "";
}

export function Ligacao({
  para,
  onClick,
  ...resto
}: { para: string } & AnchorHTMLAttributes<HTMLAnchorElement>) {
  const lingua = useSyncExternalStore(subscrever, lerLingua, () => null); // reescreve o href quando a língua muda
  return (
    <a
      href={comPrefixo(para, lingua ?? linguaDoCaminho())}
      {...resto}
      onClick={(e: MouseEvent<HTMLAnchorElement>) => {
        onClick?.(e);
        if (
          e.defaultPrevented ||
          e.button !== 0 ||
          e.metaKey ||
          e.ctrlKey ||
          e.shiftKey ||
          e.altKey ||
          resto.target === "_blank"
        )
          return;
        e.preventDefault();
        navegar(para);
        window.scrollTo(0, 0);
      }}
    />
  );
}
