import { useRef, useState } from "react";
import type { Calculo } from "./api";
import { MAX_MB, textoDeBytes } from "./csv";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { aCorrer, useSessao } from "./sessao";
import {
  abrirLista,
  colunas,
  type ListaDeTextos,
  lerTabela,
  MAX_BILHETES,
  mudarLista,
  TAMANHO,
} from "./textosBilhete";

/**
 * #507: um texto diferente em cada bilhete, de uma coluna de um CSV. A lista fica na memória da página (`useSessao().lista`) e só vai ao servidor com a
 * pré-visualização e a geração; nunca entra nos campos do formulário, que se guardam e se partilham.
 */
export function NomesBilhetes({
  calculo,
  mudarFim,
}: {
  calculo: Calculo | null;
  mudarFim: (ate: string) => void;
}) {
  const { t } = useI18n();
  const { lista, definirLista, sessao, ocupado, erroPrevia } = useSessao();
  const entrada = useRef<HTMLInputElement>(null);
  const [erro, setErro] = useState("");
  const parado = aCorrer(sessao) || ocupado === "gerar";
  const info = sessao?.info;

  const abrir = async (f: File) => {
    setErro("");
    try {
      const tabela = lerTabela(textoDeBytes(new Uint8Array(await f.arrayBuffer())));
      const nova = abrirLista(f.name, tabela);
      if (nova.textos.length > MAX_BILHETES) setErro(t("err_textos_muitos", { max: MAX_BILHETES }));
      else if (!nova.textos.some(([, texto]) => texto))
        setErro(t("web_sorteio_lista_formato", { max: MAX_MB }));
      else definirLista(nova);
    } catch {
      setErro(t("web_sorteio_lista_formato", { max: MAX_MB })); // não é texto, é grande demais ou tem aspas por fechar
    }
  };
  const mudar = (novo: Partial<ListaDeTextos>) => lista && definirLista(mudarLista(lista, novo));
  const semTexto = lista ? lista.textos.filter(([, texto]) => !texto).length : 0;
  const posicao = (eixo: "x" | "y") => lista?.[eixo] ?? info?.textos?.[eixo === "x" ? 0 : 1] ?? 50;

  return (
    <fieldset className="nomes-bilhetes" aria-describedby="dica-textos" data-testid="nomes-bilhetes">
      <legend>{t("web_textos")}</legend>
      <p className="suave dica" id="dica-textos">
        {t("web_textos_dica")} {t("web_textos_privacidade")}
      </p>
      <input
        ref={entrada}
        type="file"
        accept=".csv,.txt,.tsv,text/csv,text/plain,text/tab-separated-values"
        hidden
        aria-label={t("web_sorteio_lista_abrir")}
        data-testid="abrir-textos"
        onChange={(e) => {
          const f = e.target.files?.[0];
          e.target.value = ""; // permite escolher o mesmo ficheiro outra vez
          if (f) void abrir(f);
        }}
      />
      <div className="botoes">
        <button
          type="button"
          className="secundario"
          disabled={parado}
          onClick={() => entrada.current?.click()}
        >
          <Icone nome="carregar" />
          {t("web_sorteio_lista_abrir")}
        </button>
        {lista && (
          <button
            type="button"
            className="texto"
            disabled={parado}
            onClick={() => definirLista(null)}
            data-testid="retirar-textos"
          >
            <Icone nome="lixo" />
            {t("web_textos_retirar")}
          </button>
        )}
      </div>
      {erro && (
        <p role="alert" className="erro-campo" data-testid="erro-textos">
          {erro}
        </p>
      )}
      {lista && (
        <>
          <p className="suave" role="status" data-testid="textos-lidos">
            {lista.ficheiro} · {t("web_textos_lidas", { n: lista.textos.length })}
            {semTexto > 0 && ` · ${t("web_textos_sem", { n: semTexto })}`}
          </p>
          <label>
            {t("web_textos_coluna")}
            <select
              value={lista.coluna}
              disabled={parado}
              onChange={(e) => mudar({ coluna: Number(e.target.value) })}
              data-testid="textos-coluna"
            >
              {colunas(lista.tabela).map((c, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica uma coluna
                <option key={i} value={i}>
                  {c.titulo || t("web_sorteio_lista_coluna_n", { n: i + 1, exemplo: c.exemplo })}
                </option>
              ))}
            </select>
          </label>
          <label className="opcao">
            <input
              type="checkbox"
              checked={lista.tabela.cabecalho}
              disabled={parado}
              onChange={(e) => mudar({ tabela: { ...lista.tabela, cabecalho: e.target.checked } })}
              data-testid="textos-cabecalho"
            />
            {t("web_textos_cabecalho")}
          </label>
          {info && !info.textos?.length ? (
            <p className="cor-aviso" role="status" data-testid="textos-modelo">
              {t("err_textos_modelo")}
            </p>
          ) : (
            <div className="posicao-textos">
              {(["x", "y"] as const).map((eixo) => (
                <label key={eixo}>
                  <span>
                    {t(`web_textos_${eixo}`)}:{" "}
                    <output>
                      {posicao(eixo)}
                      {"\u00a0"}%
                    </output>
                  </span>
                  <input
                    type="range"
                    min={0}
                    max={100}
                    value={posicao(eixo)}
                    disabled={parado}
                    onChange={(e) => mudar({ [eixo]: Number(e.target.value) })}
                    data-testid={`textos-${eixo}`}
                  />
                </label>
              ))}
              <label>
                <span>
                  {t("web_textos_tamanho")}:{" "}
                  <output>
                    {lista.tamanho}
                    {"\u00a0"}pt
                  </output>
                </span>
                <input
                  type="range"
                  min={TAMANHO.min}
                  max={TAMANHO.max}
                  value={lista.tamanho}
                  disabled={parado}
                  onChange={(e) => mudar({ tamanho: Number(e.target.value) })}
                  data-testid="textos-tamanho"
                />
              </label>
            </div>
          )}
          {/* o visor já o anuncia; aqui fica junto do que há a corrigir (no telemóvel o visor está longe) */}
          {erroPrevia && (
            <p className="cor-aviso" data-testid="textos-aviso">
              {erroPrevia}
            </p>
          )}
          {calculo?.lista && (
            <>
              <p className="cor-aviso" role="status" data-testid="textos-contagem">
                {calculo.lista.texto}
              </p>
              <button
                type="button"
                className="secundario"
                disabled={parado}
                onClick={() => mudarFim(calculo.lista?.ate ?? "")}
                data-testid="textos-ajustar"
              >
                {t("web_textos_ajustar", { n: calculo.lista.ate })}
              </button>
            </>
          )}
        </>
      )}
    </fieldset>
  );
}
