import { useEffect, useState } from "react";
import { type ArtigoBlog, api } from "./api";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";
import { Ligacao } from "./rota";
import { VideoYoutube } from "./VideoYoutube";

/**
 * Um artigo do blog (B9): título, resumo, parágrafos e o vídeo — ou, sem `video_id` ainda, uma ligação ao canal do
 * YouTube verdadeiro (nunca se incorpora um vídeo que não existe: CLAUDE.md §4, os URLs vêm do dono).
 */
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
  useEffect(() => {
    if (artigo) document.title = `${artigo.titulo} | ${t("app_nome")}`;
  }, [artigo, t]);
  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia" data-testid={`blog-${nome}`}>
        <h1>{artigo ? artigo.titulo : "…"}</h1>
        {erro && <p role="alert">{erro}</p>}
        {!artigo && !erro && <p aria-busy="true">…</p>}
        {artigo && (
          <>
            <p className="texto-longo">{artigo.resumo}</p>
            {artigo.corpo.map((p) => (
              <p key={p} className="texto-longo">
                {p}
              </p>
            ))}
            <VideoYoutube videoId={artigo.video_id} titulo={artigo.titulo} />
            <p className="guia-ligacoes">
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
