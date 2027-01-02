import { useEffect, useRef, useState } from "react";
import { api, type PedidoOrganizacao } from "./api";
import { guardarBlob, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { useI18n } from "./i18n";
import EXEMPLOS from "./organizacao.json";
import { Back } from "./paginas";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";

const ATRASO_MS = 500;
type Tipo = PedidoOrganizacao["tipo"];

/** As três folhas: o nome do ficheiro e as três colunas em que se escreve (a quarta fica para a mão; ver `core/organizacao.py`). */
const TIPOS = [
  {
    id: "presencas",
    ficheiro: "web_fich_presencas",
    colunas: ["web_org_col_funcao", "web_org_col_nome", "web_org_col_hora"],
  },
  {
    id: "tarefas",
    ficheiro: "web_fich_tarefas",
    colunas: ["web_org_col_tarefa", "web_org_col_quem", "web_org_col_quando"],
  },
  {
    id: "leva",
    ficheiro: "web_fich_quem_leva",
    colunas: ["web_org_col_coisa", "web_org_col_quem", "web_org_col_quantidade"],
  },
] as const;
const MAX_LINHAS = 100;
const MAX_CELULA = 60;
/** Por folha: `null` são as linhas de exemplo, que acompanham a língua enquanto ninguém lhes mexer. */
type Linhas = Record<Tipo, string[][] | null>;
const SEM_LINHAS: Linhas = { presencas: null, tarefas: null, leva: null };

/**
 * Folhas de presenças, tarefas e «quem leva o quê» (`/folhas-de-organizacao`, #515). O que se escreve (pode ter nomes) vai ao servidor só para fazer o
 * PDF (`core/organizacao.py`) e **não se guarda em lado nenhum**: nem no servidor, nem neste browser (sem rascunho, sem ligação para partilhar).
 */
export function FolhasOrganizacao() {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const [tipo, setTipo] = useState<Tipo>("presencas");
  const [evento, setEvento] = useState("");
  const [data, setData] = useState("");
  const [escritas, setEscritas] = useState<Linhas>(SEM_LINHAS);
  const [previa, setPrevia] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const [aDesenhar, setADesenhar] = useState(false);
  const contador = useRef(0);
  const lista = useRef<HTMLDivElement>(null);
  const focarTirar = useRef<number | null>(null);

  const folha = TIPOS.find((x) => x.id === tipo) ?? TIPOS[0];
  const linhas = escritas[tipo] ?? EXEMPLOS[tipo].map((l) => l.map((c) => (c.startsWith("web_") ? t(c) : c)));
  const pedido: PedidoOrganizacao = { tipo, evento, data, linhas, em_branco: false };
  const chave = JSON.stringify(pedido);

  // biome-ignore lint/correctness/useExhaustiveDependencies: `chave` resume o pedido inteiro
  useEffect(() => {
    const ctl = new AbortController();
    const eu = ++contador.current;
    setADesenhar(true);
    const espera = setTimeout(() => {
      api
        .organizacaoPrevia(pedido, ctl.signal)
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

  // depois de tirar uma linha, o foco fica na seguinte (ou em «Acrescentar linha») em vez de se perder
  useEffect(() => {
    const i = focarTirar.current;
    if (i === null) return;
    focarTirar.current = null;
    const botoes = lista.current?.querySelectorAll<HTMLButtonElement>("button.org-tirar");
    const alvo = botoes?.[Math.min(i, botoes.length - 1)];
    (alvo ?? lista.current?.parentElement?.querySelector<HTMLButtonElement>(".org-mais"))?.focus();
  });

  const guardarLinhas = (nova: string[][]) => setEscritas((x) => ({ ...x, [tipo]: nova }));

  const descarregar = (em_branco: boolean) =>
    correr(em_branco ? "branco" : "pdf", async () => {
      try {
        const p = { ...pedido, em_branco, linhas: em_branco ? [] : linhas };
        guardarBlob(await api.organizacaoPdf(p), `${t(folha.ficheiro)}.pdf`);
      } catch (x) {
        aviso(textoDoErro(x, t));
      }
    });

  const recomecar = async () => {
    const mexido = !!evento || !!data || Object.values(escritas).some((l) => l !== null);
    if (mexido && !(await confirmar(t("web_confirmar_apagar"), t("web_precario_recomecar")))) return;
    setEvento("");
    setData("");
    setEscritas(SEM_LINHAS);
  };

  return (
    <div className="pagina precario">
      <article className="cartao texto-pagina" data-testid="organizacao">
        <h1>{t("web_org_h1")}</h1>
        <p className="texto-longo">{t("web_org_intro")}</p>
        <p>
          <Back />
        </p>
      </article>
      <div className="precario-grelha">
        <div className="precario-editor">
          <section className="cartao texto-pagina">
            <h2>{t("web_org_titulo")}</h2>
            <fieldset className="calendario-tipo crachas-tipo">
              <legend>{t("web_org_modelo")}</legend>
              {TIPOS.map(({ id }) => (
                <label key={id} className="precario-caixa">
                  <input
                    type="radio"
                    name="org-tipo"
                    data-testid={`org-tipo-${id}`}
                    checked={tipo === id}
                    onChange={() => setTipo(id)}
                  />
                  {t(`web_org_${id}`)}
                </label>
              ))}
            </fieldset>
            <label>
              {t("web_crachas_evento")}
              <input
                data-testid="org-evento"
                maxLength={60}
                value={evento}
                onChange={(ev) => setEvento(ev.target.value)}
              />
            </label>
            <label>
              {t("web_calendario_data")}
              <input
                data-testid="org-data"
                maxLength={60}
                value={data}
                onChange={(ev) => setData(ev.target.value)}
              />
            </label>
            <p className="suave dica">{t("web_org_privacidade")}</p>
            <fieldset className="org-linhas">
              <legend>{t("web_org_linhas")}</legend>
              <div className="org-linha org-cabeca" aria-hidden="true">
                {folha.colunas.map((c) => (
                  <span key={c}>{t(c)}</span>
                ))}
                <span />
              </div>
              <div ref={lista} data-testid="org-linhas">
                {linhas.map((linha, i) => (
                  // biome-ignore lint/suspicious/noArrayIndexKey: as linhas não têm identidade própria e os campos são controlados
                  <fieldset key={`${tipo}-${i}`} className="org-linha">
                    <legend className="so-leitores">{t("web_org_linha_n", { n: i + 1 })}</legend>
                    {folha.colunas.map((c, j) => (
                      <label key={c}>
                        <span className="org-rotulo">{t(c)}</span>
                        <input
                          data-testid={`org-celula-${i}-${j}`}
                          maxLength={MAX_CELULA}
                          autoComplete="off"
                          aria-label={t(c)}
                          value={linha[j]}
                          onChange={(ev) =>
                            guardarLinhas(
                              linhas.map((l, k) =>
                                k === i ? l.map((v, m) => (m === j ? ev.target.value : v)) : l,
                              ),
                            )
                          }
                        />
                      </label>
                    ))}
                    <button
                      type="button"
                      className="botao secundario org-tirar"
                      data-testid={`org-tirar-${i}`}
                      aria-label={t("web_org_tirar", { n: i + 1 })}
                      title={t("web_org_tirar", { n: i + 1 })}
                      onClick={() => {
                        focarTirar.current = i;
                        guardarLinhas(linhas.filter((_, k) => k !== i));
                      }}
                    >
                      ×
                    </button>
                  </fieldset>
                ))}
              </div>
              <button
                type="button"
                className="botao secundario org-mais"
                data-testid="org-mais"
                disabled={linhas.length >= MAX_LINHAS}
                onClick={() => guardarLinhas([...linhas, ["", "", ""]])}
              >
                {t("web_org_mais")}
              </button>
            </fieldset>
          </section>
        </div>

        <aside className="precario-previa cartao texto-pagina" aria-live="polite">
          <h2>{t("web_crachas_previa")}</h2>
          {previa ? (
            <img
              className={`precario-imagem${aDesenhar ? " a-desenhar" : ""}`}
              src={previa}
              alt={t("web_crachas_previa")}
              data-testid="org-previa"
              width={595}
              height={842}
            />
          ) : (
            !erro && <p aria-busy="true">{t("web_precario_a_desenhar")}</p>
          )}
          {erro && (
            <p role="alert" data-testid="org-erro">
              {erro}
            </p>
          )}
          <div className="precario-acoes">
            <button
              type="button"
              className="botao"
              data-testid="org-pdf"
              disabled={!!erro && !semRede}
              {...estado("pdf")}
              onClick={() => void descarregar(false)}
            >
              {t("web_precario_pdf")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="org-branco"
              {...estado("branco")}
              onClick={() => void descarregar(true)}
            >
              {t("web_org_em_branco")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="org-recomecar"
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
