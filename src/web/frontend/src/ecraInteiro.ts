import { type RefObject, useEffect, useRef } from "react";

/**
 * O que se projeta na festa (o sorteio, #501, e o bingo, #513): um `<dialog>` modal que ocupa a janela toda e, quando o browser deixa, o seu
 * conteúdo também em ecrã inteiro (o próprio `<dialog>` não pode, e o iPhone não tem). Sair do ecrã inteiro com Esc chama `aoFechar`.
 */
export function useEcraInteiro(
  dialogo: RefObject<HTMLDialogElement | null>,
  corpo: RefObject<HTMLDivElement | null>,
  principal: RefObject<HTMLButtonElement | null>,
  aoFechar: () => void,
): void {
  const fechar = useRef(aoFechar);
  fechar.current = aoFechar;

  // biome-ignore lint/correctness/useExhaustiveDependencies: só ao abrir e ao fechar; as referências não mudam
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
}
