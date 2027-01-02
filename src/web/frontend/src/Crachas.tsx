import { useEffect, useRef, useState } from "react";
import { api, type PedidoCrachas } from "./api";
import { guardarBlob, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";

const ATRASO_MS = 500;
const INICIAL: PedidoCrachas = { tipo: "cracha", nomes: "", evento: "", texto: "", frase: "", data: "" };

/** Os três desenhos e quantos nomes leva cada folha (`core/crachas.py`; um teste do servidor confere-os). */
export const TIPOS = [
  { id: "cracha", porPagina: 10, ficheiro: "web_fich_crachas" },
  { id: "certificado", porPagina: 1, ficheiro: "web_fich_certificados" },
  { id: "mesa", porPagina: 6, ficheiro: "web_fich_marcadores" },
] as const;

/** Os campos de uma linha, com os limites de `core/crachas.py`, e os desenhos que os usam. */
const CAMPOS = [
  { id: "evento", chave: "web_crachas_evento", max: 60, tipos: ["cracha", "certificado", "mesa"] },
  { id: "texto", chave: "web_crachas_linha", max: 40, tipos: ["cracha", "mesa"] },
  { id: "frase", chave: "web_crachas_frase", max: 200, tipos: ["certificado"] },
  { id: "data", chave: "web_calendario_data", max: 60, tipos: ["certificado"] },
] as const;

/**
 * Crachás, certificados e marcadores de mesa a partir de uma lista (`/crachas-e-certificados`, #514). Os nomes vão ao servidor só para fazer o PDF
 * (`core/crachas.py`) e **não se guardam em lado nenhum**: nem no servidor, nem neste browser (sem rascunho, sem ligação para partilhar).
 */
export function Crachas() {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const [p, setP] = useState<PedidoCrachas>(INICIAL);
  const [previa, setPrevia] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const [aDesenhar, setADesenhar] = useState(false);
  const contador = useRef(0);
  const chave = JSON.stringify(p);
  const desenho = TIPOS.find((x) => x.id === p.tipo) ?? TIPOS[0];
  const n = p.nomes.split("\n").filter((l) => l.trim()).length;

  // biome-ignore lint/correctness/useExhaustiveDependencies: `chave` resume o pedido inteiro
  useEffect(() => {
    const ctl = new AbortController();
    const eu = ++contador.current;
    if (!n) {
      setPrevia("");
      setErro("");
      setADesenhar(false);
      return;
    }
    setADesenhar(true);
    const espera = setTimeout(() => {
      api
        .crachasPrevia(p, ctl.signal)
        .then((b) => {
          if (eu !== contador.current) return;
          setPrevia(URL.createObjectURL(b));
          setErro("");
          setADesenhar(false);
        })
        .catch((x: unknown) => {
          if (x instanceof DOMException && x.name === "AbortError") return;
          if (eu !== contador.current) return;
          setErro(textoDoErro(x, t));
          setPassageira(!erroDeConteudo(x));
          setADesenhar(false);
        });
    }, ATRASO_MS);
    return () => {
      clearTimeout(espera);
      ctl.abort();
    };
  }, [chave, lingua, tentativa]);

  // a imagem anterior larga-se quando chega outra e ao sair da página
  useEffect(
    () => () => {
      if (previa) URL.revokeObjectURL(previa);
    },
    [previa],
  );

  const mudar = (m: Partial<PedidoCrachas>) => setP((x) => ({ ...x, ...m }));

  const descarregar = () =>
    correr("pdf", async () => {
      try {
        guardarBlob(await api.crachasPdf(p), `${t(desenho.ficheiro)}.pdf`);
      } catch (x) {
        aviso(textoDoErro(x, t));
      }
    });

  const recomecar = async () => {
    if (chave !== JSON.stringify(INICIAL)) {
      if (!(await confirmar(t("web_confirmar_apagar"), t("web_precario_recomecar")))) return;
    }
    setP(INICIAL);
  };

  return (
    <div className="pagina precario">
      <article className="cartao texto-pagina" data-testid="crachas">
        <h1>{t("web_crachas_h1")}</h1>
        <p className="texto-longo">{t("web_crachas_intro")}</p>
        <p>
          <Back />
        </p>
      </article>
      <div className="precario-grelha">
        <div className="precario-editor">
          <section className="cartao texto-pagina">
            <h2>{t("web_crachas_titulo")}</h2>
            <fieldset className="calendario-tipo crachas-tipo">
              <legend>{t("web_crachas_desenho")}</legend>
              {TIPOS.map(({ id }) => (
                <label key={id} className="precario-caixa">
                  <input
                    type="radio"
                    name="crachas-tipo"
                    data-testid={`crachas-tipo-${id}`}
                    checked={p.tipo === id}
                    onChange={() => mudar({ tipo: id })}
                  />
                  {t(`web_crachas_${id}`)}
                </label>
              ))}
            </fieldset>
            <p className="suave dica">{t(`web_crachas_dica_${p.tipo}`)}</p>
            <label className="crachas-lista">
              {t("web_crachas_nomes")}
              <textarea
                data-testid="crachas-nomes"
                rows={10}
                maxLength={20000}
                autoComplete="off"
                spellCheck={false}
                value={p.nomes}
                aria-describedby="crachas-privacidade crachas-total"
                onChange={(ev) => mudar({ nomes: ev.target.value })}
              />
            </label>
            <p className="suave dica" id="crachas-privacidade">
              {t("web_crachas_privacidade")}
            </p>
            <p id="crachas-total" data-testid="crachas-total">
              {t("web_crachas_total", { n, paginas: Math.ceil(n / desenho.porPagina) })}
            </p>
            {CAMPOS.filter((c) => (c.tipos as readonly string[]).includes(p.tipo)).map((c) => (
              <label key={c.id}>
                {t(c.chave)}
                <input
                  data-testid={`crachas-${c.id}`}
                  maxLength={c.max}
                  value={p[c.id]}
                  placeholder={c.id === "frase" ? t("web_crachas_frase_padrao") : undefined}
                  onChange={(ev) => mudar({ [c.id]: ev.target.value })}
                />
              </label>
            ))}
          </section>
        </div>

        <aside className="precario-previa cartao texto-pagina" aria-live="polite">
          <h2>{t("web_crachas_previa")}</h2>
          {previa ? (
            <img
              className={`precario-imagem${aDesenhar ? " a-desenhar" : ""}`}
              src={previa}
              alt={t("web_crachas_previa")}
              data-testid="crachas-previa"
              width={p.tipo === "certificado" ? 842 : 595}
              height={p.tipo === "certificado" ? 595 : 842}
            />
          ) : (
            !erro && n > 0 && <p aria-busy="true">{t("web_precario_a_desenhar")}</p>
          )}
          {erro && (
            <p role="alert" data-testid="crachas-erro">
              {erro}
            </p>
          )}
          <div className="precario-acoes">
            <button
              type="button"
              className="botao"
              data-testid="crachas-pdf"
              disabled={!n || (!!erro && !semRede)}
              {...estado("pdf")}
              onClick={() => void descarregar()}
            >
              {t("web_precario_pdf")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="crachas-recomecar"
              onClick={() => void recomecar()}
            >
              {t("web_precario_recomecar")}
            </button>
          </div>
        </aside>
      </div>
    </div>
  );
}
