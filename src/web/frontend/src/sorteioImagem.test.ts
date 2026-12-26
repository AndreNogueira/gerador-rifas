import { describe, expect, it } from "vitest";
import type { Tela } from "./imagemCanvas";
import { arrumar, desenharSorteio, FORMATOS, type Formato, type Textos } from "./sorteioImagem";

/** Uma tela que mede 0,6 × o tamanho da letra por caráter e guarda o que se escreveu, onde e com que tamanho. */
function tela() {
  const escrito: { texto: string; x: number; y: number; tamanho: number; largura: number }[] = [];
  const c = {
    font: "",
    fillStyle: "",
    strokeStyle: "",
    lineWidth: 1,
    textAlign: "left",
    textBaseline: "alphabetic",
    tamanho() {
      return Number(/(\d+)px/.exec(this.font)?.[1]);
    },
    measureText(t: string) {
      return { width: [...t].length * 0.6 * this.tamanho() };
    },
    fillText(texto: string, x: number, y: number) {
      escrito.push({ texto, x, y, tamanho: this.tamanho(), largura: this.measureText(texto).width });
    },
    fillRect() {},
  };
  return { c: c as unknown as Tela, escrito };
}

const textos: Textos = {
  titulo: "Rifa de Natal da turma do 4.º ano da Escola Básica da Ribeira",
  premio: "Prémio: cabaz",
  resultado: "Números sorteados, pela ordem em que saíram",
  lista: ["42 números entram", "Impressão digital da lista: 0123abcd 4567ef89…"],
  data: "26 de dezembro de 2026 às 18:00",
  verificar: "Confirme em gerador.example/sorteio",
};

describe("imagem do sorteio (#511)", () => {
  for (const formato of Object.keys(FORMATOS) as Formato[])
    for (const quantos of [1, 3, 20, 100])
      it(`${formato}: ${quantos} números cabem, pela ordem, sem se sobrepor e legíveis`, () => {
        const [largura, altura] = FORMATOS[formato];
        const numeros = Array.from({ length: quantos }, (_, i) => 1_000_000 - i * 7);
        const { c, escrito } = tela();
        desenharSorteio(c, numeros, formato, textos);
        const nos = escrito.filter((e) => /^\d+$/.test(e.texto));
        expect(nos.map((e) => Number(e.texto))).toEqual(numeros);
        for (const e of escrito) {
          expect(e.x - e.largura / 2).toBeGreaterThanOrEqual(0);
          expect(e.x + e.largura / 2).toBeLessThanOrEqual(largura);
          expect(e.y).toBeGreaterThan(0);
          expect(e.y).toBeLessThan(altura);
          expect(e.tamanho).toBeGreaterThanOrEqual(20); // numa imagem de 1080 px de largura
        }
        for (const [i, a] of nos.entries())
          for (const b of nos.slice(i + 1))
            expect(
              Math.abs(a.x - b.x) >= (a.largura + b.largura) / 2 || Math.abs(a.y - b.y) >= a.tamanho,
            ).toBe(true);
        const linhas = escrito.map((e) => e.texto).join(" ");
        expect(linhas).toContain(textos.data);
        expect(linhas).toContain(textos.verificar);
        expect(linhas).toContain(textos.lista[1]);
      });

  it("um só número sai enorme", () => {
    expect(arrumar(1, 3, 960, 600).letra).toBeGreaterThan(300);
  });
});
