import { useEffect, useRef, useState } from "react";
import { api, type PedidoNumeradas } from "./api";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";
import { useSessao } from "./sessao";

/** Os formatos sugeridos (`core/etiquetas.py::FORMATOS_NUMERADAS`; um teste do servidor confere a lista): largura × altura em mm. */
export const FORMATOS: readonly { id: string; l: number; a: number }[] = [
  { id: "38x20", l: 38, a: 20 },
  { id: "48x25", l: 48, a: 25 },
  { id: "65x35", l: 65, a: 35 },
  { id: "90x50", l: 90, a: 50 },
  { id: "95x65", l: 95, a: 65 },
  { id: "pulseira", l: 256, a: 19 },
];
const LIVRE = "livre";
const PULSEIRA = "pulseira";
const ATRASO_MS = 350;

/** Um número escrito à mão («50», «30,5»); o que não é número vira 0 (o servidor responde com o aviso dos limites). */
export function lerMm(texto: string): number {
  const n = Number(texto.trim().replace(",", "."));
  return Number.isFinite(n) ? n : 0;
}

/**
 * «Etiquetas numeradas» (B8), no passo 1 ao lado da galeria: uma etiqueta do tamanho escolhido (sugerido ou livre, em mm) com o número ao meio, um
 * título e uma linha de baixo opcionais. «Usar estas etiquetas» põe o template e os algarismos na sessão: daí em diante é o gerador que numera
 * (séries, saltos, QR) e enche cada folha com o máximo que couber. A pré-visualização só se pede com a caixa aberta.
 */
