import { useEffect, useState } from "react";
import { api, type PerguntaFrequente } from "./api";
import { OutrosGuias, useGuias } from "./IndiceGuias";
import { useI18n } from "./i18n";
import { Ligacao } from "./rota";

// as mesmas de `guias.PARA_PUBLICOS` (src/web/guias/__init__.py): os guias por público, para os cartões de "casos de uso".
const CASOS_DE_USO = ["escolas", "associacoes", "clubes", "bombeiros", "festas", "igrejas"];

/** As 3 primeiras perguntas da FAQ (o mesmo `/api/faq` que `Faq.tsx` usa): um resumo na landing, com ligação a todas. */
function usePerguntasTeaser(): PerguntaFrequente[] | null {
  const { lingua } = useI18n();
  const [perguntas, setPerguntas] = useState<PerguntaFrequente[] | null>(null);
  // biome-ignore lint/correctness/useExhaustiveDependencies: as perguntas pedem-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setPerguntas(null);
    api
      .faq()
      .then((d) => ativo && setPerguntas(d.perguntas.slice(0, 3)))
      .catch(() => ativo && setPerguntas([])); // sem isto a secção ficava presa em "a carregar" para sempre
    return () => {
      ativo = false;
    };
  }, [lingua]);
  return perguntas;
}

/**
 * `/`: a página inicial (desde o B5b uma landing explicativa com uma chamada a `/criar`, a ferramenta; ver `Gerador.tsx`,
 * agora em "/criar"). Reforçada nas issues #223/#228 a partir da pesquisa de palavras-chave e da maqueta aprovada: hero,
 * «como funciona» em 3 passos, destaques, casos de uso (ligados aos guias reais de `guias.PARA_PUBLICOS`, não a uma lista
 * genérica) e um resumo da FAQ. Sem imagens nem ícones novos (issue #225, LCP): só texto. O título vem de
 * `/api/textos` (`web_lp_nome`), como as outras páginas (`App.tsx`). O servidor já manda o mesmo conteúdo no HTML estático
 * para quem não corre JavaScript (`seo._body_landing`); esta versão é a que o React monta por cima.
 */
export function Landing() {
  const { t } = useI18n();
  const { guias } = useGuias();
  const perguntas = usePerguntasTeaser();
  const casos = guias?.filter((g) => CASOS_DE_USO.includes(g.nome)) ?? [];

  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia landing" data-testid="landing">
        <header className="landing-hero">
          <h1>{t("web_lp_nome")}</h1>
          <p className="texto-longo">{t("web_lp_texto")}</p>
          <p className="guia-ligacoes">
            <Ligacao para="/criar" className="botao" data-testid="landing-cta">
              {t("web_lp_cta")}
            </Ligacao>
            <a href="#como-funciona" className="botao secundario">
              {t("web_lp_ver_como")}
            </a>
          </p>
        </header>

        <section id="como-funciona" className="landing-seccao">
          <div className="landing-titulo-seccao">
            <h2>{t("web_lp_como_titulo")}</h2>
            <p>{t("web_lp_como_subtitulo")}</p>
          </div>
          <ol className="landing-passos">
            {(["1", "2", "3"] as const).map((n) => (
              <li key={n} className={`passo-${n}`}>
                <span className="landing-numero">{n}</span>
                <h3>{t(`web_lp_passo${n}_t`)}</h3>
                <p>{t(`web_lp_passo${n}_b`)}</p>
              </li>
            ))}
          </ol>
        </section>

        <section className="landing-seccao landing-destaques">
          <div className="landing-titulo-seccao">
            <h2>{t("web_lp_destaques_titulo")}</h2>
            <p>{t("web_lp_destaques_subtitulo")}</p>
          </div>
          <ul className="landing-grelha landing-grelha-4">
            {(["sorteio", "series", "linguas", "semconta"] as const).map((nome) => (
              <li key={nome}>
                <h3>{t(`web_lp_destaque_${nome}_t`)}</h3>
                <p>{t(`web_lp_destaque_${nome}_b`)}</p>
              </li>
            ))}
          </ul>
        </section>

        <section className="landing-seccao">
          <div className="landing-titulo-seccao">
            <h2>{t("web_lp_casos_titulo")}</h2>
            <p>{t("web_lp_casos_subtitulo")}</p>
          </div>
          <ul className="landing-grelha landing-grelha-3">
            {casos.map((g) => (
              <li key={g.nome} data-testid={`landing-caso-${g.nome}`}>
                <h3>{g.titulo}</h3>
                <p>{g.resumo}</p>
                <Ligacao para={g.caminho}>{t("web_lp_ver_guia")}</Ligacao>
              </li>
            ))}
          </ul>
        </section>

        {perguntas && perguntas.length > 0 && (
          <section className="landing-seccao" data-testid="landing-faq">
            <div className="landing-titulo-seccao">
              <h2>{t("web_faq")}</h2>
            </div>
            <div className="faq-lista">
              {perguntas.map((p) => (
                <details key={p.pergunta}>
                  <summary>{p.pergunta}</summary>
                  <p>{p.resposta}</p>
                </details>
              ))}
            </div>
            <p className="landing-faq-ver-todas">
              <Ligacao para="/perguntas-frequentes">{t("web_lp_faq_ver_todas")}</Ligacao>
            </p>
          </section>
        )}

        <section className="landing-cta-final">
          <h2>{t("web_lp_cta_final_titulo")}</h2>
          <p>{t("web_lp_cta_final_texto")}</p>
          <p className="guia-ligacoes">
            <Ligacao para="/criar" className="botao">
              {t("web_lp_cta")}
            </Ligacao>
          </p>
        </section>

        <p className="guia-ligacoes landing-ligacoes">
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
