import { type ReactNode, useEffect, useMemo, useRef, useState } from "react";
import { AvisoDrand, RondasDoCodigo, useDrandAnunciado } from "./DrandAnunciado";
import { useDialogos } from "./dialogos";
import { localeDe, useI18n } from "./i18n";
import { legivel, type ProvaDaLista } from "./listaSorteio";
import {
  apurarNomes,
  fragmentoComNomes,
  fragmentoDosNomes,
  impressaoDosNomes,
  type LigacaoDeNomes,
  lerLigacaoDeNomes,
  lerNomes,
  MAX_NOMES,
  pesquisaDosNomes,
  sortearPosicoes,
  tirarNomes,
} from "./nomesSorteio";
import { Partilhar } from "./Partilhar";
import { Back } from "./paginas";
import { MAX_ROLETA } from "./Roleta";
import { Ligacao } from "./rota";
import { SorteioPalco } from "./SorteioPalco";
import { SorteiosFeitos } from "./SorteiosFeitos";
import { SorteioTexto } from "./SorteioTexto";
import { MAX_QUANTOS, MAX_SEMENTE } from "./sorteador";

/** O sorteio que está no ecrã, com a lista que entrou e a ligação (sem nomes) que o repete. */
interface Sorteado {
  posicoes: number[];
  nomes: string[];
  prova: ProvaDaLista;
  pesquisa: string;
  fragmento: string;
  vez: number;
  aqui: boolean; // sorteado a pedido neste aparelho, e não ao abrir uma ligação (#511)
}

