import { type CSSProperties, useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { useI18n } from "./i18n";

/** Quantos segundos conta antes de os números rodarem, e quanto dura cada passo. */
const CONTAGEM = 3;
export const PASSO_MS = 800;
/** Cada número de efeito fica este tempo: menos de 3 mudanças por segundo, para nunca piscar. */
export const TROCA_MS = 340;
export const RODAR_MS = 7 * TROCA_MS;
/** A região viva tem de estar na página antes de receber o número, senão o leitor de ecrã não o anuncia. */
const ESPERA_MS = 100;

/** O que o ecrã mostra de um sorteio já feito: daqui não se calcula nem se altera nada. */
export interface ParaMostrar {
  numeros: readonly number[];
  lista: { numeros: readonly number[] } | null;
  /** a pesquisa do endereço (`?de=…&ate=…`): o intervalo, só para os números de efeito */
  pesquisa: string;
}

type Fase = "espera" | "contagem" | "rodar" | "revelado" | "todos";

/**
 * O sorteio em ecrã inteiro, para projetar (#501): título, contagem, números a rodar e o vencedor em letras enormes, um prémio de cada
 * vez. Os números que rodam são só efeito; o que fica é sempre `resultado.numeros[i]`. Há um só botão principal, sempre com o foco: Enter
 * ou Espaço salta a animação, passa ao prémio seguinte e fecha. Com «reduzir movimento» não há contagem nem números a rodar.
 *
 * É um `<dialog>` modal que ocupa a janela toda; quando o browser deixa, o seu conteúdo vai também para ecrã inteiro (o próprio `<dialog>`
 * não pode, e o iPhone não tem). Esc fecha os dois.
 */
export function SorteioPalco({
  resultado,
  titulo,
  aoRevelarTudo,
  aoLer,
  aoFechar,
}: {
  resultado: ParaMostrar;
  titulo: string;
  /** o último número já se viu */
  aoRevelarTudo: () => void;
  /** lê um texto em voz alta; sem ele o browser não sabe ler */
  aoLer?: (texto: string) => void;
  aoFechar: () => void;
}) {
  const { t } = useI18n();
  const { numeros } = resultado;
  const total = numeros.length;
  const [semMovimento] = useState(() => !!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches);
  const [i, setI] = useState(0);
  const [fase, setFase] = useState<Fase>(semMovimento ? "espera" : "contagem");
  const [conta, setConta] = useState(CONTAGEM);
  const [efeito, setEfeito] = useState<number | null>(null);
  const dialogo = useRef<HTMLDialogElement>(null);
  const corpo = useRef<HTMLDivElement>(null);
  const principal = useRef<HTMLButtonElement>(null);
  const fechar = useRef(aoFechar);
  fechar.current = aoFechar;

  const p = new URLSearchParams(resultado.pesquisa);
  const [de, ate] = [Number(p.get("de")), Number(p.get("ate"))];
  // o mais comprido do intervalo e do resultado: o tamanho das letras não salta enquanto os números rodam
  const algarismos = Math.max(...[de, ate, ...numeros].map((n) => String(n).length));

  useEffect(() => {
    const d = dialogo.current as HTMLDialogElement;
    const c = corpo.current as HTMLDivElement;
    if (typeof d.showModal !== "function") d.setAttribute("open", "");
    else if (!d.open) d.showModal();
    principal.current?.focus();
    // em ecrã inteiro o Esc só sai do ecrã inteiro, sem chegar à página: é esta saída que fecha o resto
    let dentro = false;
    const mudou = () => {
      if (document.fullscreenElement === c) dentro = true;
      else if (dentro && !document.fullscreenElement) fechar.current();
    };
    document.addEventListener("fullscreenchange", mudou);
    // recusado, ou sem ecrã inteiro (iPhone): fica a ocupar a janela
    void Promise.resolve(c.requestFullscreen?.()).then(
      // fechado antes de o pedido ser atendido
      () => !c.isConnected && document.fullscreenElement && void document.exitFullscreen(),
      () => {},
    );
    return () => {
      document.removeEventListener("fullscreenchange", mudou);
      if (document.fullscreenElement === c) void document.exitFullscreen();
      window.speechSynthesis?.cancel();
    };
  }, []);

  useEffect(() => {
    if (fase === "espera") {
      const id = setTimeout(() => setFase("revelado"), ESPERA_MS);
      return () => clearTimeout(id);
    }
    if (fase === "contagem") {
      const id = setTimeout(() => (conta > 1 ? setConta(conta - 1) : setFase("rodar")), PASSO_MS);
      return () => clearTimeout(id);
    }
  }, [fase, conta]);

  useEffect(() => {
    if (fase !== "rodar") return;
    const lista = resultado.lista?.numeros;
    const qualquer = () =>
      lista?.length
        ? (lista[Math.floor(Math.random() * lista.length)] as number)
        : de + Math.floor(Math.random() * (ate - de + 1));
    setEfeito(qualquer());
    const troca = setInterval(() => setEfeito(qualquer()), TROCA_MS);
    const fim = setTimeout(() => setFase("revelado"), RODAR_MS);
    return () => {
      clearInterval(troca);
      clearTimeout(fim);
    };
  }, [fase, de, ate, resultado.lista]);

  const ultimo = i === total - 1;
  // biome-ignore lint/correctness/useExhaustiveDependencies: só quando o último número aparece
  useEffect(() => {
    if (fase === "revelado" && ultimo) aoRevelarTudo();
  }, [fase, ultimo]);

  const avancar = () => {
    if (fase === "todos" || (fase === "revelado" && ultimo && total === 1)) return aoFechar();
    if (fase !== "revelado") return setFase("revelado");
    if (ultimo) return setFase("todos");
    setI(i + 1);
    setConta(CONTAGEM);
    setEfeito(null);
    setFase(semMovimento ? "revelado" : "contagem");
  };

  const posicao = total > 1 ? t("web_palco_premio", { n: i + 1, total }) : t("web_palco_vencedor");
  const anuncio = fase === "revelado" ? `${posicao}: ${numeros[i]}` : "";
  const acaba = fase === "todos" || (fase === "revelado" && ultimo && total === 1);
  const rotulo = acaba
    ? t("web_guardados_fechar")
    : fase !== "revelado"
      ? t("web_palco_saltar")
      : ultimo
        ? t("web_palco_todos")
        : t("web_palco_seguinte");
  const lido = fase === "todos" ? `${t("web_sorteio_resultado")}: ${numeros.join(", ")}` : anuncio;

  return createPortal(
    <dialog
      ref={dialogo}
      className="palco"
      data-testid="palco"
      aria-label={titulo || t("web_sorteio")}
      onClose={() => !dialogo.current?.open && aoFechar()}
      onKeyDown={(e) => {
        if (e.key === "Escape") {
          e.preventDefault();
          return aoFechar();
        }
        if (e.key !== "Enter" && e.key !== " ") return;
        if (e.repeat)
          e.preventDefault(); // tecla presa não passa prémios
        else if (!(e.target instanceof HTMLButtonElement)) {
          // depois de um clique fora dos botões o foco já não está no principal: a tecla avança na mesma
          e.preventDefault();
          avancar();
        }
      }}
    >
      <div ref={corpo} className="palco-corpo" style={{ "--algarismos": algarismos } as CSSProperties}>
        <h2 className="palco-titulo" data-testid="palco-titulo">
          {titulo}
        </h2>
        <div className="palco-area">
          {fase === "todos" ? (
            <div className="palco-todos">
              <h3>{t("web_sorteio_resultado")}</h3>
              <ol data-testid="palco-todos">
                {numeros.map((n, j) => (
                  // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
                  <li key={j}>
                    <span>{t("web_palco_premio", { n: j + 1, total })}</span>
                    <strong>{n}</strong>
                  </li>
                ))}
              </ol>
            </div>
          ) : (
            <div aria-hidden="true" className="palco-um">
              <p className="palco-posicao">{posicao}</p>
              {fase === "contagem" && (
                <p key={conta} className="palco-numero palco-contagem" data-testid="palco-contagem">
                  {conta}
                </p>
              )}
              {fase === "rodar" && (
                <p key={efeito} className="palco-numero palco-rodar" data-testid="palco-rodar">
                  {efeito}
                </p>
              )}
              {fase === "espera" && <p className="palco-numero">…</p>}
              {fase === "revelado" && (
                <p className="palco-numero palco-vencedor" data-testid="palco-vencedor">
                  {numeros[i]}
                </p>
              )}
            </div>
          )}
        </div>
        <p role="status" className="so-leitores" data-testid="palco-anuncio">
          {anuncio}
        </p>
        <div className="palco-botoes">
          <button type="button" ref={principal} onClick={avancar} data-testid="palco-avancar">
            {rotulo}
          </button>
          {aoLer && lido && (
            <button type="button" className="secundario" onClick={() => aoLer(lido)} data-testid="palco-voz">
              {t("web_sorteio_ler_voz")}
            </button>
          )}
          {!acaba && (
            <button type="button" className="secundario" onClick={aoFechar} data-testid="palco-fechar">
              {t("web_guardados_fechar")}
            </button>
          )}
        </div>
      </div>
    </dialog>,
    document.body,
  );
}
