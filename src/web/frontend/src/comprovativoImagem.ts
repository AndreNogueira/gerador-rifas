// A imagem do comprovativo de um bilhete (#508), para enviar ao comprador: o nome da rifa, o número e a data do sorteio, desenhados no browser.
// Nunca leva o nome do comprador, preço nem «pago», e diz sempre que não substitui o bilhete em papel. As cores são fixas, claras, seja qual
// for o tema do site; as letras são grandes (1080 px de largura) para se ler no telemóvel.
import { emLinhas, LETRA, letraQueCabe, paraFicheiro, type Tela } from "./imagemCanvas";

export const LARGURA = 1080;
export const ALTURA = 1350;
const MARGEM = 60;
const [PAPEL, TINTA, SUAVE, CAIXA] = ["#ffffff", "#17112e", "#4d4766", "#efecf7"];

/** Os textos já traduzidos (e o que a pessoa escreveu); os vazios não se desenham. */
export interface Textos {
  cabecalho: string;
  rifa: string;
  rotuloNumero: string;
  sorteio: string;
  quando: string;
  aviso: string;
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
  if (!texto.trim()) return y;
  c.font = `${peso} ${tamanho}px ${LETRA}`;
  c.fillStyle = cor;
  for (const linha of emLinhas(c, texto, LARGURA - 2 * MARGEM, max)) {
    c.fillText(linha, LARGURA / 2, y + tamanho * 0.65);
    y += Math.round(tamanho * 1.3);
  }
  return y;
}

export function desenharComprovativo(c: Tela, numero: string, t: Textos): void {
  const util = LARGURA - 2 * MARGEM;
  c.fillStyle = PAPEL;
  c.fillRect(0, 0, LARGURA, ALTURA);
  c.strokeStyle = TINTA;
  c.lineWidth = 6;
  c.strokeRect(21, 21, LARGURA - 42, ALTURA - 42);
  c.textAlign = "center";
  c.textBaseline = "middle";

  let y = bloco(c, t.cabecalho, MARGEM + 20, 600, 46, 1, SUAVE);
  bloco(c, t.rifa, y + 20, 700, 68, 3, TINTA);

  // o número ao meio, sempre no mesmo sítio, seja qual for o comprimento do resto
  c.fillStyle = CAIXA;
  c.fillRect(MARGEM, 470, util, 330);
  bloco(c, t.rotuloNumero, 495, 500, 44, 1, SUAVE);
  c.fillStyle = TINTA;
  letraQueCabe(c, numero, util - 60, 200, 60);
  c.fillText(numero, LARGURA / 2, 680);

  y = bloco(c, t.sorteio, 825, 500, 40, 1, SUAVE);
  bloco(c, t.quando, y, 700, 50, 3, TINTA);

  // o aviso fica no fundo: cabe em quatro linhas mesmo na língua mais comprida
  c.fillStyle = TINTA;
  c.fillRect(MARGEM, 1100, util, 4);
  bloco(c, t.aviso, 1125, 600, 38, 4, TINTA);
}

/** O comprovativo em PNG. */
export async function fazerComprovativo(numero: string, t: Textos): Promise<File> {
  const tela = document.createElement("canvas");
  tela.width = LARGURA;
  tela.height = ALTURA;
  const c = tela.getContext("2d");
  if (!c) throw new Error("canvas");
  desenharComprovativo(c, numero, t);
  const ficheiro = await paraFicheiro(tela, "comprovativo-do-bilhete.png");
  tela.width = 0; // solta já a memória: no iPhone é pouca
  return ficheiro;
}
