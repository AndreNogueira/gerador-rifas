import { OutrosGuias } from "./IndiceGuias";
import { useI18n } from "./i18n";
import { Ligacao } from "./rota";

/**
 * `/`: a página inicial (desde o B5b uma landing explicativa com uma chamada a `/criar`, a ferramenta — antes disso
 * era a própria ferramenta; ver `Gerador.tsx`, agora em "/criar"). O título vem de `/api/textos` (`web_lp_nome`),
 * como as outras páginas (`App.tsx`): ao contrário de "/criar", já não precisa do título especial `t_inicio` de
 * `seo_textos` (ver `app.py`). O servidor já manda este texto no HTML estático para quem não corre JavaScript
 * (`seo._body_landing`); esta versão é a que o React monta por cima.
 */
export function Landing() {
  const { t } = useI18n();
  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia" data-testid="landing">
        <h1>{t("web_lp_nome")}</h1>
        <p className="texto-longo">{t("web_lp_texto")}</p>
        <p className="guia-ligacoes">
          <Ligacao para="/criar" className="botao" data-testid="landing-cta">
            {t("web_lp_cta")}
          </Ligacao>
          <Ligacao para="/tutorial" className="botao secundario">
            {t("tut_titulo")}
          </Ligacao>
          <Ligacao para="/video" className="botao secundario">
            {t("mi_video")}
          </Ligacao>
          <Ligacao para="/sobre" className="botao secundario">
            {t("mi_sobre")}
          </Ligacao>
        </p>
        <OutrosGuias menos="" titulo={t("web_comofazer_titulo")} />
      </article>
    </div>
  );
}
