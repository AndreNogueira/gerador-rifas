import { type ReactNode, useCallback, useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { Icone } from "./icones";

/** Quanto do resultado tem de caber no ecrã para se dar por visto (o visor é mais alto do que um telemóvel). */
const BASTA_VER_PX = 280;

const menosMovimento = () => !!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

/** O elemento está à vista: inteiro, ou pelo menos o seu início. */
export function aVista(el: Element): boolean {
  const r = el.getBoundingClientRect();
  const altura = document.documentElement.clientHeight || window.innerHeight;
  return r.top >= 0 && r.top + Math.min(r.height, BASTA_VER_PX) <= altura;
}

/** A pessoa está a escrever num campo: não se lhe mexe no ecrã nem se lhe tira o foco. */
function aEscrever(): boolean {
  const el = document.activeElement;
  return (
    el instanceof HTMLTextAreaElement ||
    el instanceof HTMLSelectElement ||
    (el instanceof HTMLInputElement && !["button", "checkbox", "radio", "file"].includes(el.type))
  );
}

/** Desliza até `el` e, com `foco`, põe lá o foco (o elemento precisa de `tabIndex={-1}`). */
function irAte(el: HTMLElement, foco: boolean): void {
  if (foco) el.focus({ preventScroll: true });
  // o que é mais alto do que o ecrã começa em cima; o resto fica ao meio
  const alto = el.getBoundingClientRect().height > window.innerHeight * 0.8;
  el.scrollIntoView({ behavior: menosMovimento() ? "auto" : "smooth", block: alto ? "start" : "center" });
}

interface Pronto {
  el: HTMLElement;
  texto: string;
}

/**
 * Leva a pessoa ao resultado do botão em que ela tocou (issues #274 e #373): no telemóvel, a pré-visualização e os ficheiros aparecem fora do ecrã.
 * - `tocou()` no início de cada ação: só um toque da própria pessoa dá direito a mexer no ecrã.
 * - `mostrar(el, texto)` quando o resultado está pronto. Já à vista: nada. Se desde o toque a pessoa mexeu na página (rolou, tocou, escreveu) ou está
 *   num campo: em vez de deslizar, um aviso fixo com `texto` que leva lá quando ela quiser.
 * `aviso` é esse aviso, para desenhar na página.
 */
export function useResultado(): {
  tocou: () => void;
  mostrar: (el: HTMLElement | null, texto: string, foco?: boolean) => void;
  aviso: ReactNode;
} {
  const mexeu = useRef(false);
  const [pronto, setPronto] = useState<Pronto | null>(null);

  useEffect(() => {
    const marcar = (e: Event) => {
      const alvo = e.target instanceof Element ? e.target : null;
      if (!alvo?.closest("dialog")) mexeu.current = true; // responder a uma janela nossa não conta
    };
    const eventos = ["pointerdown", "wheel", "touchmove", "keydown"] as const;
    for (const n of eventos) window.addEventListener(n, marcar, { passive: true, capture: true });
    return () => {
      for (const n of eventos) window.removeEventListener(n, marcar, { capture: true });
    };
  }, []);

  // o aviso sai sozinho quando a pessoa chega ao resultado
  useEffect(() => {
    if (!pronto) return;
    const ver = () => {
      if (!pronto.el.isConnected || aVista(pronto.el)) setPronto(null);
    };
    window.addEventListener("scroll", ver, { passive: true });
    window.addEventListener("resize", ver);
    return () => {
      window.removeEventListener("scroll", ver);
      window.removeEventListener("resize", ver);
    };
  }, [pronto]);

  const tocou = useCallback(() => {
    mexeu.current = false;
    setPronto(null);
  }, []);
  const mostrar = useCallback((el: HTMLElement | null, texto: string, foco = true) => {
    if (!el || aVista(el)) return;
    if (!mexeu.current && !aEscrever()) irAte(el, foco);
    else if (foco) setPronto({ el, texto }); // sem foco é só o andamento: não merece um aviso
  }, []);

  // fora da coluna do gerador, que tem `filter` (um `position: fixed` lá dentro prende-se a ela); a região está sempre lá, para o aviso ser lido
  const aviso = createPortal(
    <div className="aviso-pronto" role="status">
      {pronto && (
        <button
          type="button"
          data-testid="aviso-pronto"
          onClick={() => {
            setPronto(null);
            irAte(pronto.el, true);
          }}
        >
          <Icone nome="olho" />
          {pronto.texto}
        </button>
      )}
    </div>,
    document.body,
  );
  return { tocou, mostrar, aviso };
}
