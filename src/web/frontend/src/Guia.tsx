import { useEffect, useState } from "react";
import { api, type GuiaDeTexto } from "./api";
import { formatarData } from "./dataSorteio";
import { OutrosGuias } from "./IndiceGuias";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";
import { Ligacao } from "./rota";

/** Guias com um resumo de uma linha sob o título, feito com os títulos dos passos (o mesmo que o servidor põe no HTML). */
const COM_RESUMO = new Set(["escolas"]);

/** Os caminhos dos guias «como fazer» (`web/guias`): o nome na API e o URL (o servidor tem a mesma tabela em `guias.CAMINHOS`). */
export const GUIAS: Record<string, string> = {
  "/rifas-para-escolas": "escolas",
  "/rifas-para-associacoes": "associacoes",
  "/rifas-para-clubes": "clubes",
  "/rifas-para-bombeiros": "bombeiros",
  "/rifas-para-festas": "festas",
  "/rifas-para-igrejas": "igrejas",
  "/como-numerar-bilhetes-de-rifa": "numerar",
  "/sorteio-de-rifa-verificavel": "sorteio",
  "/quantos-bilhetes-de-rifa-fazer": "quantos",
  "/como-fazer-o-precario-de-uma-festa": "precario",
  "/exemplo-de-rifa-resolvido": "exemplo",
  "/rifa-ou-outra-forma-de-angariar-fundos": "comparacao",
  "/rifas-para-graficas": "graficas",
};

/**
 * O guia de um TEMA liga à sua própria ferramenta (não ao gerador de rifas): `sorteio` → `/sorteio`, `precario` → `/precario`.
 * Os outros guias (por público) ligam ao gerador (`/criar`), que é a ferramenta deles.
 */
const FERRAMENTA_DO_GUIA: Record<string, { caminho: string; chave: string }> = {
  sorteio: { caminho: "/sorteio", chave: "web_sorteio" },
  precario: { caminho: "/precario", chave: "web_precario_titulo" },
};

/** O texto de um passo com os marcadores `{id}`/`{id:rótulo}` trocados por ligações às ferramentas (o mesmo que o servidor faz). */
export function comLigacoes(texto: string, destinos: GuiaDeTexto["ligacoes"] = {}) {
  // `split` com três grupos: [texto, marcador, id, rótulo, texto, …]
  const partes = texto.split(/(\{(\w+)(?::([^{}]*))?\})/);
  return partes.map((parte, i) => {
    if (i % 4 === 0) return parte;
    if (i % 4 !== 1) return null;
    const destino = destinos[partes[i + 1] ?? ""];
    if (!destino) return parte;
    return (
      <Ligacao key={partes[i + 1]} para={destino.caminho}>
        {partes[i + 2] ?? destino.nome}
      </Ligacao>
    );
  });
}

