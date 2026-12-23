import { useEffect, useState } from "react";
import { type ArtigoNaListaBlog, api } from "./api";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";
import { Ligacao } from "./rota";

/** Os artigos do blog na língua escolhida (`GET /api/blog`): o mesmo que o servidor põe no HTML estático de `/blog`. */
function useArtigosDoBlog(): { artigos: ArtigoNaListaBlog[] | null; erro: string } {
  const { lingua, t } = useI18n();
  const [artigos, setArtigos] = useState<ArtigoNaListaBlog[] | null>(null);
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: a lista pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setArtigos(null);
    setErro("");
    api
      .blog()
      .then((d) => ativo && setArtigos(d.artigos))
      .catch((e: unknown) => ativo && setErro(textoDoErro(e, t)));
    return () => {
      ativo = false;
    };
  }, [lingua]);
  return { artigos, erro };
}

/**
 * `/blog`: o índice do blog (B9). Infraestrutura por agora — o único artigo (`em-breve`) explica que os artigos a
 * sério vêm depois, a partir dos vídeos do canal do YouTube, por isso fica fora do mapa do site (`SEM_INDICE`).
 */
export function IndiceBlog() {
  const { t } = useI18n();
  const { artigos, erro } = useArtigosDoBlog();
  useEffect(() => {
    document.title = `${t("web_menu_blog")} | ${t("app_nome")}`;
  }, [t]);
  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia" data-testid="indice-blog">
        <h1>{t("web_menu_blog")}</h1>
        {erro && <p role="alert">{erro}</p>}
        {!artigos && !erro && <p aria-busy="true">…</p>}
        {artigos && (
          <ul className="lista-guias">
            {artigos.map((a) => (
              <li key={a.nome}>
                <Ligacao para={a.caminho} data-testid={`blog-indice-${a.nome}`}>
                  {a.titulo}
                </Ligacao>
                : {a.resumo}
              </li>
            ))}
          </ul>
        )}
        <Back />
      </article>
    </div>
  );
}
