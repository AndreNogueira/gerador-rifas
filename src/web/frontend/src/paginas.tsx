import { useEffect, useState } from "react";
import { AjudaAbas } from "./AjudaAbas";
import { api, type Tutorial as TutorialDados } from "./api";
import { capaDoVideo } from "./capas";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { textoDoErro } from "./rede";
import { Ligacao, N_LINGUAS, navegar, useLocalizacao } from "./rota";

function useTutorial(): { dados: TutorialDados | null; erro: string } {
  const { lingua, t } = useI18n();
  const [dados, setDados] = useState<TutorialDados | null>(null);
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: o tutorial pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setErro("");
    api
      .tutorial()
      .then((d) => ativo && setDados(d))
      .catch((e: unknown) => ativo && setErro(textoDoErro(e, t)));
    return () => {
      ativo = false;
    };
  }, [lingua]);
  return { dados, erro };
}

/** Volta a `/criar` (a ferramenta), nunca a `/` (a página inicial, desde o B5b): quem lê o tutorial, o vídeo ou outra
 * página secundária quer voltar a criar as rifas, não a uma página de apresentação (o mesmo critério de `_back_link` em
 * `seo.py`, para quem não corre JavaScript). */
export function Back() {
  const { t } = useI18n();
  return (
    <Ligacao para="/criar" className="botao secundario voltar">
      <Icone nome="esquerda" />
      {t("web_voltar")}
    </Ligacao>
  );
}

/** As outras ferramentas da festa chamam quem também tem rifa ao gerador (#281; o mesmo que `seo._raffle_link`). */
export function LigacaoParaRifas() {
  const { t } = useI18n();
  return (
    <Ligacao para="/criar" className="guia-ligacoes">
      {t("web_festa_rifa")}
    </Ligacao>
  );
}

/** O tutorial passo a passo (os mesmos tópicos da app Windows), com «Anterior»/«Seguinte» e o tópico em `?p=`. */
export function Tutorial() {
  const { t } = useI18n();
  const localizacao = useLocalizacao();
  const { dados, erro } = useTutorial();
  const pedido = Number(new URLSearchParams(localizacao.split("?")[1] ?? "").get("p"));
  const topicos = dados?.topicos ?? [];
  const atual = topicos.length
    ? Math.min(Math.max(Number.isFinite(pedido) ? pedido : 0, 0), topicos.length - 1)
    : 0;
  const ir = (i: number) => navegar(`/tutorial?p=${i}`, true);
  return (
    <div className="pagina">
      <AjudaAbas />
      <h1>{t("tut_titulo")}</h1>
      {erro && <p role="alert">{erro}</p>}
      {!dados && !erro && <p aria-busy="true">…</p>}
      {topicos.length > 0 && (
        <div className="tutorial">
          <nav className="topicos" aria-label={t("tut_titulo")} data-testid="topicos">
            {topicos.map((p, i) => (
              <button
                key={p.menu}
                type="button"
                className={`topico${i === atual ? " atual" : ""}`}
                aria-current={i === atual ? "page" : undefined}
                onClick={() => ir(i)}
                data-testid={`topico-${i}`}
              >
                {p.menu.trim()}
              </button>
            ))}
          </nav>
          {/* todos os tópicos ficam na página (motores de pesquisa e Ctrl+F veem o mesmo que o HTML do servidor); só o
              escolhido está à vista, e só ele carrega o vídeo e as imagens (#320) */}
          {topicos.map((topico, i) => (
            <article
              key={topico.menu}
              className="cartao"
              hidden={i !== atual}
              data-testid={i === atual ? "topico" : undefined}
            >
              <h2>{topico.titulo}</h2>
              <p className="texto-longo">{topico.texto}</p>
              {i === atual && (
                <>
                  {topico.video && (
                    <video
                      className="video"
                      src={topico.video}
                      poster={capaDoVideo(topico.video)}
                      controls
                      preload="metadata"
                      aria-label={`${t("tut_ver_video")}: ${topico.titulo}`}
                      data-testid="video-topico"
                    >
                      <track kind="captions" />
                    </video>
                  )}
                  {topico.imagens.map((img) => (
                    <img
                      key={img.url}
                      src={img.url}
                      alt={topico.titulo}
                      loading="lazy"
                      className="imagem-tutorial"
                      style={img.largura ? { width: `min(100%, ${img.largura}px)` } : undefined}
                    />
                  ))}
                  <div className="botoes">
                    <button
                      type="button"
                      className="secundario"
                      disabled={atual === 0}
                      onClick={() => ir(atual - 1)}
                    >
                      <Icone nome="anterior" />
                      {t("tut_ant")}
                    </button>
                    <button
                      type="button"
                      className="secundario"
                      disabled={atual >= topicos.length - 1}
                      onClick={() => ir(atual + 1)}
                    >
                      {t("tut_seg")}
                      <Icone nome="seguinte" />
                    </button>
                    <span className="suave">
                      {atual + 1} / {topicos.length}
                    </span>
                  </div>
                </>
              )}
            </article>
          ))}
        </div>
      )}
      <Back />
    </div>
  );
}

