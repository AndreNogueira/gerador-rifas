// O que é comum às imagens desenhadas no browser (canvas) e partilhadas como PNG: ajustar o texto, fazer o ficheiro, descarregar e partilhar.
// Nada vai ao servidor. A letra é a do sistema, para o chinês, o japonês, o coreano e o hindi saírem sem carregar mais nada.
import { guardarBlob } from "./descarga";

export const LETRA = "system-ui, sans-serif";

export type Tela = Pick<
  CanvasRenderingContext2D,
  | "fillStyle"
  | "strokeStyle"
  | "lineWidth"
  | "font"
  | "textAlign"
  | "textBaseline"
  | "fillRect"
  | "strokeRect"
  | "beginPath"
  | "moveTo"
  | "lineTo"
  | "stroke"
  | "fillText"
  | "measureText"
>;

/** Põe a letra no maior tamanho, até `tamanho`, em que `texto` cabe em `largura` (nunca abaixo de `minimo`). */
export function letraQueCabe(c: Tela, texto: string, largura: number, tamanho: number, minimo: number): void {
  c.font = `700 ${tamanho}px ${LETRA}`;
  const medida = c.measureText(texto).width;
  if (medida > largura)
    c.font = `700 ${Math.max(minimo, Math.floor((tamanho * largura) / medida))}px ${LETRA}`;
}

/** O texto em até `max` linhas que cabem em `largura`; o que sobrar corta-se com «…». */
export function emLinhas(c: Tela, texto: string, largura: number, max: number): string[] {
  const cabe = (s: string) => c.measureText(s).width <= largura;
  const linhas: string[] = [];
  let resto = Array.from(texto.trim());
  while (resto.length) {
    if (cabe(resto.join(""))) return [...linhas, resto.join("")];
    const ultima = linhas.length === max - 1;
    let n = resto.length;
    while (n > 1 && !cabe(resto.slice(0, n).join("") + (ultima ? "…" : ""))) n--;
    if (ultima) return [...linhas, `${resto.slice(0, n).join("").trimEnd()}…`];
    const espaco = resto.lastIndexOf(" ", n);
    const corte = espaco > 0 ? espaco : n;
    linhas.push(resto.slice(0, corte).join("").trimEnd());
    resto = Array.from(resto.slice(corte).join("").trimStart());
  }
  return linhas;
}

export const paraFicheiro = (tela: HTMLCanvasElement, nome: string) =>
  new Promise<File>((resolver, rejeitar) =>
    tela.toBlob(
      (b) => (b ? resolver(new File([b], nome, { type: "image/png" })) : rejeitar(new Error("canvas"))),
      "image/png",
    ),
  );

/** Descarrega os ficheiros um a um. */
export async function descarregar(ficheiros: File[]): Promise<void> {
  for (const [i, f] of ficheiros.entries()) {
    if (i) await new Promise((r) => setTimeout(r, 400)); // várias de seguida: há browsers que só ficavam com a última
    guardarBlob(f, f.name);
  }
}

/** Se o browser sabe partilhar estes ficheiros. */
export const partilhavel = (ficheiros: File[]): boolean => !!navigator.canShare?.({ files: ficheiros });

/** Partilha os ficheiros (com o `texto`, se houver); se a partilha falhar, descarrega-os. */
export async function partilhar(ficheiros: File[], texto?: string): Promise<void> {
  try {
    await navigator.share({ files: ficheiros, ...(texto && { text: texto }) });
  } catch (e) {
    if ((e as Error)?.name !== "AbortError") await descarregar(ficheiros); // fechar a janela de partilha não é um erro
  }
}
