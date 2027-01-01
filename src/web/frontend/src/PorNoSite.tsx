import { useId, useRef, useState } from "react";
import { INCORPORADO } from "./caminhos";
import { useI18n } from "./i18n";
import type { Sorteado } from "./sorteioLigacao";

const paraAtributo = (v: string) =>
  v.replaceAll("&", "&amp;").replaceAll('"', "&quot;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");

/** O código HTML que mostra a página reduzida do sorteio; com um sorteio feito, a pesquisa e o fragmento são os da ligação que o repete. */
export function codigoHtml(
  titulo: string,
  lingua: string,
  sorteio?: { pesquisa: string; fragmento: string } | null,
): string {
  const extra = sorteio ? `&${sorteio.pesquisa.slice(1)}${sorteio.fragmento}` : "";
  const endereco = `${window.location.origin}${INCORPORADO}?lingua=${lingua}${extra}`;
  return `<iframe src="${paraAtributo(endereco)}" title="${paraAtributo(titulo)}" width="100%" height="640" style="border:0" loading="lazy"></iframe>`;
}

/** «Pôr no meu site» (#512): o código a colar. Com um resultado à vista mostra esse sorteio; sem ele, um sorteador por preencher. */
export function PorNoSite({ sorteio }: { sorteio: Sorteado | null }) {
  const { t, lingua } = useI18n();
  const [aberto, setAberto] = useState(false);
  const [copiado, setCopiado] = useState("");
  const caixa = useRef<HTMLTextAreaElement>(null);
  const id = useId();
  const naoCabe = sorteio?.lista?.cabe === false; // a página reduzida não tem onde abrir o ficheiro que falta
  const codigo = codigoHtml(t("web_sorteio"), lingua, sorteio);

  const copiar = async () => {
    caixa.current?.select(); // sem acesso à área de transferência, fica escolhido para copiar à mão
    try {
      await navigator.clipboard.writeText(codigo);
      setCopiado(codigo);
    } catch {
      setCopiado("");
    }
  };

  return (
    <div className="por-no-site">
      <div className="botoes">
        <button
          type="button"
          className="secundario"
          aria-expanded={aberto}
          aria-controls={id}
          onClick={() => setAberto((a) => !a)}
          data-testid="sorteio-site"
        >
          {t("web_site_botao")}
        </button>
      </div>
      {aberto && (
        <div id={id} data-testid="sorteio-site-painel">
          {naoCabe ? (
            <p className="cor-aviso" data-testid="sorteio-site-nao-cabe">
              {t("web_site_nao_cabe")}
            </p>
          ) : (
            <>
              <p>{t(sorteio ? "web_site_feito" : "web_site_vazio")}</p>
              <label>
                {t("web_site_codigo")}
                <textarea
                  ref={caixa}
                  value={codigo}
                  readOnly
                  rows={5}
                  dir="ltr"
                  spellCheck={false}
                  translate="no"
                  onFocus={(e) => e.target.select()}
                  data-testid="sorteio-site-codigo"
                />
              </label>
              <div className="botoes">
                <button type="button" onClick={() => void copiar()} data-testid="sorteio-site-copiar">
                  {t("web_site_copiar")}
                </button>
              </div>
              <p role="status" data-testid="sorteio-site-copiado">
                {copiado === codigo ? t("web_site_copiado") : ""}
              </p>
              <p className="suave dica">{t("web_site_nota")}</p>
            </>
          )}
        </div>
      )}
    </div>
  );
}
