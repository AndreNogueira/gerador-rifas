import { type CSSProperties, type ReactNode, useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { api, type PedidoBingo } from "./api";
import {
  CHAVE_BINGO,
  cartaoNumero,
  codigoDe,
  conferir,
  type Estado,
  guardar,
  jaSairam,
  lerGuardado,
  lerPalavras,
  MAX_CARTOES,
  MAX_EVENTO,
  MAX_LISTA,
  MAX_PALAVRAS,
  maximo,
  novaSemente,
  novoEstado,
  sementeDe,
  tirarMais,
  totalDoJogo,
} from "./bingo";
import { guardarBlob, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { useEcraInteiro } from "./ecraInteiro";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { erroDeConteudo, textoDoErro, useTentarDeNovo } from "./rede";

const ATRASO_MS = 500;
const TIPOS = ["75", "90", "palavras"] as const;

/** Um número como se diz e se mostra: «B 7» nos de 75, «7» nos de 90, a palavra nos de palavras. */
const comoSeLe = (tipo: PedidoBingo["tipo"], palavras: string[], n: number): string =>
  tipo === "palavras"
    ? (palavras[n - 1] ?? "")
    : tipo === "75"
      ? `${"BINGO"[Math.floor((n - 1) / 15)]} ${n}`
      : String(n);

/** O que está nesta página, guardado a cada mudança: uma página recarregada (ou outro separador) continua de onde se ia. */
function useBingo() {
  const [estado, setEstado] = useState<Estado>(() => lerGuardado() ?? novoEstado());
  const [porGuardar, setPorGuardar] = useState(() => lerGuardado() === undefined);
  const atual = useRef(estado);
  useEffect(() => {
    const aoMudar = (ev: StorageEvent) => {
      if (ev.key !== null && ev.key !== CHAVE_BINGO) return;
      atual.current = lerGuardado() ?? novoEstado();
      setEstado(atual.current);
    };
    window.addEventListener("storage", aoMudar);
    return () => window.removeEventListener("storage", aoMudar);
  }, []);
  const mudar = (fazer: (e: Estado) => Estado): Estado => {
    atual.current = fazer(atual.current);
    setPorGuardar(!guardar(atual.current));
    setEstado(atual.current);
    return atual.current;
  };
  const recomecar = () => {
    atual.current = novoEstado();
    setPorGuardar(!guardar(null));
    setEstado(atual.current);
  };
  return { estado, porGuardar, mudar, recomecar };
}

/** Todos os números (ou palavras) do jogo, com os que já saíram cheios. É só para ver: quem ouve tem a lista em `BingoMesa`. */
function BingoQuadro({
  tipo,
  palavras,
  total,
  saidos,
}: {
  tipo: PedidoBingo["tipo"];
  palavras: string[];
  total: number;
  saidos: ReadonlySet<number>;
}) {
  return (
    <div className="bingo-quadro" data-tipo={tipo} data-testid="bingo-quadro" aria-hidden="true">
      {Array.from({ length: total }, (_, i) => i + 1).flatMap((n) => [
        ...(tipo === "75" && n % 15 === 1 ? [<b key={`l${n}`}>{"BINGO"[(n - 1) / 15]}</b>] : []),
        <span key={n} className={saidos.has(n) ? "saiu" : undefined}>
          {tipo === "palavras" ? palavras[n - 1] : n}
        </span>,
      ])}
    </div>
  );
}

/** O número de um cartão -> as casas que já saíram, as linhas completas e o que falta. */
function BingoConferir({ pedido, saidos }: { pedido: Estado["pedido"]; saidos: ReadonlySet<number> }) {
  const { t } = useI18n();
  const [numero, setNumero] = useState("");
  const { tipo, tamanho, codigo } = pedido;
  const palavras = useMemo(
    () => (tipo === "palavras" ? lerPalavras(pedido.palavras) : []),
    [tipo, pedido.palavras],
  );
  const semente = sementeDe(tipo, tamanho, palavras, codigo);
  const n = /^\s*\d{1,4}\s*$/.test(numero) ? Number(numero) : 0;
  const cartao = useMemo(
    () => (semente ? cartaoNumero(tipo, tamanho, palavras.length, semente, n) : null),
    [semente, tipo, tamanho, palavras, n],
  );
  const conta = cartao && conferir(tipo, cartao, saidos);
  const maior = maximo(tipo, tamanho, palavras.length);
  return (
    <div className="bingo-conferir">
      <label>
        {t("web_bingo_numero")}
        <input
          data-testid="bingo-conferir-n"
          inputMode="numeric"
          autoComplete="off"
          maxLength={4}
          value={numero}
          onChange={(ev) => setNumero(ev.target.value)}
        />
      </label>
      <div role="status" data-testid="bingo-conferido">
        {!semente && <p>{t("err_bingo_codigo")}</p>}
        {semente && numero.trim() && !cartao && maior > 0 && <p>{t("err_bingo_quantos", { max: maior })}</p>}
        {conta && (
          <p>
            <strong>
              {t("web_bingo_cartao", { n })}:{" "}
              {conta.faltam ? t("web_bingo_linhas", { n: conta.linhas }) : t("web_bingo_completo")}
            </strong>
            {conta.faltam > 0 && (
              <>
                <br />
                {t("web_bingo_faltam", { n: conta.faltam })}
              </>
            )}
          </p>
        )}
      </div>
      {cartao && (
        <table className="bingo-cartao" data-tipo={tipo} data-testid="bingo-cartao">
          <tbody>
            {cartao.map((linha, i) => (
              // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada casa
              <tr key={i}>
                {linha.map((x, c) => (
                  // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada casa
                  <td key={c} className={x && saidos.has(x) ? "saiu" : undefined}>
                    {x === null ? (tipo === "90" ? "" : "★") : tipo === "palavras" ? palavras[x - 1] : x}
                    {x && saidos.has(x) ? <span className="so-leitores"> ✓</span> : null}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

/** O sorteador em ecrã inteiro, para projetar: fecha com Esc; Enter ou Espaço, no botão principal, tira o próximo. */
function BingoPalco({
  titulo,
  acoes,
  aConferir,
  children,
  aoConferir,
  aoFechar,
  aoTirar,
}: {
  titulo: string;
  acoes: ReactNode;
  aConferir: boolean;
  children: ReactNode;
  aoConferir: () => void;
  aoFechar: () => void;
  aoTirar?: () => void;
}) {
  const { t } = useI18n();
  const dialogo = useRef<HTMLDialogElement>(null);
  const corpo = useRef<HTMLDivElement>(null);
  const principal = useRef<HTMLButtonElement>(null);
  useEcraInteiro(dialogo, corpo, principal, aoFechar);
  return createPortal(
    <dialog
      ref={dialogo}
      className="palco"
      data-testid="bingo-palco"
      aria-label={titulo}
      onClose={() => !dialogo.current?.open && aoFechar()}
      onKeyDown={(e) => {
        if (e.key === "Escape") {
          e.preventDefault();
          aoFechar();
        } else if (e.repeat && (e.key === "Enter" || e.key === " ")) e.preventDefault(); // tecla presa não tira vários
      }}
    >
      <div ref={corpo} className="palco-corpo bingo">
        <h2 className="palco-titulo">{titulo}</h2>
        <div className="palco-area">{children}</div>
        <div className="palco-botoes">
          <button
            type="button"
            ref={principal}
            disabled={!aoTirar}
            onClick={aoTirar}
            data-testid="bingo-palco-tirar"
          >
            {t("web_bingo_tirar")}
          </button>
          <button
            type="button"
            className="secundario"
            aria-pressed={aConferir}
            onClick={aoConferir}
            data-testid="bingo-palco-conferir"
          >
            {t("web_bingo_conferir")}
          </button>
          {acoes}
          <button type="button" className="secundario" onClick={aoFechar} data-testid="bingo-palco-fechar">
            {t("web_guardados_fechar")}
          </button>
        </div>
      </div>
    </dialog>,
    document.body,
  );
}

/**
 * Cartões de bingo e sorteador (`/cartoes-de-bingo`, #513). O PDF faz-se no servidor (`core/bingo.py`); o sorteio, a voz e a conferência dos cartões
 * são todos daqui. Sem preços nem prémios em dinheiro, de propósito.
 */
export function Bingo() {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { correr, estado: estadoDoBotao } = useUmPedidoPorBotao();
  const { estado, porGuardar, mudar, recomecar } = useBingo();
  const { pedido: p, jogo, voz } = estado;
  const [previa, setPrevia] = useState("");
  const [erro, setErro] = useState("");
  const [passageira, setPassageira] = useState(false); // a última falha foi da ligação, não do que se escreveu
  const semRede = !!erro && passageira;
  const [tentativa] = useTentarDeNovo(semRede);
  const [aDesenhar, setADesenhar] = useState(false);
  const [palco, setPalco] = useState(false);
  const [aConferir, setAConferir] = useState(false);
  const botaoPalco = useRef<HTMLButtonElement>(null);
  const abriuPalco = useRef(false);

  const palavras = useMemo(
    () => (p.tipo === "palavras" ? lerPalavras(p.palavras) : []),
    [p.tipo, p.palavras],
  );
  const quantos = /^\s*\d{1,4}\s*$/.test(p.quantos) ? Number(p.quantos) : 0;
  const quantosServe = quantos >= 1 && quantos <= MAX_CARTOES;
  const semPalavras = p.tipo === "palavras" && !palavras.length;
  const corpo: PedidoBingo = { ...p, quantos };
  const chave = JSON.stringify(corpo);

  const total = totalDoJogo(p);
  const lista = useMemo(() => jaSairam(jogo, total), [jogo, total]);
  const saidos = useMemo(() => new Set(lista), [lista]);
  const ultimo = lista.at(-1);
  const aDecorrer = lista.length > 0;
  const ha = maximo(p.tipo, p.tamanho, palavras.length) > 0;

  // biome-ignore lint/correctness/useExhaustiveDependencies: `chave` resume o pedido inteiro
  useEffect(() => {
    if (!quantosServe || semPalavras) {
      setPrevia("");
      setErro("");
      setADesenhar(false);
      return;
    }
    const ctl = new AbortController();
    setADesenhar(true);
    const espera = setTimeout(() => {
      api
        .bingoPrevia(corpo, ctl.signal)
        .then((b) => {
          if (ctl.signal.aborted) return;
          setPrevia(URL.createObjectURL(b));
          setErro("");
          setADesenhar(false);
        })
        .catch((x: unknown) => {
          if (ctl.signal.aborted) return;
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

  // ao fechar o ecrã inteiro o foco volta ao botão que o abriu
  useEffect(() => {
    if (palco) abriuPalco.current = true;
    else if (abriuPalco.current) botaoPalco.current?.focus();
  }, [palco]);

  /** Muda o pedido. O tipo, o tamanho e as palavras entram na conferência do código: se ele servia, passa ao que serve agora (os 6 primeiros sinais ficam). */
  const mudarPedido = (m: Partial<Estado["pedido"]>) =>
    mudar((e) => {
      const de = e.pedido;
      const novo = { ...de, ...m };
      const semente =
        m.codigo === undefined && sementeDe(de.tipo, de.tamanho, lerPalavras(de.palavras), de.codigo);
      if (semente) novo.codigo = codigoDe(novo.tipo, novo.tamanho, lerPalavras(novo.palavras), semente);
      return { ...e, pedido: novo };
    });

  const temVoz = "speechSynthesis" in window;
  const dizer = (n: number | undefined) => {
    if (!temVoz || n === undefined) return;
    const falar = new SpeechSynthesisUtterance(comoSeLe(p.tipo, palavras, n));
    falar.lang = document.documentElement.lang;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(falar);
  };
  const tirar = () => {
    setAConferir(false);
    const { jogo: depois } = mudar(tirarMais);
    if (voz) dizer(jaSairam(depois, total).at(-1));
  };
  const podeTirar = ha && lista.length < total;
  const novoJogo = async () => {
    if (await confirmar(t("web_bingo_novo_confirmar"), t("web_bingo_novo")))
      mudar((e) => ({ ...e, jogo: null }));
  };
  const acoes = (
    <>
      <button
        type="button"
        className="secundario"
        disabled={!aDecorrer}
        data-testid={palco ? "bingo-palco-anular" : "bingo-anular"}
        onClick={() =>
          mudar((e) => ({ ...e, jogo: e.jogo && { ...e.jogo, saidos: Math.max(0, e.jogo.saidos - 1) } }))
        }
      >
        {t("web_bingo_anular")}
      </button>
      {temVoz && (
        <button
          type="button"
          className="secundario"
          disabled={!aDecorrer}
          data-testid={palco ? "bingo-palco-voz" : "bingo-ler"}
          onClick={() => dizer(ultimo)}
        >
          {t("web_sorteio_ler_voz")}
        </button>
      )}
    </>
  );

  const textoUltimo = ultimo === undefined ? "" : comoSeLe(p.tipo, palavras, ultimo);
  const mesa = (
    <div className="bingo-mesa">
      <div
        className="bingo-ultimo"
        style={
          {
            "--algarismos": Math.max(p.tipo === "90" ? 2 : 4, Array.from(textoUltimo).length),
          } as CSSProperties
        }
      >
        <p className="palco-numero" aria-hidden="true" data-testid="bingo-ultimo">
          {textoUltimo || "…"}
        </p>
      </div>
      <p className="bingo-contagem">{t("web_bingo_saidos", { n: lista.length, total })}</p>
      <BingoQuadro tipo={p.tipo} palavras={palavras} total={total} saidos={saidos} />
      <p role="status" className="so-leitores" data-testid="bingo-anuncio">
        {textoUltimo}
      </p>
      {aDecorrer && (
        <ol className="so-leitores" data-testid="bingo-saidos">
          {lista.map((n) => (
            <li key={n}>{comoSeLe(p.tipo, palavras, n)}</li>
          ))}
        </ol>
      )}
    </div>
  );

  const descarregar = () =>
    correr("pdf", async () => {
      try {
        mudar((e) => e); // guarda o código, mesmo que não se tenha mexido em nada: é o que confere estes cartões
        guardarBlob(await api.bingoPdf(corpo), `${t("web_fich_bingo")}.pdf`);
      } catch (x) {
        aviso(textoDoErro(x, t));
      }
    });
  const apagarTudo = async () => {
    if (await confirmar(t("web_confirmar_apagar"), t("web_precario_recomecar"))) recomecar();
  };

  return (
    <div className="pagina precario bingo">
      <article className="cartao texto-pagina" data-testid="bingo">
        <h1>{t("web_bingo_h1")}</h1>
        <p className="texto-longo">{t("web_bingo_intro")}</p>
        <p className="bingo-aviso" data-testid="bingo-aviso">
          {t("web_bingo_aviso")}
        </p>
        <p>
          <Back />
        </p>
      </article>
      <div className="precario-grelha">
        <div className="precario-editor">
          <section className="cartao texto-pagina">
            <h2>{t("web_bingo_titulo")}</h2>
            {aDecorrer && (
              <p className="suave dica" id="bingo-bloqueado" data-testid="bingo-bloqueado">
                {t("web_bingo_bloqueado")}
              </p>
            )}
            <fieldset
              className="calendario-tipo crachas-tipo"
              disabled={aDecorrer}
              aria-describedby={aDecorrer ? "bingo-bloqueado" : undefined}
            >
              <legend>{t("web_bingo_tipo")}</legend>
              {TIPOS.map((id) => (
                <label key={id} className="precario-caixa">
                  <input
                    type="radio"
                    name="bingo-tipo"
                    data-testid={`bingo-tipo-${id}`}
                    checked={p.tipo === id}
                    onChange={() => mudarPedido({ tipo: id })}
                  />
                  {t(`web_bingo_${id}`)}
                </label>
              ))}
            </fieldset>
            {p.tipo === "palavras" && (
              <>
                <label className="crachas-lista">
                  {t("web_bingo_lista", { max: MAX_PALAVRAS })}
                  <textarea
                    data-testid="bingo-palavras"
                    rows={8}
                    maxLength={MAX_LISTA}
                    autoComplete="off"
                    disabled={aDecorrer}
                    value={p.palavras}
                    onChange={(ev) => mudarPedido({ palavras: ev.target.value })}
                  />
                </label>
                <label>
                  {t("web_bingo_tamanho")}
                  <select
                    data-testid="bingo-tamanho"
                    disabled={aDecorrer}
                    value={p.tamanho}
                    onChange={(ev) => mudarPedido({ tamanho: Number(ev.target.value) })}
                  >
                    {[3, 4, 5].map((x) => (
                      <option key={x} value={x}>{`${x} × ${x}`}</option>
                    ))}
                  </select>
                </label>
              </>
            )}
            <div className="precario-opcoes">
              <label>
                {t("web_bingo_quantos")}
                <input
                  data-testid="bingo-quantos"
                  inputMode="numeric"
                  maxLength={4}
                  value={p.quantos}
                  aria-invalid={!quantosServe}
                  aria-describedby="bingo-total"
                  onChange={(ev) => mudarPedido({ quantos: ev.target.value })}
                />
              </label>
              <label>
                {t("web_bingo_por_folha")}
                <select
                  data-testid="bingo-por-folha"
                  value={p.por_folha}
                  onChange={(ev) => mudarPedido({ por_folha: Number(ev.target.value) })}
                >
                  {[1, 2, 4, 6].map((x) => (
                    <option key={x} value={x}>
                      {x}
                    </option>
                  ))}
                </select>
              </label>
            </div>
            <p id="bingo-total" data-testid="bingo-total">
              {quantosServe
                ? t("web_bingo_total", { n: quantos, paginas: Math.ceil(quantos / p.por_folha) })
                : t("err_bingo_quantos", { max: MAX_CARTOES })}
            </p>
            <label>
              {t("web_crachas_evento")}
              <input
                data-testid="bingo-evento"
                maxLength={MAX_EVENTO}
                value={p.evento}
                onChange={(ev) => mudarPedido({ evento: ev.target.value })}
              />
            </label>
            <label>
              {t("web_bingo_codigo")}
              <input
                data-testid="bingo-codigo"
                maxLength={20}
                autoComplete="off"
                autoCapitalize="characters"
                spellCheck={false}
                value={p.codigo}
                aria-describedby="bingo-codigo-dica"
                onChange={(ev) => mudarPedido({ codigo: ev.target.value })}
              />
            </label>
            <p className="suave dica" id="bingo-codigo-dica">
              {t("web_bingo_codigo_dica")}
            </p>
            <button
              type="button"
              className="secundario"
              data-testid="bingo-outros"
              onClick={() => mudarPedido({ codigo: codigoDe(p.tipo, p.tamanho, palavras, novaSemente()) })}
            >
              {t("web_bingo_codigo_novo")}
            </button>
            <p className="suave dica">{t("web_bingo_privacidade")}</p>
          </section>
        </div>

        <aside className="precario-previa cartao texto-pagina" aria-live="polite">
          <h2>{t("web_crachas_previa")}</h2>
          {previa ? (
            <img
              className={`precario-imagem${aDesenhar ? " a-desenhar" : ""}`}
              src={previa}
              alt={t("web_crachas_previa")}
              data-testid="bingo-previa"
              width={595}
              height={842}
            />
          ) : (
            aDesenhar && <p aria-busy="true">{t("web_precario_a_desenhar")}</p>
          )}
          {erro && (
            <p role="alert" data-testid="bingo-erro">
              {erro}
            </p>
          )}
          <div className="precario-acoes">
            <button
              type="button"
              className="botao"
              data-testid="bingo-pdf"
              disabled={!quantosServe || semPalavras || (!!erro && !semRede)}
              {...estadoDoBotao("pdf")}
              onClick={() => void descarregar()}
            >
              {t("web_precario_pdf")}
            </button>
            <button
              type="button"
              className="botao secundario"
              data-testid="bingo-recomecar"
              onClick={() => void apagarTudo()}
            >
              {t("web_precario_recomecar")}
            </button>
          </div>
        </aside>
      </div>

      <section className="cartao texto-pagina bingo-sorteador" data-testid="bingo-sorteador">
        <h2>{t("web_bingo_sorteador")}</h2>
        {porGuardar ? (
          <p role="alert" data-testid="bingo-por-guardar">
            {t("web_bingo_por_guardar")}
          </p>
        ) : (
          <p className="suave dica">{t("web_bingo_guardado")}</p>
        )}
        {temVoz && (
          <label className="precario-caixa">
            <input
              type="checkbox"
              data-testid="bingo-voz"
              checked={voz}
              onChange={(ev) => mudar((e) => ({ ...e, voz: ev.target.checked }))}
            />
            {t("web_bingo_voz")}
          </label>
        )}
        {!palco && mesa}
        <div className="bingo-botoes">
          <button type="button" disabled={!podeTirar} onClick={tirar} data-testid="bingo-tirar">
            {t("web_bingo_tirar")}
          </button>
          <button
            type="button"
            className="secundario"
            ref={botaoPalco}
            disabled={!ha}
            onClick={() => {
              setAConferir(false);
              setPalco(true);
            }}
            data-testid="bingo-abrir-palco"
          >
            {t("web_palco_abrir")}
          </button>
          {!palco && acoes}
          <button
            type="button"
            className="secundario"
            disabled={!aDecorrer}
            onClick={() => void novoJogo()}
            data-testid="bingo-novo"
          >
            {t("web_bingo_novo")}
          </button>
        </div>
        <h3>{t("web_bingo_conferir")}</h3>
        {!palco && <BingoConferir pedido={p} saidos={saidos} />}
      </section>

      {palco && (
        <BingoPalco
          titulo={p.evento.trim() || t("web_bingo_titulo")}
          acoes={acoes}
          aConferir={aConferir}
          aoConferir={() => setAConferir(!aConferir)}
          aoFechar={() => setPalco(false)}
          aoTirar={podeTirar ? tirar : undefined}
        >
          {aConferir ? <BingoConferir pedido={p} saidos={saidos} /> : mesa}
        </BingoPalco>
      )}
    </div>
  );
}