function ProvaDosNomes({ prova, testid }: { prova: ProvaDaLista; testid: string }) {
  const { t, lingua } = useI18n();
  return (
    <div data-testid={testid}>
      <p>
        <strong>{t("web_nomes_entram", { n: prova.quantos.toLocaleString(localeDe(lingua)) })}</strong>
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

/**
 * Sortear nomes (#510): o sorteio verificável dos números, em que cada nome vale a sua posição na lista. Os nomes vivem só na memória desta
 * página: não vão para o servidor, não se guardam e só entram na ligação com a caixa marcada, que abre sempre desligada. Por isso aqui não há
 * o cartão do vencedor (feito no servidor), a imagem (que nunca leva nomes, #511) nem a leitura em voz alta (há browsers que a fazem na
 * nuvem), e as caixas com nomes não têm corretor nem tradução automática, que os enviariam para fora.
 */
export function SorteioNomes({ escolha }: { escolha: ReactNode }) {
  const { t, lingua } = useI18n();
  const { aviso } = useDialogos();
  const [inicial] = useState<LigacaoDeNomes | "estragada" | null>(() => {
    const { search, hash } = window.location;
    // `/sorteio?nomes` só abre esta página
    if (!hash.startsWith("#nomes=") && !new URLSearchParams(search).get("nomes")) return null;
    return lerLigacaoDeNomes(search, hash) ?? "estragada";
  });
  const daLigacao = inicial === "estragada" ? null : inicial;
  const [texto, setTexto] = useState(() => daLigacao?.nomes?.join("\n") ?? "");
  const lidos = useMemo(() => lerNomes(texto), [texto]);
  const [todasAsVezes, setTodasAsVezes] = useState(
    () => !!daLigacao?.nomes && apurarNomes(daLigacao.nomes).repetidos > 0,
  );
  const [quantos, setQuantos] = useState(String(daLigacao?.quantos ?? 1));
  const [codigo, setCodigo] = useState(daLigacao?.semente ?? "");
  const [erro, setErro] = useState(() => (inicial === "estragada" ? t("web_sorteio_lista_ligacao") : ""));
  /** a ligação não trouxe os nomes: falta a lista com esta impressão digital */
  const [pedida, setPedida] = useState(daLigacao?.nomes ? null : daLigacao);

  const apurados = useMemo(() => apurarNomes(lidos, todasAsVezes), [lidos, todasAsVezes]);
  const { nomes } = apurados;
  const prova = useMemo<ProvaDaLista | null>(
    () =>
      nomes.length && nomes.length <= MAX_NOMES
        ? { quantos: nomes.length, impressao: impressaoDosNomes(nomes) }
        : null,
    [nomes],
  );

  const [resultado, setResultado] = useState<Sorteado | null>(null);
  const vez = useRef(0);
  const [comNomes, setComNomes] = useState(false);
  const [titulo, setTitulo] = useState("");
  // o ecrã para projetar, como no sorteio de números (#501)
  const [palco, setPalco] = useState(false);
  const [doPalco, setDoPalco] = useState<"oculto" | "revelado" | null>(null);
  const botaoPalco = useRef<HTMLButtonElement>(null);
  const abriuPalco = useRef(false);
  const caixa = useRef<HTMLTextAreaElement>(null);
  const aVista = doPalco === "oculto" ? null : resultado;

  /** Os dados mudaram: o resultado já não lhes corresponde. */
  const limpar = () => {
    setErro("");
    setResultado(null);
    setDoPalco(null);
    setComNomes(false);
  };

  const executar = (entram = nomes, comProva = prova, aqui = true): boolean => {
    limpar();
    const s = codigo.trim();
    if (!s || s.length > MAX_SEMENTE) {
      setErro(t("web_sorteio_erro_semente", { max: MAX_SEMENTE }));
      return false;
    }
    const n = quantos.trim() ? Number(quantos) : Number.NaN;
    const posicoes = comProva && sortearPosicoes(entram.length, n, s);
    if (!posicoes) {
      const max = MAX_NOMES.toLocaleString(localeDe(lingua));
      setErro(t("web_nomes_erro", { max, quantos: MAX_QUANTOS }));
      return false;
    }
    vez.current += 1;
    const pesquisa = pesquisaDosNomes(entram.length, n, s);
    const fragmento = fragmentoDosNomes(pesquisa, comProva.impressao);
    setResultado({ posicoes, nomes: entram, prova: comProva, pesquisa, fragmento, vez: vez.current, aqui });
    // o endereço nunca leva os nomes: ficava no histórico do browser. O de uma ligação que já os traz fica como veio
    if (aqui) window.history.replaceState(null, "", window.location.pathname + pesquisa + fragmento);
    return true;
  };

  // uma ligação com os nomes repete logo o sorteio
  // biome-ignore lint/correctness/useExhaustiveDependencies: só ao abrir a página
  useEffect(() => {
    if (daLigacao?.nomes) executar(nomes, prova, false);
  }, []);

  // sem os nomes, mostra-se quem saiu quando se cola a lista certa, tenha ela contado os repetidos uma vez ou todas
  const certa = useMemo(() => {
    if (!pedida) return null;
    for (const todas of [false, true]) {
      const a = apurarNomes(lidos, todas).nomes;
      if (a.length === pedida.prova.quantos && impressaoDosNomes(a) === pedida.prova.impressao)
        return { todas, nomes: a };
    }
    return null;
  }, [pedida, lidos]);
  // biome-ignore lint/correctness/useExhaustiveDependencies: uma só vez, quando a lista certa chega (os campos estão escondidos até lá)
  useEffect(() => {
    if (!certa || !pedida) return;
    setTodasAsVezes(certa.todas);
    setPedida(null);
    executar(certa.nomes, pedida.prova, false);
  }, [certa]);

  const abrirPalco = () => {
    if (!resultado) {
      if (!executar()) return;
      setDoPalco("oculto");
    }
    abriuPalco.current = true;
    setPalco(true);
  };
  useEffect(() => {
    if (!palco && abriuPalco.current) botaoPalco.current?.focus();
  }, [palco]);

  const sairam = aVista ? aVista.posicoes.map((p) => aVista.nomes[p - 1] as string) : [];
  const tirar = () => {
    setTexto(tirarNomes(lidos, sairam).join("\n"));
    limpar();
    caixa.current?.focus(); // o botão desaparece com o resultado
  };
  const recomecar = () => {
    limpar();
    setPedida(null);
    setTexto("");
    setCodigo("");
    setQuantos("1");
    window.history.replaceState(null, "", window.location.pathname);
  };

  const drand = useDrandAnunciado();
  const usarDrand = async () => {
    try {
      const novo = await drand.obter();
      limpar();
      setCodigo(novo);
    } catch (x) {
      aviso(x instanceof AvisoDrand ? x.message : t("web_sorteio_drand_erro"), "aviso");
    }
  };

  const base = window.location.origin + window.location.pathname;
  const fragmentoNomes = useMemo(
    () => aVista && fragmentoComNomes(base, aVista.pesquisa, aVista.prova.impressao, aVista.nomes),
    [aVista, base],
  );
  const asPosicoes = (posicoes: number[]) => t("web_nomes_posicoes", { numeros: posicoes.join(", ") });
  const ligacao = aVista && base + aVista.pesquisa + ((comNomes && fragmentoNomes) || aVista.fragmento);
  const copiar = async () => {
    if (!ligacao) return;
    try {
      await navigator.clipboard.writeText(ligacao);
      aviso(t("web_ligacao_copiada"), "aviso");
    } catch {
      aviso(ligacao, "aviso");
    }
  };

  const daPedida = pedida && sortearPosicoes(pedida.prova.quantos, pedida.quantos, pedida.semente);
  const caixaDosNomes = (
    <>
      <p className="suave dica" id="dica-nomes">
        {t("web_nomes_dica")}
      </p>
      <label>
        {t("web_nomes_lista")}
        <textarea
          ref={caixa}
          rows={8}
          value={texto}
          onChange={(e) => {
            limpar();
            setTexto(e.target.value);
          }}
          autoComplete="off"
          autoCorrect="off"
          spellCheck={false}
          translate="no"
          aria-describedby="dica-nomes"
          data-testid="nomes-lista"
        />
      </label>
    </>
  );

  return (
    <div className="pagina">
      <section className="cartao sorteio">
        <h1>{t("web_sorteio_h1")}</h1>
        <p className="texto-longo">{t("web_sorteio_intro")}</p>
        {escolha}
        {pedida && (
          <>
            <p data-testid="nomes-pedida">
              {t("web_nomes_pedida", { n: pedida.prova.quantos.toLocaleString(localeDe(lingua)) })}
            </p>
            {daPedida && (
              <p>
                <strong data-testid="nomes-posicoes">{asPosicoes(daPedida)}</strong>
              </p>
            )}
            <ProvaDosNomes prova={pedida.prova} testid="nomes-prova-pedida" />
          </>
        )}
        {/* sempre no mesmo sítio: ao colar a lista certa, o foco fica na caixa */}
        {caixaDosNomes}
        {pedida ? (
          <>
            {lidos.length > 0 && !certa && (
              <p role="alert" className="cor-aviso" data-testid="nomes-outra">
                {t("web_nomes_outra")}
              </p>
            )}
            <div className="botoes">
              <button type="button" className="secundario" onClick={recomecar} data-testid="nomes-recomecar">
                {t("limpar")}
              </button>
            </div>
          </>
        ) : (
          <>
            <div role="status" className="lista-resumo nomes-resumo" data-testid="nomes-resumo">
              {prova && <ProvaDosNomes prova={prova} testid="nomes-prova" />}
              {apurados.repetidos > 0 && (
                <p className="cor-aviso" data-testid="nomes-repetidos">
                  {t("web_nomes_repetidos", {
                    n: apurados.repetidos.toLocaleString(localeDe(lingua)),
                    exemplos: apurados.exemplos.join(", "),
                  })}
                </p>
              )}
            </div>
            {apurados.repetidos > 0 && (
              <label className="opcao">
                <input
                  type="checkbox"
                  checked={todasAsVezes}
                  onChange={(e) => {
                    limpar();
                    setTodasAsVezes(e.target.checked);
                  }}
                  data-testid="nomes-todas-as-vezes"
                />
                {t("web_nomes_contam")}
              </label>
            )}
            <label>
              {t("web_nomes_quantos")}
              <input
                value={quantos}
                onChange={(e) => {
                  limpar();
                  setQuantos(e.target.value);
                }}
                inputMode="numeric"
                data-testid="nomes-n"
              />
            </label>
            <p className="suave dica" id="dica-semente">
              {t("web_sorteio_semente_dica")}
            </p>
            <p className="suave dica" id="dica-drand">
              {t("web_sorteio_drand_aviso")}
            </p>
            {drand.campos}
            <div className="botoes">
              <button
                type="button"
                className={codigo.trim() ? "secundario" : undefined}
                onClick={() => void usarDrand()}
                aria-describedby="dica-drand"
                data-testid="nomes-drand"
              >
                {t("web_sorteio_drand")}
              </button>
            </div>
            <label>
              {t("web_sorteio_semente")}
              <input
                value={codigo}
                onChange={(e) => {
                  limpar();
                  setCodigo(e.target.value);
                }}
                maxLength={MAX_SEMENTE}
                autoComplete="off"
                aria-describedby="dica-semente"
                data-testid="nomes-codigo"
              />
            </label>
            <div className="botoes">
              <button type="button" onClick={() => executar()} data-testid="nomes-sortear">
                {t("web_sorteio_sortear")}
              </button>
            </div>
          </>
        )}
        {erro && (
          <p role="alert" className="cor-aviso" data-testid="sorteio-erro">
            {erro}
          </p>
        )}
        {!pedida && (resultado || (prova && codigo.trim())) && (
          <div className="palco-abrir">
            <label>
              {t("web_nomes_titulo")}
              <input
                value={titulo}
                onChange={(e) => setTitulo(e.target.value)}
                maxLength={60}
                autoComplete="off"
                data-testid="nomes-titulo"
              />
            </label>
            <div className="botoes">
              <button
                type="button"
                ref={botaoPalco}
                className="secundario"
                onClick={abrirPalco}
                data-testid="nomes-palco"
              >
                {t(nomes.length <= MAX_ROLETA ? "web_nomes_roleta" : "web_palco_abrir")}
              </button>
            </div>
          </div>
        )}
        {doPalco === "oculto" && !palco && (
          <div className="palco-abrir" data-testid="sorteio-por-revelar">
            <p>{t("web_palco_por_revelar")}</p>
            <div className="botoes">
              <button
                type="button"
                className="secundario"
                onClick={() => setDoPalco(null)}
                data-testid="sorteio-mostrar-aqui"
              >
                {t("web_palco_mostrar")}
              </button>
            </div>
          </div>
        )}
        {palco && resultado && (
          <SorteioPalco
            resultado={{ numeros: resultado.posicoes, nomes: resultado.nomes, lista: null, pesquisa: "" }}
            titulo={titulo.trim()}
            aoRevelarTudo={() => setDoPalco((d) => d && "revelado")}
            aoFechar={() => setPalco(false)}
          />
        )}
        <div className={aVista ? "sorteados" : undefined}>
          {/* a região viva está sempre na página: só assim os leitores de ecrã anunciam os nomes quando entram nela (#335) */}
          <div role="status" aria-live={doPalco ? "off" : undefined} data-testid="sorteio-anuncio">
            {aVista && (
              <div className="sorteio-numeros" key={aVista.vez} data-testid="nomes-resultado">
                <h2>{t("web_nomes_resultado")}</h2>
                <ol translate="no">
                  {sairam.map((nome, i) => (
                    // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
                    <li key={i}>{nome}</li>
                  ))}
                </ol>
                <RondasDoCodigo codigos={[codigo]} />
              </div>
            )}
          </div>
          {aVista && ligacao && (
            <>
              <p className="suave" data-testid="nomes-posicoes">
                {asPosicoes(aVista.posicoes)}
              </p>
              <div className="botoes">
                <button type="button" className="secundario" onClick={tirar} data-testid="nomes-tirar">
                  {t("web_nomes_tirar")}
                </button>
              </div>
              {fragmentoNomes ? (
                <label className="opcao">
                  <input
                    type="checkbox"
                    checked={comNomes}
                    onChange={(e) => setComNomes(e.target.checked)}
                    aria-describedby="nomes-ligacao"
                    data-testid="nomes-na-ligacao"
                  />
                  {t("web_nomes_ligacao")}
                </label>
              ) : (
                <p className="suave">{t("web_nomes_nao_cabe")}</p>
              )}
              <p className="suave">{t("web_nomes_sem")}</p>
              {fragmentoNomes && (
                <p className="cor-aviso" id="nomes-ligacao" data-testid="nomes-aviso">
                  {t("web_nomes_aviso")}
                </p>
              )}
              <Partilhar
                variante="resultado"
                conteudo={{
                  rotulo: t("web_sorteio_partilhar"),
                  assunto: t("web_sorteio"),
                  texto: comNomes
                    ? t("web_nomes_partilhar", { nomes: sairam.join(", ") })
                    : asPosicoes(aVista.posicoes),
                  url: ligacao,
                }}
              />
              <button
                type="button"
                className="texto"
                onClick={() => void copiar()}
                data-testid="nomes-copiar"
              >
                {t("web_copiar_ligacao")}
              </button>
            </>
          )}
        </div>
        <SorteiosFeitos
          atual={
            aVista?.aqui
              ? {
                  vez: aVista.vez,
                  ligacao: aVista.pesquisa + aVista.fragmento,
                  numeros: aVista.posicoes,
                  titulo: titulo.trim(),
                }
              : null
          }
        />
        <p className="suave">
          {t("web_nomes_como")} {t("web_sorteio_como")}{" "}
          <Ligacao para="/sorteio-de-rifa-verificavel" data-testid="sorteio-guia">
            {t("web_lp_ver_guia")}
          </Ligacao>
        </p>
        <Back />
      </section>
      <SorteioTexto />
    </div>
  );
}
