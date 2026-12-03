import { useEffect, useState } from "react";
import { api, ErroApi, type GlossarioDeTermos } from "./api";
import { useI18n } from "./i18n";
import { Voltar } from "./paginas";
import { Ligacao } from "./rota";

/** `/glossario-de-rifas`: termos do gerador e dos guias, explicados em linguagem simples (não é um guia «como fazer»: a forma
 * é termo+definição, não título+5 passos+3 dicas — ver `web/glossario.py`). */
export function Glossario() {
  const { lingua, t } = useI18n();
  const [dados, setDados] = useState<GlossarioDeTermos | null>(null);
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: o glossário pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setDados(null);
    setErro("");
    api
      .glossario()
      .then((d) => ativo && setDados(d))
      .catch((e: unknown) => ativo && setErro(e instanceof ErroApi ? e.message : String(e)));
    return () => {
      ativo = false;
    };
  }, [lingua]);
  useEffect(() => {
    if (dados) document.title = `${dados.titulo} | ${t("app_nome")}`;
  }, [dados, t]);
  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia" data-testid="glossario">
        <h1>{dados ? dados.titulo : "…"}</h1>
        {erro && <p role="alert">{erro}</p>}
        {!dados && !erro && <p aria-busy="true">…</p>}
        {dados && (
          <>
            <p className="texto-longo">{dados.intro}</p>
            <dl className="glossario-lista">
              {dados.termos.map((x) => (
                <div key={x.termo}>
                  <dt>{x.termo}</dt>
                  <dd>{x.definicao}</dd>
                </div>
              ))}
            </dl>
            <p className="guia-ligacoes">
              <Ligacao para="/como-fazer" className="botao secundario">
                {t("web_guia_todos")}
              </Ligacao>
            </p>
          </>
        )}
        <Voltar />
      </article>
    </div>
  );
}
