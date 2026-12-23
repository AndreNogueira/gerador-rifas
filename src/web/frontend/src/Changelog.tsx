import { type ReactNode, useEffect, useState } from "react";
import { api, type EntradaChangelog } from "./api";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";

/** A última versão da app Windows, descarregada direto do repositório público (só tem o programa, sem código-fonte). */
export const DESCARGA_WINDOWS =
  "https://github.com/AndreNogueira/gerador-rifas-windows/releases/latest/download/GeradorRifas.exe";

/** O Markdown que os itens usam (**negrito** e `código`), sem HTML: o mesmo que `_em_linha` no `seo.py`. */
function emLinha(texto: string): ReactNode[] {
  return texto.split(/(\*\*.+?\*\*|`[^`]+`)/).map((parte, i) => {
    if (parte.startsWith("**") && parte.endsWith("**") && parte.length > 4)
      // biome-ignore lint/suspicious/noArrayIndexKey: os pedaços de um texto fixo não mudam de ordem
      return <strong key={i}>{emLinha(parte.slice(2, -2))}</strong>;
    if (parte.startsWith("`") && parte.endsWith("`") && parte.length > 2)
      // biome-ignore lint/suspicious/noArrayIndexKey: idem
      return <code key={i}>{parte.slice(1, -1)}</code>;
    return parte;
  });
}

function Versao({ e }: { e: EntradaChangelog }) {
  const { t } = useI18n();
  return (
    <>
      <h2>
        {t("web_versao", { versao: e.versao })} <time dateTime={e.data}>{e.data}</time>
      </h2>
      {e.seccoes.map((s) => (
        <div key={s.titulo}>
          <h3>{s.titulo}</h3>
          <ul>
            {s.itens.map((i) => (
              <li key={i}>{emLinha(i)}</li>
            ))}
          </ul>
        </div>
      ))}
    </>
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
            {i === 0 || window.location.hash === `#${e.versao}` ? (
              <Versao e={e} />
            ) : (
              // as versões antigas ficam recolhidas: a lista toda era comprida demais
              <details>
                <summary>
                  {t("web_versao", { versao: e.versao })} <time dateTime={e.data}>{e.data}</time>
                </summary>
                <Versao e={e} />
              </details>
            )}
          </article>
        ))}
        <Back />
      </section>
    </div>
  );
}
