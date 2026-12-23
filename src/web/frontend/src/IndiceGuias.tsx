import { useEffect, useState } from "react";
import { AjudaAbas } from "./AjudaAbas";
import { api, type GuiaNaLista } from "./api";
import { useI18n } from "./i18n";
import { textoDoErro } from "./rede";
import { Ligacao } from "./rota";

/** Os guias «como fazer» na língua escolhida (o servidor devolve o título e o resumo de cada um; o mesmo que põe no HTML estático). */
export function useGuias(): { guias: GuiaNaLista[] | null; fraseLimite: string; erro: string } {
  const { lingua, t } = useI18n();
  const [guias, setGuias] = useState<GuiaNaLista[] | null>(null);
  const [fraseLimite, setFraseLimite] = useState("");
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: a lista pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setGuias(null);
    setErro("");
    api
      .guias()
      .then((d) => {
        if (!ativo) return;
        setGuias(d.guias);
        setFraseLimite(d.frase_limite ?? "");
      })
      .catch((e: unknown) => ativo && setErro(textoDoErro(e, t)));
    return () => {
      ativo = false;
    };
  }, [lingua]);
  return { guias, fraseLimite, erro };
}

export function ListaDeGuias({ guias }: { guias: GuiaNaLista[] }) {
  return (
    <ul className="lista-guias">
      {guias.map((g) => (
        <li key={g.nome}>
          <Ligacao para={g.caminho} data-testid={`indice-${g.nome}`}>
            {g.titulo}
          </Ligacao>
          : {g.resumo}
        </li>
      ))}
    </ul>
  );
}

/** `/como-fazer`: a página que lista todos os guias (a porta de entrada para quem procura «como fazer uma rifa»). */
export function IndiceGuias() {
  const { t } = useI18n();
  const { guias, fraseLimite, erro } = useGuias();
  useEffect(() => {
    document.title = `${t("web_comofazer_titulo")} | ${t("app_nome")}`;
  }, [t]);
  return (
    <div className="pagina">
      <AjudaAbas />
      <article className="cartao texto-pagina guia" data-testid="indice-guias">
        <h1>{t("web_comofazer_titulo")}</h1>
        <p className="texto-longo">{t("web_comofazer_intro")}</p>
        {erro && <p role="alert">{erro}</p>}
        {!guias && !erro && <p aria-busy="true">…</p>}
        {guias && <ListaDeGuias guias={guias} />}
        {fraseLimite && <p>{fraseLimite}</p>}
        <p className="guia-ligacoes">
          <Ligacao para="/criar" className="botao" data-testid="indice-gerador">
            {t("web_lp_cta")}
          </Ligacao>
          <Ligacao para="/glossario-de-rifas" className="botao secundario" data-testid="indice-glossario">
            {t("web_glossario")}
          </Ligacao>
        </p>
      </article>
    </div>
  );
}

/**
 * No fim de cada guia: as ligações para os outros guias e para o índice (ligações internas que ajudam quem lê e quem indexa).
 * «/criar» reutiliza-o sem excluir nenhum (`menos=""`), a página inicial excluindo os que já mostra em cartões (uma lista), e com o título do índice (`titulo`), para os seus próprios
 * guias e a sua ligação de entrada sobreviverem à montagem do React (ver `Gerador.tsx`): sem isto, a página inicial perdia
 * TODAS estas ligações depois de montar (só existiam no HTML estático do servidor, que o React substitui).
 */
export function OutrosGuias({ menos, titulo }: { menos: string | readonly string[]; titulo?: string }) {
  const { t } = useI18n();
  const { guias } = useGuias();
  if (!guias) return null;
  const excluidos = typeof menos === "string" ? [menos] : menos;
  return (
    <section className="outros-guias" data-testid="outros-guias">
      <h2>{titulo ?? t("web_guias_outros")}</h2>
      <ListaDeGuias guias={guias.filter((g) => !excluidos.includes(g.nome))} />
      <p>
        <Ligacao para="/como-fazer" data-testid="outros-guias-todos">
          {t("web_guia_todos")}
        </Ligacao>
      </p>
    </section>
  );
}