/** O vídeo tutorial (há em português e inglês; para as outras línguas vale o que `core.tutorial.ficheiro_video` escolher, e se não houver diz-se que falta). */
export function Video() {
  const { t, lingua } = useI18n();
  const { dados, erro } = useTutorial();
  return (
    <div className="pagina">
      <AjudaAbas />
      <h1>{t("mi_video")}</h1>
      {erro && <p role="alert">{erro}</p>}
      {!dados && !erro && <p aria-busy="true">…</p>}
      {dados &&
        (dados.video ? (
          <video
            className="video"
            src={dados.video}
            poster={capaDoVideo(dados.video)}
            controls
            preload="metadata"
            data-testid="video"
          >
            <track kind="captions" />
          </video>
        ) : (
          <p className="cor-erro" data-testid="video-falta">
            {t("video_falta", { nome: `tutorial_${lingua}.mp4` })}
          </p>
        ))}
      <Back />
    </div>
  );
}

/** «Acerca de»: o texto da app Windows, sem a linha das bibliotecas dela (aqui são outras). */
export function About({
  versao,
  responsavel,
  contacto,
  donativos,
  publicidade,
}: {
  versao: string;
  responsavel: string;
  contacto: boolean;
  donativos: boolean;
  publicidade: boolean;
}) {
  const { t } = useI18n();
  const app = t("app_nome");
  // a 1.ª linha do texto da app («Nome» e «Versão x.y.z») é o subtítulo; o texto comprido de «Acerca de» é só do site (a app Windows usa o curto)
  const subtitulo = t("sobre_texto", { app, versao }).split("\n\n")[0] ?? "";
  const base = t("web_sobre_corpo", { app, n_linguas: N_LINGUAS })
    .split("\n\n")
    .filter((p) => p.trim());
  // «Quem o faz» logo a seguir ao subtítulo, e só com RESPONSAVEL configurado no servidor (o mesmo nome dos Termos/Privacidade: nunca
  // inventado nem vindo do código)
  const paragrafos = responsavel ? [t("web_sobre_quem", { app, nome: responsavel }), ...base] : base;
  // como o serviço se paga: só o que está ligado no servidor (as mesmas frases de `textos_legais.financiamento`)
  if (donativos) paragrafos.push(t("web_sobre_donativos"));
  if (publicidade) paragrafos.push(t("web_sobre_publicidade"));
  return (
    <div className="pagina">
      <section className="cartao sobre">
        <h1>{t("mi_sobre").replace(/…$/, "")}</h1>
        <p className="suave sobre-versao" data-testid="sobre-texto">
          {subtitulo.replace("\n", " · ")}
        </p>
        <div className="sobre-corpo" data-testid="sobre-corpo">
          {paragrafos.map((p) => {
            // «**Título.** texto»: o título a negrito abre o parágrafo
            const m = /^\*\*(.+?)\*\*\s*([\s\S]*)$/.exec(p);
            return (
              <p key={p} className="texto-longo">
                {m ? (
                  <>
                    <strong>{m[1]}</strong> {m[2]}
                  </>
                ) : (
                  p
                )}
              </p>
            );
          })}
        </div>
        <p className="suave">FastAPI · React · pypdf · pypdfium2 · Pillow</p>
        {/* o endereço de contacto só se mostra em «/contacto»; as mesmas ligações do HTML do servidor */}
        {contacto && (
          <p>
            <Ligacao para="/contacto">{t("web_contacto")}</Ligacao>
          </p>
        )}
        <p>
          <Ligacao para="/tutorial">{t("tut_titulo")}</Ligacao>
        </p>
        <p>
          <Ligacao para="/como-fazer">{t("web_comofazer_titulo")}</Ligacao>
        </p>
        <Back />
      </section>
    </div>
  );
}

/** issue #242: divulgação da API pública v1 (já existente em `api_v1.py`/`chaves_api.py`), ligando ao Swagger real do servidor —
 * sem formulário próprio de pedido de chave aqui (o Swagger já tem o `POST /signup` pronto a experimentar). */
export function Api() {
  const { t } = useI18n();
  const paragrafos = t("web_api_texto")
    .split("\n\n")
    .filter((p) => p.trim());
  return (
    <div className="pagina">
      <section className="cartao sobre">
        <h1>API</h1>
        {paragrafos.map((p) => (
          <p key={p} className="texto-longo">
            {p}
          </p>
        ))}
        <p>
          <a href="/api/v1/docs">/api/v1/docs</a>
        </p>
        <p>
          <Ligacao para="/rifas-para-graficas">{t("web_graficas_t")}</Ligacao>
        </p>
        <p>
          <Ligacao para="/sobre">{t("mi_sobre").replace(/…$/, "")}</Ligacao>
        </p>
        <Back />
      </section>
    </div>
  );
}
