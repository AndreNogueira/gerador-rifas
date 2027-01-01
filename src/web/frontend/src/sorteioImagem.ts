// A imagem do resultado de um sorteio (#511), para as redes sociais: quadrada ou vertical, desenhada no browser. As cores são fixas, claras,
// seja qual for o tema do site. Nomes de compradores nunca entram; o prémio só se a pessoa o escolher.
import { emLinhas, LETRA, letraQueCabe, paraFicheiro, type Tela } from "./imagemCanvas";

export const FORMATOS = { quadrado: [1080, 1080], vertical: [1080, 1920] } as const;
export type Formato = keyof typeof FORMATOS;

const MARGEM = 60;
const [PAPEL, TINTA, SUAVE, CAIXA] = ["#ffffff", "#17112e", "#4d4766", "#efecf7"];

/** Os textos já traduzidos; os vazios não se desenham. */
export interface Textos {
  titulo: string;
  premio: string;
  resultado: string;
  /** com lista: quantos números entraram e a impressão digital abreviada */
  lista: string[];
  data: string;
  verificar: string;
}

/** Quantas colunas (e o tamanho da letra) fazem os números sair o maior possível numa área de `largura` × `altura`. */
export function arrumar(quantos: number, algarismos: number, largura: number, altura: number) {
  let melhor = { colunas: 1, letra: 0 };
  for (let colunas = 1; colunas <= Math.min(quantos, 12); colunas++) {
    const linhas = Math.ceil(quantos / colunas);
    const letra = Math.floor(
      Math.min((altura / linhas) * 0.62, largura / colunas / (algarismos * 0.62 + 0.5), 420),
    );
    if (letra > melhor.letra) melhor = { colunas, letra };
  }
  return melhor;
}

/** As linhas de um texto centrado a partir de `y`; devolve o `y` a seguir. */
function bloco(
  c: Tela,
  texto: string,
  y: number,
  peso: number,
  tamanho: number,
  max: number,
  cor: string,
): number {
  if (!texto) return y;
  const [largura] = FORMATOS.quadrado;
  c.font = `${peso} ${tamanho}px ${LETRA}`;
  c.fillStyle = cor;
  for (const linha of emLinhas(c, texto, largura - 2 * MARGEM, max)) {
    c.fillText(linha, largura / 2, y + tamanho * 0.65);
    y += Math.round(tamanho * 1.3);
  }
  return y;
}

export function desenharSorteio(c: Tela, numeros: readonly number[], formato: Formato, t: Textos): void {
  const [largura, altura] = FORMATOS[formato];
  const util = largura - 2 * MARGEM;
  c.fillStyle = PAPEL;
  c.fillRect(0, 0, largura, altura);
  c.textAlign = "center";
  c.textBaseline = "middle";

  // em cima: título, prémio e o que são os números
  let y = bloco(c, t.titulo, MARGEM, 700, 62, 2, TINTA);
  if (t.premio) y = bloco(c, t.premio, y + 12, 600, 42, 2, TINTA);
  y = bloco(c, t.resultado, y + 16, 500, 30, 2, SUAVE);

  // em baixo, de baixo para cima: onde confirmar, a data e a lista
  let fundo = altura - MARGEM - 20;
  c.fillStyle = TINTA;
  letraQueCabe(c, t.verificar, util, 34, 18);
  c.fillText(t.verificar, largura / 2, fundo);
  c.fillStyle = SUAVE;
  for (const linha of [t.data, ...[...t.lista].reverse()]) {
    fundo -= 46;
    letraQueCabe(c, linha, util, 28, 16);
    c.fillText(linha, largura / 2, fundo);
  }

  // no meio, os números pela ordem em que saíram, da esquerda para a direita e de cima para baixo
  const topo = y + 30;
  const espaco = fundo - 60 - topo;
  const algarismos = Math.max(...numeros.map((n) => String(n).length));
  const { colunas, letra } = arrumar(numeros.length, algarismos, util, espaco);
  const linhas = Math.ceil(numeros.length / colunas);
  const l = util / colunas;
  const a = Math.min(espaco / linhas, letra * 2);
  const inicio = topo + (espaco - a * linhas) / 2;
  const folga = Math.min(8, a * 0.08);
  numeros.forEach((n, i) => {
    const linha = Math.floor(i / colunas);
    const naLinha = Math.min(colunas, numeros.length - linha * colunas); // a última linha fica ao centro
    const x = MARGEM + (util - naLinha * l) / 2 + (i % colunas) * l;
    const cy = inicio + linha * a;
    c.fillStyle = CAIXA;
    c.fillRect(x + folga / 2, cy + folga / 2, l - folga, a - folga);
    c.fillStyle = TINTA;
    letraQueCabe(c, String(n), l - folga - 8, letra, 14);
    c.fillText(String(n), x + l / 2, cy + a / 2 + letra * 0.04);
  });
}

export async function fazerImagem(
  numeros: readonly number[],
  formato: Formato,
  textos: Textos,
): Promise<File> {
  const tela = document.createElement("canvas");
  [tela.width, tela.height] = FORMATOS[formato];
  const c = tela.getContext("2d");
  if (!c) throw new Error("canvas");
  desenharSorteio(c, numeros, formato, textos);
  const ficheiro = await paraFicheiro(tela, `sorteio-${formato}.png`);
  tela.width = 0; // solta já a memória: no iPhone é pouca
  return ficheiro;
}
