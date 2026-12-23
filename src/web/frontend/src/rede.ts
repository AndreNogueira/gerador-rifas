import { useCallback, useEffect, useRef, useState } from "react";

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
