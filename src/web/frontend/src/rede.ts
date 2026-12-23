import { useCallback, useEffect, useRef, useState } from "react";
import { ErroApi } from "./api";
import type { Params } from "./i18n";

const PRIMEIRA_ESPERA_MS = 3000;
const ESPERA_MAXIMA_MS = 60_000;

/**
 * Volta a tentar sozinho enquanto `falhou`: logo que o browser diz que a rede voltou, e de vez em quando (3 s, 6 s, 12 s… até 1 min), porque um
 * servidor a reiniciar não gera nenhum evento. Devolve o número da tentativa, para pôr nas dependências do efeito que faz o pedido, e uma
 * função para tentar já.
 */
export function useTentarDeNovo(falhou: boolean): [number, () => void] {
  const [tentativa, setTentativa] = useState(0);
  const seguidas = useRef(0);
  const ja = useCallback(() => setTentativa((n) => n + 1), []);
  // biome-ignore lint/correctness/useExhaustiveDependencies: cada tentativa falhada marca a seguinte
  useEffect(() => {
    if (!falhou) {
      seguidas.current = 0;
      return;
    }
    const espera = setTimeout(ja, Math.min(ESPERA_MAXIMA_MS, PRIMEIRA_ESPERA_MS * 2 ** seguidas.current));
    seguidas.current += 1;
    window.addEventListener("online", ja);
    return () => {
      clearTimeout(espera);
      window.removeEventListener("online", ja);
    };
  }, [falhou, tentativa, ja]);
  return [tentativa, ja];
}

/** O que se diz à pessoa quando um pedido à API falha: a mensagem do servidor (já traduzida) ou, sem resposta dele, a frase da ligação. */
export function textoDoErro(e: unknown, t: (chave: string, params?: Params) => string): string {
  return e instanceof ErroApi ? e.message : t("web_erro_rede");
}

/** O servidor recusou o que se pediu (4xx): repetir igual não muda nada. Tudo o resto (sem rede, 5xx, pedidos a mais) passa sozinho. */
export function erroDeConteudo(e: unknown): boolean {
  return e instanceof ErroApi && e.estado >= 400 && e.estado < 500 && e.estado !== 429;
}
