import { Fragment, useMemo, useRef } from "react";
import { MAX_MB, textoDeBytes } from "./csv";
import { guardarBlob } from "./descarga";
import { localeDe, useI18n } from "./i18n";
import {
  type Apurada,
  type Aviso,
  canonica,
  emIntervalos,
  type Leitura,
  legivel,
  type ProvaDaLista,
  TODAS,
} from "./listaSorteio";

/** O que a pessoa abriu ou colou e o que escolheu na tabela. Vive só na memória da página: a lista pode ter nomes e contactos. */
export interface ListaAberta {
  texto: string;
  colada: boolean;
  coluna: number | null;
  linhas: string | null;
  /** o ficheiro não é texto ou é grande demais */
  ilegivel: boolean;
}

export const SEM_LISTA: ListaAberta = {
  texto: "",
  colada: false,
  coluna: null,
  linhas: null,
  ilegivel: false,
};

/** Os intervalos que se mostram de uma lista; os números todos estão no ficheiro «só números». */
const MAX_A_VISTA = 500;

const descarregar = (numeros: readonly number[], nome: string) =>
  guardarBlob(new Blob([canonica(numeros)], { type: "text/plain" }), `${nome}.txt`);

/** A quantidade e a impressão digital de uma lista: com elas, qualquer pessoa confirma que lista entrou, sem ver nomes. */
export function Prova({ prova, testid }: { prova: ProvaDaLista; testid: string }) {
  const { t, lingua } = useI18n();
  return (
    <div data-testid={testid}>
      <p>
        <strong>
          {t("web_sorteio_lista_entram", { n: prova.quantos.toLocaleString(localeDe(lingua)) })}
        </strong>
      </p>
      <p className="suave">
        {t("web_sorteio_lista_impressao")}{" "}
        <code className="impressao" dir="ltr">
          {legivel(prova.impressao)}
        </code>
      </p>
    </div>
  );
}

export function DescarregarNumeros({ numeros, testid }: { numeros: readonly number[]; testid: string }) {
  const { t } = useI18n();
  return (
    <button
      type="button"
      className="secundario"
      onClick={() => descarregar(numeros, t("web_fich_numeros"))}
      data-testid={testid}
    >
      {t("web_sorteio_lista_descarregar")}
    </button>
  );
}

