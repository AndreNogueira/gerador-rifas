// As preferências da interface (língua, tema visual e modo claro/escuro) guardadas em cookies primários, só neste browser.
//
// Porquê cookies e não o armazenamento local: o servidor também os lê, e só para UMA coisa — quem abre `/` (o português, sem prefixo)
// e já escolheu outra língua é levado para a sua (`/en`, `/pt-br`…). A língua de cada página continua a ser a do URL: um URL com
// prefixo nunca muda por causa do cookie, e um robô (que não guarda cookies) vê sempre a página de `/` em português (SEO, `docs/SEO.md`).
//
// Nada aqui identifica ninguém: os valores são só códigos fixos («en», «escuro», «natal»), validados aqui e no servidor. Sem
// `HttpOnly` porque o próprio `index.html` lê o tema antes de pintar; `SameSite=Lax`, `Secure` em HTTPS, 1 ano. Escolher o que seria o
// automático (português, «auto», o tema da época) APAGA o cookie em vez de o guardar. Na primeira vez que se guarda um cookie aparece um
// aviso (`AvisoCookies.tsx`) com «Esquecer», que apaga tudo e deixa de guardar até a página fechar (`sessionStorage`).

export type Preferencia = "lingua" | "tema" | "visual";

export const COOKIES: Record<Preferencia, string> = {
  lingua: "rifas_lingua",
  tema: "rifas_tema",
  visual: "rifas_visual",
};
/** «Já vi o aviso»: só para não o repetir. */
export const COOKIE_AVISO = "rifas_aviso";
/** As chaves antigas do armazenamento local (até à 3.x): lidas uma vez, passadas para o cookie e apagadas. */
const ANTIGAS: Partial<Record<Preferencia, string>> = { tema: "rifas.tema", visual: "rifas.visual" };
const ESQUECIDO = "rifas.esquecer"; // sessionStorage: «Esquecer» vale até a página fechar
const UM_ANO = 365 * 24 * 60 * 60;
const VALOR = /^[a-z0-9-]{1,20}$/; // só códigos simples: nada de texto livre num cookie

const ouvintes = new Set<() => void>();
let avisoPendente = false;

export function lerCookie(nome: string): string | null {
  for (const parte of document.cookie.split(";")) {
    const i = parte.indexOf("=");
    if (i > 0 && parte.slice(0, i).trim() === nome) {
      const v = decodeURIComponent(parte.slice(i + 1).trim());
      return VALOR.test(v) ? v : null;
    }
  }
  return null;
}

function escreverCookie(nome: string, valor: string | null): void {
  const seguro = window.location.protocol === "https:" ? "; Secure" : "";
  // biome-ignore lint/suspicious/noDocumentCookie: a Cookie Store API é assíncrona e falta em browsers ainda em uso; o index.html lê estes cookies antes de pintar
  document.cookie =
    valor === null
      ? `${nome}=; Path=/; Max-Age=0; SameSite=Lax${seguro}`
      : `${nome}=${encodeURIComponent(valor)}; Path=/; Max-Age=${UM_ANO}; SameSite=Lax${seguro}`;
}

function esquecido(): boolean {
  try {
    return sessionStorage.getItem(ESQUECIDO) === "1";
  } catch {
    return false;
  }
}

function avisar(): void {
  // fora do render em curso (a primeira leitura acontece dentro de um `useState`): os ouvintes atualizam o estado do aviso
  queueMicrotask(() => {
    for (const f of ouvintes) f();
  });
}

/** A preferência guardada (ou null). Na primeira leitura depois da 3.x passa a que estava no armazenamento local para o cookie. */
export function lerPreferencia(p: Preferencia): string | null {
  const v = lerCookie(COOKIES[p]);
  if (v !== null) return v;
  const antiga = ANTIGAS[p];
  if (!antiga) return null;
  try {
    const velha = localStorage.getItem(antiga);
    if (velha === null) return null;
    localStorage.removeItem(antiga);
    if (!VALOR.test(velha)) return null;
    guardarPreferencia(p, velha);
    return velha;
  } catch {
    return null;
  }
}

/** Guarda (ou, com null, apaga) a preferência. Depois de «Esquecer» nesta página não se guarda nada. */
export function guardarPreferencia(p: Preferencia, valor: string | null): void {
  if (valor !== null && (!VALOR.test(valor) || esquecido())) return;
  try {
    escreverCookie(COOKIES[p], valor);
  } catch {
    return; // sem cookies: a escolha vale só nesta página
  }
  if (valor !== null && lerCookie(COOKIE_AVISO) === null && !avisoPendente) {
    avisoPendente = true;
    avisar();
  }
}

/** Se o aviso dos cookies deve aparecer agora. */
export function avisoPorVer(): boolean {
  return avisoPendente;
}

/** «OK»: o aviso não volta a aparecer neste browser. */
export function avisoVisto(): void {
  avisoPendente = false;
  try {
    escreverCookie(COOKIE_AVISO, "1");
  } catch {
    /* sem cookies */
  }
  avisar();
}

/** «Esquecer»: apaga os cookies das preferências (e o do aviso) e não guarda mais nada até a página fechar. */
export function esquecerPreferencias(): void {
  avisoPendente = false;
  try {
    for (const nome of [...Object.values(COOKIES), COOKIE_AVISO]) escreverCookie(nome, null);
  } catch {
    /* sem cookies */
  }
  try {
    sessionStorage.setItem(ESQUECIDO, "1");
  } catch {
    /* sem armazenamento */
  }
  avisar();
}

export function subscreverAviso(f: () => void): () => void {
  ouvintes.add(f);
  return () => {
    ouvintes.delete(f);
  };
}

/** Só para os testes: volta ao estado inicial. */
export function _reiniciar(): void {
  avisoPendente = false;
  ouvintes.clear();
}

/** Só para os testes: escreve um cookie tal e qual (valores estranhos incluídos). */
export function _cookieBruto(texto: string): void {
  // biome-ignore lint/suspicious/noDocumentCookie: ver `escreverCookie`
  document.cookie = texto;
}
