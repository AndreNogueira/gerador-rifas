import { flushSync } from "react-dom";

/**
 * Remove uma linha de uma lista sem o foco cair no `<body>` (#528): passa ao botão de remover que ficou no mesmo lugar (ou ao
 * anterior) e, sem nenhum, ao botão de acrescentar. Com o rato ou o dedo a página não salta.
 */
export function removerSemPerderFoco(
  ev: { detail: number },
  remover: () => void,
  /** os botões de remover que há depois, por ordem */
  botoes: string,
  posicao: number,
  reserva: string,
): void {
  flushSync(remover);
  const todos = document.querySelectorAll<HTMLElement>(botoes);
  const alvo = todos[posicao] ?? todos[posicao - 1] ?? document.querySelector<HTMLElement>(reserva);
  alvo?.focus({ preventScroll: ev.detail > 0 });
}
