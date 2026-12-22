// Que sessão é a deste separador (issues #268 e #326).
//
// Cada separador tem a sua: o id fica no `sessionStorage`, que sobrevive a recarregar e não se partilha. O `localStorage` guarda a última sessão com
// trabalho, só para a retomar ao voltar a abrir o browser. Como duplicar um separador copia o `sessionStorage`, e um separador novo lê o mesmo
// `localStorage`, quem usa uma sessão reserva-a (`navigator.locks`, solta-se sozinho quando o separador fecha): quem não a conseguir reservar cria outra.
//
// Junto do id fica um sim/não: se a sessão tinha ficheiros (nunca os nomes). Assim uma sessão vazia que expirou troca-se sem dizer nada.
const CHAVE = "rifas.sessao";
const CHAVE_FICHEIROS = "rifas.sessao.ficheiros";
/** Ao recarregar, a página anterior pode demorar um instante a soltar a reserva: espera-se por ela antes de a dar como ocupada. */
const ESPERA_RESERVA_MS = 1000;

export interface Guardada {
  id: string;
  ficheiros: boolean;
}

function ler(armazem: Storage): Guardada | null {
  const id = armazem.getItem(CHAVE);
  return id ? { id, ficheiros: armazem.getItem(CHAVE_FICHEIROS) === "1" } : null;
}

function escrever(armazem: Storage, { id, ficheiros }: Guardada): void {
  armazem.setItem(CHAVE, id);
  if (ficheiros) armazem.setItem(CHAVE_FICHEIROS, "1");
  else armazem.removeItem(CHAVE_FICHEIROS);
}

function apagar(armazem: Storage): void {
  armazem.removeItem(CHAVE);
  armazem.removeItem(CHAVE_FICHEIROS);
}

/** Sem armazenamento (bloqueado, cheio) tudo isto fica em silêncio: só não se retoma a sessão. */
function tentar<T>(fazer: () => T): T | null {
  try {
    return fazer();
  } catch {
    return null;
  }
}

/** A sessão a retomar: a deste separador ou, num separador novo, a última com trabalho neste browser. */
export function lerSessao(): (Guardada & { desteSeparador: boolean }) | null {
  const minha = tentar(() => ler(sessionStorage));
  if (minha) return { ...minha, desteSeparador: true };
  const ultima = tentar(() => ler(localStorage));
  return ultima && { ...ultima, desteSeparador: false };
}

export function guardarSessao(s: Guardada): void {
  tentar(() => escrever(sessionStorage, s));
  tentar(() => {
    const ultima = ler(localStorage);
    // uma sessão ainda vazia não tira o lugar ao trabalho de outro separador
    if (s.ficheiros || !ultima?.ficheiros || ultima.id === s.id) escrever(localStorage, s);
  });
}

export function esquecerSessao(id: string): void {
  for (const armazem of [() => sessionStorage, () => localStorage])
    tentar(() => {
      if (ler(armazem())?.id === id) apagar(armazem());
    });
}

/**
 * Reserva a sessão para este separador. Devolve a função que a solta, ou `null` se outro separador a está a usar.
 * Sem `navigator.locks` (browser antigo, ou site sem HTTPS) não há como saber: aceita-se, como antes.
 */
export function reservarSessao(id: string, esperar: boolean): Promise<(() => void) | null> {
  const reservas = typeof navigator === "undefined" ? undefined : navigator.locks;
  if (!reservas) return Promise.resolve(() => undefined);
  return new Promise((resolver) => {
    const desistir = new AbortController();
    const espera = esperar ? setTimeout(() => desistir.abort(), ESPERA_RESERVA_MS) : undefined;
    reservas
      .request(`${CHAVE}.${id}`, esperar ? { signal: desistir.signal } : { ifAvailable: true }, (reserva) => {
        clearTimeout(espera);
        if (!reserva) {
          resolver(null);
          return undefined;
        }
        return new Promise<void>((soltar) => resolver(soltar)); // fica reservada enquanto isto não acabar
      })
      .catch(() => {
        clearTimeout(espera);
        resolver(desistir.signal.aborted ? null : () => undefined); // reservas proibidas neste contexto: como se não existissem
      });
  });
}
