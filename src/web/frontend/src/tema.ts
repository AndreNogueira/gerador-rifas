import { useCallback, useEffect, useState } from "react";
import { definirVisual } from "./api";
import { guardarPreferencia, lerPreferencia } from "./preferencias";
import { VISUAL_POR_OMISSAO, type Visual, visualValido } from "./temas";

/**
 * Claro/escuro (`data-tema`) e, separado, o tema visual (`data-visual`): cada tema visual tem as duas versões. Ficam em cookies
 * (`preferencias.ts`), que o `index.html` lê antes de pintar.
 */
export type Tema = "auto" | "claro" | "escuro";

function lido(): Tema {
  const v = lerPreferencia("tema");
  return v === "claro" || v === "escuro" ? v : "auto";
}

/**
 * A cor da barra do browser (`theme-color`, Android e app instalada) é a do topo da faixa atrás do cabeçalho (`--cor-barra` de cada
 * tema). Uma variável CSS devolve o texto tal como foi escrito (`light-dark(...)`): resolve-se numa sonda invisível.
 */
export function atualizarCorDaBarra(): void {
  const meta = document.querySelector('meta[name="theme-color"]');
  if (!meta || !getComputedStyle(document.documentElement).getPropertyValue("--cor-barra").trim()) return;
  const sonda = document.createElement("span");
  sonda.hidden = true;
  sonda.style.color = "var(--cor-barra)";
  document.body.appendChild(sonda);
  const cor = getComputedStyle(sonda).color;
  sonda.remove();
  if (cor) meta.setAttribute("content", cor);
}

export function aplicarTema(tema: Tema): void {
  const raiz = document.documentElement;
  if (tema === "auto")
    raiz.removeAttribute("data-tema"); // segue o sistema (prefers-color-scheme)
  else raiz.setAttribute("data-tema", tema === "claro" ? "light" : "dark");
  atualizarCorDaBarra();
}

export function useTema(): [Tema, (t: Tema) => void] {
  const [tema, setTema] = useState<Tema>(lido);
  useEffect(() => {
    aplicarTema(tema);
    // em automático o sistema pode passar a escuro com a página aberta
    const sistema = window.matchMedia?.("(prefers-color-scheme: dark)");
    sistema?.addEventListener?.("change", atualizarCorDaBarra);
    return () => sistema?.removeEventListener?.("change", atualizarCorDaBarra);
  }, [tema]);
  const mudar = useCallback((t: Tema) => {
    setTema(t);
    guardarPreferencia("tema", t === "auto" ? null : t);
  }, []);
  return [tema, mudar];
}

/**
 * O tema para quem nunca escolheu um: «Premiado», e em dezembro «Natal». Escolher o que seria o automático não deixa rasto
 * (volta ao automático); escolher outro (incluindo «Premiado» em dezembro) fica guardado. O `index.html` repete esta regra.
 */
export function visualPorEpoca(hoje: Date = new Date()): Visual {
  return hoje.getMonth() === 11 ? "natal" : VISUAL_POR_OMISSAO;
}

function visualLido(): Visual {
  const v = lerPreferencia("visual");
  return visualValido(v) ? v : visualPorEpoca();
}

export function aplicarVisual(visual: Visual): void {
  document.documentElement.setAttribute("data-visual", visual);
  definirVisual(visual);
  atualizarCorDaBarra();
}

export function useVisual(): [Visual, (v: Visual) => void] {
  const [visual, setVisual] = useState<Visual>(visualLido);
  useEffect(() => aplicarVisual(visual), [visual]);
  const mudar = useCallback((v: Visual) => {
    setVisual(v);
    guardarPreferencia("visual", v === visualPorEpoca() ? null : v);
  }, []);
  return [visual, mudar];
}