/** O botão que abre a lista, a caixa para a colar e, se for uma tabela, a escolha da coluna e das linhas; por baixo, o que entra e o que fica de fora. */
export function ListaSorteio({
  lista,
  aoMudar,
  leitura,
  apurada,
  prova,
}: {
  lista: ListaAberta;
  aoMudar: (lista: ListaAberta) => void;
  /** null = não se conseguiu ler */
  leitura: Leitura | null;
  /** null = o intervalo de números não serve */
  apurada: Apurada | null;
  prova: ProvaDaLista | null;
}) {
  const { t, lingua } = useI18n();
  const ficheiro = useRef<HTMLInputElement>(null);
  const numero = (n: number) => n.toLocaleString(localeDe(lingua));

  const abrir = async (f: File) => {
    let texto = "";
    let ilegivel = f.size > MAX_MB * 1_000_000;
    try {
      if (!ilegivel) texto = textoDeBytes(new Uint8Array(await f.arrayBuffer()));
    } catch {
      ilegivel = true;
    }
    aoMudar({ ...SEM_LISTA, texto, ilegivel });
  };

  const nomeDaColuna = (i: number) => {
    const { titulo = "", exemplo = "" } = leitura?.colunas[i] ?? {};
    return titulo || t("web_sorteio_lista_coluna_n", { n: i + 1, exemplo });
  };
  const aviso = (chave: string, { n, exemplos }: Aviso) =>
    n > 0 && (
      <p className="cor-aviso" data-testid={`sorteio-lista-${chave}`}>
        {t(`web_sorteio_lista_${chave}`, {
          n: numero(n),
          exemplos: exemplos.join(", ") + (n > exemplos.length && chave !== "repetidos" ? "…" : ""),
          saltar: t("web_saltar"),
        })}
      </p>
    );
  const intervalos = useMemo(() => emIntervalos(apurada?.numeros ?? []), [apurada]);

  return (
    <div className="lista-sorteio" data-testid="sorteio-lista">
      <p className="suave dica" id="dica-lista">
        {t("web_sorteio_lista_dica")}
      </p>
      <div className="botoes">
        <button
          type="button"
          className="secundario"
          onClick={() => ficheiro.current?.click()}
          aria-describedby="dica-lista"
        >
          {t("web_sorteio_lista_abrir")}
        </button>
        <input
          ref={ficheiro}
          type="file"
          accept=".csv,.txt,.tsv,text/csv,text/plain"
          hidden
          aria-label={t("web_sorteio_lista_abrir")}
          data-testid="sorteio-lista-ficheiro"
          onChange={(e) => {
            const f = e.target.files?.[0];
            e.target.value = ""; // permite abrir o mesmo ficheiro outra vez
            if (f) void abrir(f);
          }}
        />
      </div>
      <label>
        {t("web_sorteio_lista_colar")}
        <textarea
          rows={4}
          value={lista.colada ? lista.texto : ""}
          onChange={(e) => aoMudar({ ...SEM_LISTA, texto: e.target.value, colada: true })}
          autoComplete="off"
          spellCheck={false}
          data-testid="sorteio-lista-texto"
        />
      </label>
      {leitura && leitura.colunas.length > 0 && (
        <div className="linha tabela">
          <label>
            {t("web_sorteio_lista_coluna")}
            <select
              value={leitura.coluna ?? ""}
              onChange={(e) => aoMudar({ ...lista, coluna: Number(e.target.value), linhas: null })}
              data-testid="sorteio-lista-coluna"
            >
              {leitura.coluna === null && <option value="">{t("escolher")}</option>}
              {leitura.colunas.map((_, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada coluna
                <option key={i} value={i}>
                  {nomeDaColuna(i)}
                </option>
              ))}
              {leitura.todas && <option value={TODAS}>{t("web_sorteio_lista_todas_colunas")}</option>}
            </select>
          </label>
          {leitura.opcoes.length > 0 && (
            <label>
              {t("web_sorteio_lista_linhas")}
              <select
                value={leitura.linhas ?? "?"}
                onChange={(e) => aoMudar({ ...lista, coluna: leitura.coluna, linhas: e.target.value })}
                data-testid="sorteio-lista-linhas"
              >
                {leitura.linhas === null && <option value="?">{t("escolher")}</option>}
                {leitura.opcoes.map((o) => (
                  <option key={o.id} value={o.id}>
                    {o.coluna === null
                      ? t("web_sorteio_lista_linhas_todas", { n: numero(o.n) })
                      : o.valor
                        ? `${nomeDaColuna(o.coluna)}: ${o.valor} (${numero(o.n)})`
                        : t("web_sorteio_lista_linhas_com", {
                            coluna: nomeDaColuna(o.coluna),
                            n: numero(o.n),
                          })}
                  </option>
                ))}
              </select>
            </label>
          )}
        </div>
      )}
      <div role="status" className="lista-resumo" data-testid="sorteio-lista-resumo">
        {(lista.ilegivel || !leitura) && (
          <p className="cor-aviso">{t("web_sorteio_lista_formato", { max: MAX_MB })}</p>
        )}
        {leitura && leitura.series.length > 0 && (
          <p className="cor-aviso">
            {t("web_sorteio_lista_series", { series: leitura.series.slice(0, 5).join(", ") })}
          </p>
        )}
        {prova && <Prova prova={prova} testid="sorteio-lista-prova" />}
        {apurada && (
          <>
            {aviso("repetidos", apurada.repetidos)}
            {aviso("fora", apurada.fora)}
            {aviso("ilegiveis", apurada.ilegiveis)}
          </>
        )}
      </div>
      {apurada && prova && (
        <>
          <details>
            <summary>{t("web_sorteio_lista_ver")}</summary>
            <p className="numeros-da-lista" data-testid="sorteio-lista-numeros">
              {intervalos.slice(0, MAX_A_VISTA).map(([a, b], i) => (
                <Fragment key={a}>
                  {i > 0 && ", "}
                  <span>{a === b ? a : `${a}-${b}`}</span>
                </Fragment>
              ))}
              {intervalos.length > MAX_A_VISTA && "…"}
            </p>
          </details>
          <div className="botoes">
            <DescarregarNumeros numeros={apurada.numeros} testid="sorteio-lista-descarregar" />
          </div>
        </>
      )}
    </div>
  );
}
