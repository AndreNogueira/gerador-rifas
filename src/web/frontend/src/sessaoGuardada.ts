// O id da sessão que este browser guarda para a retomar ao recarregar, e um sim/não: se ela tinha ficheiros (nunca os nomes).
// Com ele, uma sessão vazia que expirou troca-se por outra sem dizer nada; só se avisa quem perdeu mesmo alguma coisa (issue #268).
const CHAVE = "rifas.sessao";
const CHAVE_FICHEIROS = "rifas.sessao.ficheiros";

export interface Guardada {
  id: string;
  ficheiros: boolean;
}

export function lerSessao(): Guardada | null {
  try {
    const id = localStorage.getItem(CHAVE);
    return id ? { id, ficheiros: localStorage.getItem(CHAVE_FICHEIROS) === "1" } : null;
  } catch {
    return null;
  }
}

export function guardarSessao({ id, ficheiros }: Guardada): void {
  try {
    localStorage.setItem(CHAVE, id);
    if (ficheiros) localStorage.setItem(CHAVE_FICHEIROS, "1");
    else localStorage.removeItem(CHAVE_FICHEIROS);
  } catch {
    /* sem armazenamento */
  }
}

export function esquecerSessao(): void {
  try {
    localStorage.removeItem(CHAVE);
    localStorage.removeItem(CHAVE_FICHEIROS);
  } catch {
    /* sem armazenamento */
  }
}
