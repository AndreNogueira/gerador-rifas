import { useEffect, useState } from "react";
import { useI18n } from "./i18n";
import { Icone } from "./icones";

const LIMIAR_PX = 400;

/*
 * O botão de voltar ao topo: fixo no canto inferior direito, só aparece depois de se descer mais de LIMIAR_PX (todas
 * as páginas, montado uma vez em App.tsx). Ao clicar volta suavemente ao topo, exceto para quem pede menos
 * movimento (`prefers-reduced-motion`). Sem equivalente na app Windows: numa janela desktop está tudo visível de
 * uma vez, não há scroll para "voltar" (ver justificação no PR do bloco B4).
 */
export function BotaoTopo() {
  const { t } = useI18n();
  const [visivel, setVisivel] = useState(false);

  useEffect(() => {
    const aoRolar = () => setVisivel(window.scrollY > LIMIAR_PX);
    aoRolar();
    window.addEventListener("scroll", aoRolar, { passive: true });
    return () => window.removeEventListener("scroll", aoRolar);
  }, []);

  if (!visivel) return null;

  return (
    <button
      type="button"
      className="botao-topo"
      data-testid="botao-topo"
      aria-label={t("web_topo")}
      onClick={() => {
        const suave = !window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
        window.scrollTo({ top: 0, behavior: suave ? "smooth" : "auto" });
      }}
    >
      <Icone nome="cima" />
    </button>
  );
}
