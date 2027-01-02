import { useEffect, useState } from "react";
import { api, type PerguntaFrequente } from "./api";
import { useGuias } from "./IndiceGuias";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { Partilhar } from "./Partilhar";
import { Ligacao, N_LINGUAS } from "./rota";

// as mesmas de `guias.PARA_PUBLICOS` (src/web/guias/__init__.py): os guias por público, para os cartões de "casos de uso".
// O valor é o desenho da galeria que ilustra cada um (`public/landing/bilhete-<id>-<lg>.webp`, `scripts/gerar_imagens_landing.py`).
// «Para o resto da festa» (#281, #561): as mesmas ligações e descrições que `seo._party_tools_html`
const FERRAMENTAS_DA_FESTA = [
  ["/precario", "web_precario_titulo", "precario"],
  ["/cartaz", "web_cartaz_titulo", "cartaz"],
  ["/calendario-de-atividades", "web_calendario_titulo", "calendario"],
  ["/cartela-de-rifa", "web_cartela_titulo", "cartela"],
  ["/quadro-de-numeros", "web_quadro_titulo", "quadro"],
  ["/mapa-de-mesas", "web_mesas_titulo", "mesas"],
  ["/crachas-e-certificados", "web_crachas_titulo", "crachas"],
  ["/folhas-de-organizacao", "web_org_titulo", "org"],
  ["/cartoes-de-bingo", "web_bingo_titulo", "bingo"],
  ["/calculadora-de-rifa", "web_calculadora", "calculadora"],
  ["/sorteio", "web_sorteio", "sorteio"],
] as const;

// «Tudo o que precisa» (#561): os quatro cartões, como em `seo._body_landing`
const CARTOES_DA_RIFA = [
  ["criar", "/criar"],
  ["vendas", "/quadro-de-numeros"],
  ["sorteio", "/sorteio"],
  ["impressao", "/criar"],
] as const;
const VANTAGENS = ["gratis", "registo", "marca", "linguas", "privacidade"] as const;

const CASOS_DE_USO: Record<string, string> = {
  escolas: "escola",
  associacoes: "festival",
  clubes: "futebol",
  bombeiros: "bombeiros",
  festas: "santos",
  igrejas: "solidaria",
};
const NOMES_DOS_CASOS = Object.keys(CASOS_DE_USO);
// os guias que a página já mostra noutra secção: os cartões de cima e «Para gráficas» (em `seo._body_landing`, os mesmos)
const GUIAS_JA_MOSTRADOS = [...NOMES_DOS_CASOS, "graficas"];

/** Os desenhos em destaque (os nomes são próprios e não se traduzem, como em `Galeria.tsx`, que não se importa aqui: é do ficheiro do gerador). */
const DESENHOS = [
  { id: "natal", nome: "Natal" },
  { id: "arraial", nome: "Arraial" },
  { id: "primavera", nome: "Primavera" },
  { id: "carnaval", nome: "Carnaval" },
  { id: "pascoa", nome: "Páscoa" },
  { id: "halloween", nome: "Halloween" },
  { id: "magusto", nome: "Magusto" },
  { id: "cinema", nome: "Cinema" },
] as const;

/** Um bilhete da galeria, com o texto na língua da página. Com dimensões fixas (a página não salta) e `lazy`: só a folha do topo se carrega logo (LCP, issue #225). */
function Bilhete({ id, alt }: { id: string; alt: string }) {
  const { lingua } = useI18n();
  return (
    <img
      className="landing-bilhete"
      src={`/landing/bilhete-${id}-${lingua}.webp`}
      alt={alt}
      width={576}
      height={ALTURA_BILHETE}
      loading="lazy"
      decoding="async"
    />
  );
}
const ALTURA_BILHETE = 167;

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
 * «como funciona» em 3 passos, o que se faz com a rifa e as vantagens (#561), casos de uso (ligados aos guias reais de `guias.PARA_PUBLICOS`, não a uma lista
 * genérica) e um resumo da FAQ. As imagens (`public/landing/`, `scripts/gerar_imagens_landing.py`) são do próprio produto: a
 * folha numerada no topo, um recorte da ferramenta por passo e desenhos da galeria, tudo por língua. O título vem de
 * `/api/textos` (`web_lp_nome`), como as outras páginas (`App.tsx`). O servidor já manda o mesmo conteúdo no HTML estático
 * para quem não corre JavaScript (`seo._body_landing`); esta versão é a que o React monta por cima.
 */
