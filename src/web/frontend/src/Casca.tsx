import type { ReactNode } from "react";
import { INCORPORADO } from "./caminhos";

/** O nome da app que o servidor pôs na casca do HTML, já na língua da página: lê-se antes de o React a substituir. */
const NOME = document.querySelector("#raiz .casca .nome")?.textContent || "Gerador de Rifas";

/**
 * A página enquanto os textos não chegam: o mesmo que o `index.html` já mostra antes de o JavaScript correr (ícone, nome e o espaço do
 * conteúdo), para nada piscar entre um e outro. Só classes do cabeçalho a sério (`Cabecalho.tsx`), por isso a altura é a mesma.
 */
export function Casca({ children }: { children?: ReactNode }) {
  const conteudo = children ?? <p aria-busy="true">…</p>;
  if (window.location.pathname === INCORPORADO) return conteudo; // dentro de outro site não há cabeçalho
  return (
    <div className="casca">
      <header className="topo">
        <div className="marca">
          <img src="/icone.svg" alt="" width={46} height={46} />
          <p className="nome">{NOME}</p>
        </div>
      </header>
      <div className="conteudo">{conteudo}</div>
    </div>
  );
}
