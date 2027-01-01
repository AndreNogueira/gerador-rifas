import { describe, expect, it } from "vitest";
import { ALTURA, desenharComprovativo, LARGURA, type Textos } from "./comprovativoImagem";
import type { Tela } from "./imagemCanvas";

const TEXTOS: Textos = {
  cabecalho: "Comprovativo do bilhete",
  rifa: "Rifa de Natal",
  rotuloNumero: "Número do bilhete",
  sorteio: "Sorteio",
  quando: "sábado às 20h",
  aviso: "Este comprovativo não substitui o bilhete em papel.",
};

/** Uma tela que só aponta o que se escreveu; cada letra mede metade do tamanho. */
function tela() {
  const escrito: { texto: string; y: number }[] = [];
  const c = {
    font: "",
    fillRect: () => {},
    strokeRect: () => {},
    fillText: (texto: string, _x: number, y: number) => escrito.push({ texto, y }),
    measureText: (s: string) => ({ width: s.length * Number(/(\d+)px/.exec(c.font)?.[1]) * 0.5 }),
  };
  return { c: c as unknown as Tela, escrito };
}

describe("a imagem do comprovativo (#508)", () => {
  it("leva a rifa, o número, o sorteio e o aviso, e nada mais", () => {
    const { c, escrito } = tela();
    desenharComprovativo(c, "0047", TEXTOS);
    expect(escrito.map((e) => e.texto).join(" ")).toBe(
      "Comprovativo do bilhete Rifa de Natal Número do bilhete 0047 Sorteio sábado às 20h " +
        "Este comprovativo não substitui o bilhete em papel.",
    );
  });

  it("com os textos mais compridos, o aviso sai inteiro e nada passa do fundo", () => {
    const { c, escrito } = tela();
    const aviso = "palavra ".repeat(20).trim();
    desenharComprovativo(c, "A".repeat(20), {
      ...TEXTOS,
      rifa: "uma rifa muito comprida ".repeat(4),
      quando: "no próximo sábado ".repeat(6),
      aviso,
    });
    const escritas = escrito.map((e) => e.texto);
    expect(escritas.join(" ")).toContain("A".repeat(20));
    expect(escritas.slice(-4).join(" ").endsWith("palavra")).toBe(true);
    expect(escritas.join(" ")).toContain(aviso);
    expect(Math.max(...escrito.map((e) => e.y))).toBeLessThan(ALTURA - 30);
    expect(LARGURA).toBe(1080);
  });

  it("sem nome de rifa, não desenha essa linha", () => {
    const { c, escrito } = tela();
    desenharComprovativo(c, "7", { ...TEXTOS, rifa: "" });
    expect(escrito.map((e) => e.texto)).not.toContain("");
  });
});
