import { useEffect, useState } from "react";
import { type ArtigoBlog, api } from "./api";
import { comLigacoes } from "./Guia";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";
import { Ligacao } from "./rota";
import { VideoYoutube } from "./VideoYoutube";

/** Um artigo do blog (B9): título, resumo, secções, o vídeo (só depois do clique) e os guias relacionados. Vem da API, um de cada vez. */
export function Blog({ nome }: { nome: string }) {
  const { lingua, t } = useI18n();
  const [artigo, setArtigo] = useState<ArtigoBlog | null>(null);
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: o artigo pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setArtigo(null);
    setErro("");
    api
      .artigoBlog(nome)
      .then((d) => ativo && setArtigo(d))
      .catch((e: unknown) => ativo && setErro(textoDoErro(e, t)));
    return () => {
      ativo = false;
    };
  }, [nome, lingua]);
  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia" data-testid={`blog-${nome}`}>
        <h1>{artigo ? artigo.titulo : "…"}</h1>
        {erro && <p role="alert">{erro}</p>}
        {!artigo && !erro && <p aria-busy="true">…</p>}
        {artigo && (
          <>
            <p className="texto-longo">{artigo.resumo}</p>
            {artigo.seccoes.map((s) => (
              <section key={s.titulo} className="guia-seccao">
                <h2>{s.titulo}</h2>
                {s.paragrafos.map((p) => (
                  <p key={p} className="texto-longo">
                    {comLigacoes(p, artigo.ligacoes)}
                  </p>
                ))}
                {s.lista.length > 0 && (
                  <ul className="guia-dicas">
                    {s.lista.map((item) => (
                      <li key={item}>{comLigacoes(item, artigo.ligacoes)}</li>
                    ))}
                  </ul>
                )}
              </section>
            ))}
            <VideoYoutube videoId={artigo.video_id} titulo={artigo.titulo} imagem={`/blog/${nome}.webp`} />
            <h2>{t("web_comofazer_titulo")}</h2>
            <ul className="lista-guias">
              {artigo.guias.map((g) => (
                <li key={g.caminho}>
                  <Ligacao para={g.caminho}>{g.titulo}</Ligacao>
                </li>
              ))}
            </ul>
            <p className="guia-ligacoes">
              <Ligacao para="/criar" className="botao">
                {t("web_lp_cta")}
              </Ligacao>
              <Ligacao para="/blog" className="botao secundario" data-testid="blog-indice">
                {t("web_menu_blog")}
              </Ligacao>
            </p>
          </>
        )}
        <Back />
      </article>
    </div>
  );
}
