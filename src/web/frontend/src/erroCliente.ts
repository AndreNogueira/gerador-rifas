import { ErroRede } from "./api";
import { KNOWN_PATHS } from "./caminhos";
import { enviarMedida } from "./desempenho";
import { GUIAS } from "./Guia";
import { semPrefixo } from "./rota";

// Avisa o servidor de que o site falhou no browser de alguém (issue #346): um erro no nosso código, uma promessa rejeitada ou um ficheiro nosso que não
// carregou. Vão SÓ três códigos de listas fechadas: o tipo, a página (o caminho de uma página que existe, sem língua nem parâmetros) e a classe do erro
// («TypeError»). A mensagem e a pilha nunca saem do browser: a pilha lê-se aqui só para saber se o erro é de um ficheiro do site, porque os das extensões
// do browser não nos dizem respeito. No máximo um aviso de cada tipo por separador; o painel do dono não conta.

export type TipoDeErro = "erro" | "promessa" | "carregamento";

/** As classes que se dizem ao servidor (a mesma lista de `modelos.CLASSES_DE_ERRO`: um teste confere); qualquer outra é «outra». */
export const CLASSES = [
  "AbortError",
  "AggregateError",
  "Error",
  "EvalError",
  "InvalidStateError",
  "NotAllowedError",
  "NotFoundError",
  "QuotaExceededError",
  "RangeError",
  "ReferenceError",
  "SecurityError",
  "SyntaxError",
  "TypeError",
  "URIError",
];

/** Se o endereço é de um ficheiro compilado do próprio site (`/assets/…`). */
function doSite(endereco: string): boolean {
  try {
    const u = new URL(endereco);
    return u.origin === window.location.origin && u.pathname.startsWith("/assets/");
  } catch {
    return false;
  }
}

/** O endereço do ficheiro onde o erro nasceu: o da primeira linha da pilha que tem um («at f (https://…)» no Chrome, «f@https://…» nos outros). */
function ficheiroDoErro(erro: unknown): string {
  const pilha = erro instanceof Error || erro instanceof DOMException ? (erro as Error).stack : "";
  for (const linha of String(pilha ?? "").split("\n")) {
    const m = /(?:^\s*at\s.*?|@)([a-z][a-z+.-]*:\/\/[^\s)]+)/i.exec(linha);
    if (m?.[1]) return m[1];
  }
  return "";
}

function paginaAtual(): string {
  const caminho = semPrefixo(window.location.pathname);
  return caminho === "/" || KNOWN_PATHS.includes(caminho) || GUIAS[caminho] ? caminho : "outra";
}

function classeDe(erro: unknown): string {
  const nome = (erro as { name?: unknown } | null | undefined)?.name;
  return CLASSES.find((c) => c === nome) ?? "outra";
}

export function avisarErro(tipo: TipoDeErro, erro?: unknown): void {
  try {
    const pagina = paginaAtual();
    const marca = `rifas.erro.${tipo}`;
    if (pagina === "/admin" || sessionStorage.getItem(marca)) return;
    sessionStorage.setItem(marca, "1");
    enviarMedida("/api/erro-cliente", {
      tipo,
      pagina,
      classe: tipo === "carregamento" ? "" : classeDe(erro),
    });
  } catch {
    /* sem armazenamento não se conta (para não repetir), e um aviso nunca provoca outro erro */
  }
}

/** Uma página que rebentou ao desenhar: o React apanha o erro (`LimiteDeErro`) e por isso ele não chega ao `window`. */
export function avisarErroDaPagina(erro: unknown): void {
  if (erro instanceof ErroRede) avisarErro("carregamento");
  else avisarErro("erro", erro);
}

function aoErro(e: Event): void {
  if (e instanceof ErrorEvent) {
    if (doSite(e.filename) || doSite(ficheiroDoErro(e.error))) avisarErro("erro", e.error);
    return;
  }
  const alvo = e.target;
  const endereco =
    alvo instanceof HTMLScriptElement ? alvo.src : alvo instanceof HTMLLinkElement ? alvo.href : "";
  if (doSite(endereco)) avisarErro("carregamento");
}

function aoRejeitar(e: PromiseRejectionEvent): void {
  // a falta de rede não é uma avaria do site
  if (!(e.reason instanceof ErroRede) && doSite(ficheiroDoErro(e.reason))) avisarErro("promessa", e.reason);
}

/** Liga-se antes de desenhar o que quer que seja: uma página em branco também conta. */
export function vigiarErros(): void {
  window.addEventListener("error", aoErro, true); // `true`: a falha de um ficheiro não sobe até ao `window`
  window.addEventListener("unhandledrejection", aoRejeitar);
}
