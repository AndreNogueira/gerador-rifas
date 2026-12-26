// A imagem do quadro de números (#502), desenhada aqui no browser (canvas), sem pedir nada ao servidor. Pensada para o WhatsApp, que reduz a
// 1600 px o lado maior e comprime: cada imagem tem 1080 px de largura e nunca passa dos 1600 de altura, e um quadro grande sai em várias.
// Livre ou ocupado não se distingue só pela cor: o ocupado é cinzento E riscado. As cores são fixas, claras, seja qual for o tema do site.
import { type Quadro, todosOsNumeros } from "./quadro";

export const LARGURA = 1080;
export const ALTURA_MAX = 1600;
const MARGEM = 40;
const TOPO = 176; // o título e a legenda
const FOLGA = 8;
const LETRA = "system-ui, sans-serif";
const [PAPEL, TINTA, SUAVE, CINZENTO, APAGADO] = ["#ffffff", "#17112e", "#4d4766", "#dcd9e4", "#57516b"];

export interface TextosDaImagem {
  livres: string;
  ocupados: string;
  data: string;
}

interface Plano {
  colunas: number;
  linhas: number;
  altura: number; // de cada quadrado
}

/** Quantos números leva cada imagem: 200 (só os números), ou 75 a 100 com nomes. Nunca mais de 10 imagens, o que o Chrome aceita partilhar de uma vez. */
export function planear(quantos: number, comNomes: boolean): Plano {
  if (comNomes) return { colunas: quantos <= 750 ? 3 : 4, linhas: 25, altura: 46 };
  return { colunas: 10, linhas: 20, altura: quantos <= 100 ? 92 : 58 };
}

type Tela = Pick<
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
function letraQueCabe(c: Tela, texto: string, largura: number, tamanho: number, minimo: number): void {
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

function quadrado(c: Tela, x: number, y: number, l: number, a: number, ocupado: boolean): void {
  if (ocupado) {
    c.fillStyle = CINZENTO;
    c.fillRect(x, y, l, a);
    return;
  }
  c.strokeStyle = TINTA;
  c.lineWidth = 3;
  c.strokeRect(x + 1.5, y + 1.5, l - 3, a - 3);
}

function risco(c: Tela, x: number, y: number, l: number, a: number): void {
  c.strokeStyle = APAGADO;
  c.lineWidth = 3;
  c.beginPath();
  c.moveTo(x, y + a);
  c.lineTo(x + l, y);
  c.stroke();
}

export const alturaDaImagem = (n: number, { colunas, altura }: Plano): number =>
  TOPO + Math.ceil(n / colunas) * (altura + FOLGA) - FOLGA + MARGEM;

/** Desenha uma das imagens (`pagina`, a contar de 0). Os nomes só entram com `comNomes`. */
export function desenhar(c: Tela, q: Quadro, pagina: number, comNomes: boolean, t: TextosDaImagem): void {
  const todos = todosOsNumeros(q);
  const plano = planear(todos.length, comNomes);
  const { colunas, linhas, altura } = plano;
  const porPagina = colunas * linhas;
  const paginas = Math.ceil(todos.length / porPagina);
  const numeros = todos.slice(pagina * porPagina, (pagina + 1) * porPagina);
  c.fillStyle = PAPEL;
  c.fillRect(0, 0, LARGURA, alturaDaImagem(numeros.length, plano));

  const util = LARGURA - 2 * MARGEM;
  c.textBaseline = "middle";
  c.textAlign = "right";
  c.font = `500 26px ${LETRA}`;
  c.fillStyle = SUAVE;
  const canto = paginas > 1 ? `${t.data} · ${pagina + 1}/${paginas}` : t.data;
  c.fillText(canto, LARGURA - MARGEM, 62);
  const larguraDoCanto = c.measureText(canto).width;
  c.textAlign = "left";
  c.fillStyle = TINTA;
  const titulo = q.titulo.trim() || `${q.de}–${q.ate}`;
  letraQueCabe(c, titulo, util - larguraDoCanto - 30, 48, 30);
  for (const linha of emLinhas(c, titulo, util - larguraDoCanto - 30, 1)) c.fillText(linha, MARGEM, 62);

  // a legenda são os totais, com o quadrado de cada estado ao lado
  let x = MARGEM;
  for (const [ocupado, texto] of [
    [false, t.livres],
    [true, t.ocupados],
  ] as const) {
    quadrado(c, x, 108, 54, 40, ocupado);
    if (ocupado) risco(c, x, 108, 54, 40);
    c.fillStyle = TINTA;
    c.font = `700 34px ${LETRA}`;
    c.fillText(texto, x + 68, 130);
    x += 68 + c.measureText(texto).width + 48;
  }

  const l = (util - (colunas - 1) * FOLGA) / colunas;
  const caixa = comNomes ? 84 : l; // com nomes, o número fica à esquerda e o risco é só dele
  letraQueCabe(c, String(q.ate), caixa - 16, comNomes ? 32 : 44, 14); // a mesma letra para todos: a do número mais comprido
  const letraDosNumeros = c.font;
  numeros.forEach((n, i) => {
    const cx = MARGEM + (i % colunas) * (l + FOLGA);
    const cy = TOPO + Math.floor(i / colunas) * (altura + FOLGA);
    const nome = q.ocupados.get(n);
    const ocupado = nome !== undefined;
    quadrado(c, cx, cy, l, altura, ocupado);
    if (ocupado) risco(c, cx, cy, caixa, altura);
    c.fillStyle = ocupado ? APAGADO : TINTA;
    c.textAlign = "center";
    c.font = letraDosNumeros;
    c.fillText(String(n), cx + caixa / 2, cy + altura / 2 + 2);
    c.textAlign = "left";
    if (!comNomes || !nome?.trim()) return;
    c.fillStyle = TINTA;
    c.font = `600 21px ${LETRA}`;
    const partes = emLinhas(c, nome, l - caixa - 14, 2);
    partes.forEach((parte, k) => {
      c.fillText(parte, cx + caixa + 6, cy + altura / 2 + 1 + (k - (partes.length - 1) / 2) * 22);
    });
  });
}

const paraFicheiro = (tela: HTMLCanvasElement, nome: string) =>
  new Promise<File>((resolver, rejeitar) =>
    tela.toBlob(
      (b) => (b ? resolver(new File([b], nome, { type: "image/png" })) : rejeitar(new Error("canvas"))),
      "image/png",
    ),
  );

/** As imagens do quadro em PNG, por ordem. */
export async function fazerImagens(q: Quadro, comNomes: boolean, t: TextosDaImagem): Promise<File[]> {
  const total = todosOsNumeros(q).length;
  const plano = planear(total, comNomes);
  const porPagina = plano.colunas * plano.linhas;
  const paginas = Math.ceil(total / porPagina);
  const ficheiros: File[] = [];
  for (let i = 0; i < paginas; i++) {
    const tela = document.createElement("canvas");
    tela.width = LARGURA;
    tela.height = alturaDaImagem(Math.min(porPagina, total - i * porPagina), plano);
    const c = tela.getContext("2d");
    if (!c) throw new Error("canvas");
    desenhar(c, q, i, comNomes, t);
    ficheiros.push(
      await paraFicheiro(tela, paginas > 1 ? `quadro-de-numeros-${i + 1}.png` : "quadro-de-numeros.png"),
    );
    tela.width = 0; // solta já a memória: no iPhone é pouca
  }
  return ficheiros;
}
