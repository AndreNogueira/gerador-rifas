import { useEffect, useRef, useState } from "react";
import { api, type PedidoCartela } from "./api";
import { guardarBlob, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";
import { Ligacao } from "./rota";

const CHAVE = "rifas.cartela"; // o rascunho fica só neste browser (nunca no servidor)
const ATRASO_MS = 400;
const INICIAL: PedidoCartela = { titulo: "", premio: "", preco: "", data: "", inicio: 0 };

/** Os campos de texto, com os limites de `core/cartela.py` (um teste do servidor confere-os). */
const CAMPOS = [
  { id: "titulo", chave: "web_precario_campo_titulo", max: 60 },
  { id: "premio", chave: "web_cartao_premio", max: 120 },
  { id: "preco", chave: "web_cartela_preco", max: 20 },
  { id: "data", chave: "web_galeria_data", max: 60 },
] as const;

function lerRascunho(): PedidoCartela {
  try {
    const g = JSON.parse(localStorage.getItem(CHAVE) ?? "null") as Record<string, unknown> | null;
    if (g && CAMPOS.every((c) => typeof g[c.id] === "string") && (g.inicio === 0 || g.inicio === 1))
      return { ...INICIAL, ...g };
  } catch {
    /* sem armazenamento ou rascunho estragado */
  }
  return INICIAL;
}

/**
 * A cartela de 100 números (`/cartela-de-rifa`, #371): uma folha A4 com 100 quadrados (00 a 99 ou 1 a 100) para escrever à mão o nome de quem ficou com
 * cada um. A folha desenha-se no servidor (`core/cartela.py`) e nada se guarda; os nomes escritos à mão nunca passam pelo site. No fim liga ao sorteio
 * com o intervalo escolhido.
 */
export function Cartela() {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const [p, setP] = useState<PedidoCartela>(lerRascunho);
  const [previa, setPrevia] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const [aDesenhar, setADesenhar] = useState(false);
  const contador = useRef(0);
  const chave = JSON.stringify(p);

  // biome-ignore lint/correctness/useExhaustiveDependencies: `chave` resume o pedido inteiro
  useEffect(() => {
    try {
      localStorage.setItem(CHAVE, chave);
    } catch {
      /* sem armazenamento */
    }
    const ctl = new AbortController();
    const eu = ++contador.current;
    setADesenhar(true);
    const espera = setTimeout(() => {
      api
        .cartelaPrevia(p, ctl.signal)
        .then((b) => {
          if (eu !== contador.current) return;
          setPrevia((antes) => {
            if (antes) URL.revokeObjectURL(antes);
            return URL.createObjectURL(b);
          });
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

  const mudar = (m: Partial<PedidoCartela>) => setP((x) => ({ ...x, ...m }));

  const descarregar = () =>
    correr("pdf", async () => {
      try {
        guardarBlob(await api.cartelaPdf(p), `${t("web_fich_cartela")}.pdf`);
      } catch (x) {
        aviso(textoDoErro(x, t));
      }
    });

  const recomecar = async () => {
    if (chave !== JSON.stringify(INICIAL)) {
      if (!(await confirmar(t("web_confirmar_apagar"), t("web_precario_recomecar")))) return;
    }
    setP(INICIAL); // o rascunho guardado segue-o
  };

  const de = p.inicio;
  const ate = de + 99;

  return (
    <div className="pagina precario">
      <article className="cartao texto-pagina" data-testid="cartela">
        <h1>{t("web_cartela_h1")}</h1>
        <p className="texto-longo">{t("web_cartela_intro")}</p>
        <p>
          <Back />
        </p>
      </article>
      <div className="precario-grelha">
        <div className="precario-editor">
          <section className="cartao texto-pagina">
            <h2>{t("web_cartela_titulo")}</h2>
            <fieldset className="calendario-tipo">
              <legend>{t("c3_titulo")}</legend>
              {([0, 1] as const).map((inicio) => (
                <label key={inicio} className="precario-caixa">
                  <input
                    type="radio"
                    name="cartela-inicio"
                    data-testid={`cartela-inicio-${inicio}`}
                    checked={p.inicio === inicio}
                    onChange={() => mudar({ inicio })}
                  />
                  {inicio === 0 ? "00–99" : "1–100"}
                </label>
              ))}
            </fieldset>
            {CAMPOS.map((c) => (
              <label key={c.id}>
                {t(c.chave)}
                <input
                  data-testid={`cartela-${c.id}`}
                  maxLength={c.max}
                  value={p[c.id]}
                  aria-describedby="cartela-dica"
                  onChange={(ev) => mudar({ [c.id]: ev.target.value })}
                />
              </label>
            ))}
            <p className="suave dica" id="cartela-dica">
              {t("web_cartela_dica")}
            </p>
          </section>
        </div>

        <aside className="precario-previa cartao texto-pagina" aria-live="polite">
          <h2>{t("web_cartela_previa")}</h2>
          {previa ? (
            <img
              className={`precario-imagem${aDesenhar ? " a-desenhar" : ""}`}
              src={previa}
              alt={t("web_cartela_previa")}
              data-testid="cartela-previa"
              width={595}
              height={842}
            />
          ) : (
            !erro && <p aria-busy="true">{t("web_precario_a_desenhar")}</p>
          )}
          {erro && (
            <p role="alert" data-testid="cartela-erro">
              {erro}
            </p>
          )}
          <div className="precario-acoes">
            <button
              type="button"
              className="botao"
              data-testid="cartela-pdf"
              disabled={!!erro && !semRede}
              {...estado("pdf")}
              onClick={() => void descarregar()}
            >
              {t("web_precario_pdf")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="cartela-recomecar"
              onClick={() => void recomecar()}
            >
              {t("web_precario_recomecar")}
            </button>
          </div>
          <p>
            <Ligacao para={`/sorteio?de=${de}&ate=${ate}`} data-testid="cartela-sorteio">
              {t("web_cartela_sortear", { de, ate })}
            </Ligacao>
          </p>
        </aside>
      </div>
    </div>
  );
}