export function EtiquetasNumeradas({
  desativado,
  aoUsar,
}: {
  desativado: boolean;
  /** Ao usar as etiquetas: se levam código de barras. */
  aoUsar: (barras: boolean) => void;
}) {
  const { t, lingua } = useI18n();
  const s = useSessao();
  const [aberto, setAberto] = useState(false);
  const [formato, setFormato] = useState("65x35");
  const [largura, setLargura] = useState("50");
  const [altura, setAltura] = useState("30");
  const [estilo, setEstilo] = useState<PedidoNumeradas["estilo"]>("moldura");
  const [titulo, setTitulo] = useState("");
  const [texto, setTexto] = useState("");
  const [cor, setCor] = useState("#1f6fb2");
  const [barras, setBarras] = useState(false);
  const [cabemBarras, setCabemBarras] = useState(false);
  const [imagem, setImagem] = useState("");
  const [porFolha, setPorFolha] = useState(0);
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const anterior = useRef("");

  const livre = formato === LIVRE;
  const pedido: PedidoNumeradas = {
    formato,
    largura_mm: livre ? lerMm(largura) : 0,
    altura_mm: livre ? lerMm(altura) : 0,
    estilo,
    titulo,
    texto,
    cor,
    ...(barras ? { barras: true } : {}),
  };
  const chave = JSON.stringify(pedido);

  // biome-ignore lint/correctness/useExhaustiveDependencies: `chave` resume o pedido inteiro
  useEffect(() => {
    if (!aberto) return;
    const ctl = new AbortController();
    const espera = setTimeout(() => {
      api
        .etiquetasPrevia(pedido, ctl.signal)
        .then((r) => {
          const url = URL.createObjectURL(r.imagem);
          if (anterior.current) URL.revokeObjectURL(anterior.current);
          anterior.current = url;
          setImagem(url);
          setPorFolha(r.porFolha);
          setCabemBarras(r.cabemBarras);
          setErro("");
        })
        .catch((e: unknown) => {
          if (e instanceof DOMException && e.name === "AbortError") return;
          setErro(textoDoErro(e, t));
          setPassageira(!erroDeConteudo(e));
        });
    }, ATRASO_MS);
    return () => {
      clearTimeout(espera);
      ctl.abort();
    };
  }, [aberto, chave, lingua, tentativa]);

  useEffect(
    () => () => {
      if (anterior.current) URL.revokeObjectURL(anterior.current);
    },
    [],
  );

  return (
    <details
      className="galeria numeradas"
      data-testid="numeradas"
      onToggle={(e) => setAberto(e.currentTarget.open)}
    >
      <summary>
        <Icone nome="bilhete" />
        {t("web_numeradas_titulo")}
      </summary>
      {/* o conteúdo só existe com a caixa aberta: fechada, o Chrome não o pinta mas ainda lhe dá caixas (content-visibility), e o texto
          escondido mediria-se contra o que estiver por baixo (e2e/contraste.spec.ts) */}
      {aberto && (
        <>
          <p className="suave">{t("web_numeradas_intro")}</p>
          <div className="linha">
            <label>
              {t("web_editor_tamanho")}
              <select
                value={formato}
                onChange={(e) => setFormato(e.target.value)}
                aria-describedby={formato === PULSEIRA ? "numeradas-pulseira-dica" : undefined}
                data-testid="numeradas-formato"
              >
                {FORMATOS.map((f) => (
                  <option key={f.id} value={f.id}>
                    {f.id === PULSEIRA ? `${t("web_numeradas_pulseira")} · ` : ""}
                    {f.l} × {f.a} mm
                  </option>
                ))}
                <option value={LIVRE}>{t("web_numeradas_outro")}</option>
              </select>
            </label>
            {livre && (
              <>
                <label>
                  {t("web_numeradas_largura")}
                  <input
                    value={largura}
                    inputMode="decimal"
                    maxLength={6}
                    onChange={(e) => setLargura(e.target.value)}
                    data-testid="numeradas-largura"
                  />
                </label>
                <label>
                  {t("web_numeradas_altura")}
                  <input
                    value={altura}
                    inputMode="decimal"
                    maxLength={6}
                    onChange={(e) => setAltura(e.target.value)}
                    data-testid="numeradas-altura"
                  />
                </label>
              </>
            )}
            <label>
              {t("web_visual")}
              <select
                value={estilo}
                onChange={(e) => setEstilo(e.target.value as PedidoNumeradas["estilo"])}
                data-testid="numeradas-estilo"
              >
                <option value="moldura">{t("web_numeradas_moldura")}</option>
                <option value="faixa">{t("web_numeradas_faixa")}</option>
                <option value="simples">{t("web_numeradas_simples")}</option>
              </select>
            </label>
            <label>
              {t("web_editor_cor")}
              <input
                type="color"
                value={cor}
                onChange={(e) => setCor(e.target.value)}
                data-testid="numeradas-cor"
              />
            </label>
          </div>
          {formato === PULSEIRA && (
            <p className="suave dica" id="numeradas-pulseira-dica" data-testid="numeradas-pulseira">
              {t("web_numeradas_pulseira_dica")}
            </p>
          )}
          <div className="linha">
            <label>
              {t("web_galeria_titulo")}
              <input
                value={titulo}
                maxLength={30}
                onChange={(e) => setTitulo(e.target.value)}
                data-testid="numeradas-titulo"
              />
            </label>
            <label>
              {t("web_numeradas_texto")}
              <input
                value={texto}
                maxLength={40}
                onChange={(e) => setTexto(e.target.value)}
                data-testid="numeradas-texto"
              />
            </label>
          </div>
          {/* só se oferece onde cabe: o servidor diz, a cada pré-visualização */}
          {cabemBarras && !erro && (
            <>
              <label className="opcao">
                <input
                  type="checkbox"
                  checked={barras}
                  onChange={(e) => setBarras(e.target.checked)}
                  aria-describedby="numeradas-barras-dica"
                  data-testid="numeradas-barras"
                />
                {t("web_barras")}
              </label>
              <p className="suave dica" id="numeradas-barras-dica">
                {t("web_barras_dica")}
              </p>
            </>
          )}
          {erro ? (
            <p role="alert" className="cor-aviso" data-testid="numeradas-erro">
              {erro}
            </p>
          ) : (
            imagem && (
              <>
                <img
                  className="galeria-previa"
                  src={imagem}
                  alt={t("web_numeradas_titulo")}
                  data-testid="numeradas-previa"
                  width={384}
                  height={207}
                />
                {porFolha > 0 && (
                  <p className="suave" data-testid="numeradas-por-folha">
                    {t("web_numeradas_por_folha", { n: porFolha })}
                  </p>
                )}
              </>
            )
          )}
          <button
            type="button"
            disabled={desativado || !!erro || !imagem}
            onClick={() => {
              const comBarras = barras && cabemBarras;
              aoUsar(comBarras);
              void s.usarEtiquetas({ ...pedido, barras: comBarras || undefined });
            }}
            data-testid="numeradas-usar"
          >
            {t("web_numeradas_usar")}
          </button>
        </>
      )}
    </details>
  );
}
