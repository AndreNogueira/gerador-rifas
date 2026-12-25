import { type ReactNode, useEffect, useState } from "react";
import { api, type EntradaChangelog } from "./api";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";
import { Ligacao } from "./rota";

/** A última versão da app Windows, descarregada direto do repositório público (só tem o programa, sem código-fonte). */
export const DESCARGA_WINDOWS =
  "https://github.com/AndreNogueira/gerador-rifas-windows/releases/latest/download/GeradorRifas.exe";

/** Só caminhos do próprio site (o mesmo que `changelog.LIGACAO`). */
const LIGACAO = /^\[([^\]]+)\]\((\/[a-z0-9-]+(?:\/[a-z0-9-]+)*)\)$/;

/** O Markdown que os itens usam (**negrito**, `código` e ligações internas), sem HTML: o mesmo que `_em_linha` no `seo.py`. */
function emLinha(texto: string): ReactNode[] {
  return texto.split(/(\*\*.+?\*\*|`[^`]+`|\[[^\]]+\]\(\/[a-z0-9-]+(?:\/[a-z0-9-]+)*\))/).map((parte, i) => {
    const ligacao = LIGACAO.exec(parte);
    if (ligacao)
      return (
        // biome-ignore lint/suspicious/noArrayIndexKey: idem
        <Ligacao key={i} para={ligacao[2] as string}>
          {ligacao[1]}
        </Ligacao>
      );
    if (parte.startsWith("**") && parte.endsWith("**") && parte.length > 4)
      // biome-ignore lint/suspicious/noArrayIndexKey: os pedaços de um texto fixo não mudam de ordem
      return <strong key={i}>{emLinha(parte.slice(2, -2))}</strong>;
    if (parte.startsWith("`") && parte.endsWith("`") && parte.length > 2)
      // biome-ignore lint/suspicious/noArrayIndexKey: idem
      return <code key={i}>{parte.slice(1, -1)}</code>;
    return parte;
  });
}

/** Uma versão, que abre e fecha. Numa versão com resumo (as grandes), cada secção também: fica à vista só o que importa e quantos pontos há. */
function Versao({ e, aberta }: { e: EntradaChangelog; aberta: boolean }) {
  const { t } = useI18n();
  const recolher = !!e.resumo?.length;
  const lista = (itens: string[]) => (
    <ul>
      {itens.map((i) => (
        <li key={i}>{emLinha(i)}</li>
      ))}
    </ul>
  );
  return (
    <details className="versao" open={aberta}>
      <summary>
        <h2>
          {t("web_versao", { versao: e.versao })} <time dateTime={e.data}>{e.data}</time>
        </h2>
      </summary>
      <div className="versao-corpo">
        {recolher && <div data-testid={`resumo-${e.versao}`}>{lista(e.resumo as string[])}</div>}
        {e.seccoes.map((s) =>
          recolher ? (
            <details key={s.titulo} className="versao-seccao">
              <summary>
                <h3>
                  {s.titulo} <span className="suave">({s.itens.length})</span>
                </h3>
              </summary>
              {lista(s.itens)}
            </details>
          ) : (
            <div key={s.titulo}>
              <h3>{s.titulo}</h3>
              {lista(s.itens)}
            </div>
          ),
        )}
      </div>
    </details>
  );
}

/** O changelog: em português é o completo (`src/web/CHANGELOG.md`); nas outras línguas o servidor devolve um resumo traduzido de cada versão. */
export function Changelog() {
  const { t, lingua } = useI18n();
  const [entradas, setEntradas] = useState<EntradaChangelog[] | null>(null);
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: o changelog pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setErro("");
    api
      .changelog()
      .then((d) => ativo && setEntradas(d.entradas))
      .catch((e: unknown) => ativo && setErro(textoDoErro(e, t)));
    return () => {
      ativo = false;
    };
  }, [lingua]);
  // «/changelog#4.0.0»: a lista chega depois da página, por isso o browser não salta sozinho para a âncora
  useEffect(() => {
    const id = decodeURIComponent(window.location.hash.slice(1));
    if (entradas && id) document.getElementById(id)?.scrollIntoView?.();
  }, [entradas]);
  return (
    <div className="pagina">
      <section className="cartao changelog">
        <h1>Changelog</h1>
        <p className="suave">{t("web_changelog_sub")}</p>
        <p>
          <a
            className="botao secundario"
            href={DESCARGA_WINDOWS}
            rel="noopener noreferrer"
            data-testid="descarga-windows"
          >
            {t("web_changelog_windows")}
          </a>
        </p>
        {lingua !== "pt" && (
          <p className="aviso-pagina" data-testid="changelog-resumo">
            {t("web_changelog_resumo")}
          </p>
        )}
        {erro && <p role="alert">{erro}</p>}
        {!entradas && !erro && <p aria-busy="true">…</p>}
        {entradas?.map((e, i) => (
          <article key={e.versao} id={e.versao} data-testid={`versao-${e.versao}`}>
            <Versao e={e} aberta={i === 0 || window.location.hash === `#${e.versao}`} />
          </article>
        ))}
        <Back />
      </section>
    </div>
  );
}