export function Landing() {
  const { t, lingua } = useI18n();
  const { guias } = useGuias();
  const perguntas = usePerguntasTeaser();
  const casos = guias?.filter((g) => g.nome in CASOS_DE_USO) ?? [];
  const outrosGuias = guias?.filter((g) => !GUIAS_JA_MOSTRADOS.includes(g.nome)) ?? [];

  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia landing" data-testid="landing">
        <header className="landing-hero">
          <div>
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
          </div>
          <img
            className="landing-folha"
            src={`/landing/folha-${lingua}.webp`}
            alt={t("web_lp_img_folha")}
            width={640}
            height={906}
            fetchPriority="high"
          />
        </header>

        <section id="como-funciona" className="landing-seccao">
          <div className="landing-titulo-seccao">
            <h2>{t("web_lp_como_titulo")}</h2>
            <p>{t("web_lp_como_subtitulo")}</p>
          </div>
          <ol className="landing-passos">
            {(["1", "2", "3"] as const).map((n) => (
              <li key={n} className={`passo-${n}`}>
                <img
                  className="landing-recorte"
                  src={`/landing/passo-${n}-${lingua}.webp`}
                  alt=""
                  width={688}
                  height={412}
                  loading="lazy"
                  decoding="async"
                />
                <span className="landing-numero">{n}</span>
                <h3>{t(`web_lp_passo${n}_t`)}</h3>
                <p>{t(`web_lp_passo${n}_b`)}</p>
              </li>
            ))}
          </ol>
        </section>

        <section className="landing-seccao" data-testid="landing-galeria">
          <div className="landing-titulo-seccao">
            <h2>{t("web_lp_galeria_titulo")}</h2>
            <p>{t("web_lp_galeria_texto")}</p>
          </div>
          <ul className="landing-galeria">
            {DESENHOS.map((d) => (
              <li key={d.id}>
                <Ligacao para={`/criar?galeria=${d.id}`} data-testid={`landing-desenho-${d.id}`}>
                  <Bilhete id={d.id} alt={d.nome} />
                </Ligacao>
              </li>
            ))}
          </ul>
          <p className="guia-ligacoes">
            <Ligacao
              para="/criar?galeria=bosque"
              className="botao secundario"
              data-testid="landing-escolher-desenho"
            >
              {t("web_lp_galeria_cta")}
            </Ligacao>
            <Ligacao para="/modelos-de-rifa">{t("web_modelos_t")}</Ligacao>
          </p>
        </section>

        <section className="landing-seccao" data-testid="landing-funcionalidades">
          <div className="landing-titulo-seccao">
            <h2>{t("web_lp_destaques_titulo")}</h2>
          </div>
          <ul className="landing-grelha landing-grelha-4">
            {CARTOES_DA_RIFA.map(([nome, para]) => (
              <li key={nome} className="landing-cartao-ligacao">
                <h3>
                  <Ligacao para={para}>{t(`web_lp_fazer_${nome}_t`)}</Ligacao>
                </h3>
                <p>{t(`web_lp_fazer_${nome}_b`)}</p>
              </li>
            ))}
          </ul>
          <ul className="landing-vantagens" data-testid="landing-vantagens">
            {VANTAGENS.map((nome) => (
              <li key={nome}>{t(`web_lp_vant_${nome}`, { n_linguas: N_LINGUAS })}</li>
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
                <Bilhete id={CASOS_DE_USO[g.nome] ?? ""} alt="" />
                <h3>{g.titulo}</h3>
                <p>{t(`web_lp_caso_${g.nome}`)}</p>
                <Ligacao para={g.caminho}>{t("web_lp_ver_guia")}</Ligacao>
              </li>
            ))}
          </ul>
        </section>

        {/* as gráficas são um público principal, a par das associações e das escolas (issue #356) */}
        <section className="landing-seccao" data-testid="landing-graficas">
          <div className="landing-titulo-seccao">
            <h2>{t("web_graficas_t")}</h2>
            <p>{t("web_graficas_b")}</p>
          </div>
          <p className="guia-ligacoes">
            <Ligacao para="/rifas-para-graficas" className="botao secundario">
              {t("web_lp_ver_guia")}
            </Ligacao>
          </p>
        </section>

        <section className="landing-seccao" data-testid="landing-ferramentas">
          <div className="landing-titulo-seccao">
            <h2>{t("web_lp_ferramentas_titulo")}</h2>
          </div>
          <ul className="landing-grelha landing-grelha-3">
            {FERRAMENTAS_DA_FESTA.map(([para, chave, nome]) => (
              <li key={para} className="landing-cartao-ligacao">
                <h3>
                  <Ligacao para={para}>{t(chave)}</Ligacao>
                </h3>
                <p>{t(`web_lp_ferr_${nome}`)}</p>
              </li>
            ))}
          </ul>
        </section>

        <section className="landing-seccao" data-testid="landing-guias">
          <div className="landing-titulo-seccao">
            <h2>{t("web_comofazer_titulo")}</h2>
          </div>
          <p className="guia-ligacoes">
            {outrosGuias.map((g) => (
              <Ligacao key={g.nome} para={g.caminho} className="botao secundario">
                {g.titulo}
              </Ligacao>
            ))}
            <Ligacao para="/como-fazer" className="botao secundario" data-testid="landing-guias-todos">
              {t("web_guia_todos")}
            </Ligacao>
          </p>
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

        <section className="landing-participar" data-testid="landing-participar">
          <div>
            <h2>{t("web_partilhar")}</h2>
            <p>{t("web_partilhar_chamada")}</p>
            <Partilhar variante="pagina" />
          </div>
          <div>
            <h2>{t("web_comentarios")}</h2>
            <p>{t("web_op_intro", { app: t("app_nome") })}</p>
            <p className="guia-ligacoes">
              <Ligacao para="/opiniao" className="botao" data-testid="landing-comentar">
                <Icone nome="comentario" />
                {t("web_com_escrever")}
              </Ligacao>
              <Ligacao para="/comentarios" className="botao secundario">
                {t("web_comentarios")}
              </Ligacao>
            </p>
          </div>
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
      </article>
    </div>
  );
}