function TabelaDaFolha({ tabela }: { tabela: NonNullable<GuiaDeTexto["tabela"]> }) {
  return (
    <section data-testid="guia-tabela">
      <h2>{tabela.pergunta}</h2>
      <table>
        <thead>
          <tr>
            {tabela.cabecalho.map((c) => (
              <th key={c} scope="col">
                {c}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {tabela.linhas.map((linha) => (
            <tr key={linha.join("|")}>
              {linha.map((c, i) => (
                <td key={tabela.cabecalho[i]}>{c}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      <p>{tabela.exemplo}</p>
      <p className="suave">{tabela.nota}</p>
    </section>
  );
}

/**
 * «Como fazer uma rifa para a escola / a associação»: texto escrito (título, introdução, 5 passos e 3 dicas) na língua escolhida, que o servidor
 * também põe no HTML estático para os motores de pesquisa, e ligações para o gerador, o editor e o tutorial.
 */
export function Guia({ nome, responsavel }: { nome: string; responsavel: string }) {
  const { lingua, t } = useI18n();
  const [guia, setGuia] = useState<GuiaDeTexto | null>(null);
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: o guia pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setGuia(null);
    setErro("");
    api
      .guia(nome)
      .then((d) => ativo && setGuia(d))
      .catch((e: unknown) => ativo && setErro(textoDoErro(e, t)));
    return () => {
      ativo = false;
    };
  }, [nome, lingua]);
  return (
    <div className="pagina">
      <article className="cartao texto-pagina guia" data-testid={`guia-${nome}`}>
        <h1>{guia ? guia.titulo : "…"}</h1>
        {erro && <p role="alert">{erro}</p>}
        {!guia && !erro && <p aria-busy="true">…</p>}
        {guia && (
          <>
            <p className="suave guia-meta">
              {responsavel && (
                <>
                  <Ligacao para="/sobre" data-testid="guia-autor">
                    {t("web_guia_por", { nome: responsavel })}
                  </Ligacao>
                  {guia.data_modificacao && " · "}
                </>
              )}
              {guia.data_modificacao && (
                <time dateTime={guia.data_modificacao} data-testid="guia-data">
                  {t("web_guia_atualizado", {
                    data: formatarData(guia.data_modificacao, "longo", lingua),
                  })}
                </time>
              )}
            </p>
            {COM_RESUMO.has(nome) && (
              <p className="suave" data-testid="guia-resumo">
                {guia.passos.map((p) => p.titulo).join(" · ")}
              </p>
            )}
            <p className="texto-longo">{guia.intro}</p>
            <ol className="guia-passos">
              {guia.passos.map((p) => (
                <li key={p.titulo}>
                  <h2>{p.titulo}</h2>
                  <p>{comLigacoes(p.texto, guia.ligacoes)}</p>
                </li>
              ))}
            </ol>
            {guia.tabela && <TabelaDaFolha tabela={guia.tabela} />}
            <ul className="guia-dicas">
              {guia.dicas.map((d) => (
                <li key={d}>{d}</li>
              ))}
            </ul>
            {guia.metodo && (
              <section className="guia-metodo" data-testid="guia-metodo">
                <h2>{guia.metodo.titulo}</h2>
                <p>{guia.metodo.intro}</p>
                <p>{guia.metodo.dados}</p>
                <p>{guia.metodo.linguagem}</p>
                <ol>
                  {guia.metodo.passos.map((p) => (
                    <li key={p}>{p}</li>
                  ))}
                </ol>
                <p>
                  <Ligacao para={guia.metodo.ligacao} data-testid="guia-metodo-exemplo">
                    {guia.metodo.exemplo}
                  </Ligacao>
                </p>
                {/* biome-ignore lint/a11y/noNoninteractiveTabindex: a caixa desliza para o lado em ecrãs estreitos e tem de se alcançar com o teclado */}
                <pre tabIndex={0} dir="ltr">
                  {guia.metodo.codigo}
                </pre>
              </section>
            )}
            <p>{guia.fim}</p>
            {guia.frase_limite && <p>{guia.frase_limite}</p>}
            <p className="guia-ligacoes">
              {(() => {
                const ferramenta = FERRAMENTA_DO_GUIA[nome];
                return ferramenta ? (
                  <Ligacao para={ferramenta.caminho} className="botao" data-testid="guia-ferramenta">
                    {t(ferramenta.chave)}
                  </Ligacao>
                ) : (
                  <Ligacao para="/criar" className="botao" data-testid="guia-gerador">
                    {t("web_lp_cta")}
                  </Ligacao>
                );
              })()}
              {(nome === "quantos" || nome === "exemplo") && (
                <Ligacao para="/calculadora-de-rifa" className="botao secundario">
                  {t("web_calculadora")}
                </Ligacao>
              )}
              <Ligacao para="/editor" className="botao secundario">
                {t("web_editor")}
              </Ligacao>
              <Ligacao para="/tutorial" className="botao secundario">
                {t("tut_titulo")}
              </Ligacao>
            </p>
            <OutrosGuias menos={nome} />
          </>
        )}
        <Back />
      </article>
    </div>
  );
}
