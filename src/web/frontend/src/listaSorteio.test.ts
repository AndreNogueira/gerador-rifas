import { createHash } from "node:crypto";
import { describe, expect, it } from "vitest";
import { ErroLista, MAX_MB, textoDeBytes } from "./csv";
import {
  apurar,
  canonica,
  codificar,
  descodificar,
  emIntervalos,
  fragmentoDaLista,
  impressao,
  legivel,
  lerFragmento,
  lerLista,
  lerProva,
  ligacaoTemLista,
  MAX_LIGACAO,
} from "./listaSorteio";
import casos from "./listaSorteio.casos.json";
import type { Intervalo } from "./sorteador";

const CABECALHO = "Série;Número;Nome;Contacto;Pago";
const seguidos = (de: number, ate: number) => Array.from({ length: ate - de + 1 }, (_, i) => de + i);
/** Números soltos sem padrão, sempre os mesmos. */
const soltos = (max: number, metade = 2) =>
  seguidos(1, max).filter((n) => Math.imul(n, 2654435761) >>> 0 < 2 ** 32 / metade);

describe("ler a lista (#500)", () => {
  // os mesmos casos de tests/test_sorteio_lista.py
  it.each(casos.map((c) => [c.nome, c] as const))("%s", (_nome, c) => {
    const ler = () => lerLista(c.texto, c.cabecalho, c.coluna, c.linhas);
    if (typeof c.esperado === "string") return void expect(ler).toThrow(ErroLista);
    const l = ler();
    const a = apurar(l, c.de, c.ate, c.excluir as Intervalo[]);
    const par = (x: { n: number; exemplos: string[] }) => [x.n, x.exemplos];
    expect({
      colunas: l.colunas.map((x) => [x.titulo, x.exemplo]),
      coluna: l.coluna,
      todas: l.todas,
      opcoes: l.opcoes.map((o) => [o.id, o.valor, o.n]),
      linhas: l.linhas,
      falta: l.falta,
      series: l.series,
      numeros: a.numeros,
      repetidos: par(a.repetidos),
      fora: par(a.fora),
      ilegiveis: par(a.ilegiveis),
      impressao: impressao(a.numeros),
    }).toEqual(c.esperado);
  });

  it("lê UTF-8, UTF-16 e Windows-1252, e recusa o que não é texto ou é grande demais", () => {
    const texto = `${CABECALHO}\r\n;0001;João;;\r\n;0002;;;\r\n`;
    const latin = Uint8Array.from(texto, (c) => c.charCodeAt(0));
    const utf16 = new Uint8Array(
      new Uint16Array([0xfeff, ...Array.from(texto, (c) => c.charCodeAt(0))]).buffer,
    );
    for (const bytes of [new TextEncoder().encode(`\ufeff${texto}`), latin, utf16])
      expect(lerLista(textoDeBytes(bytes), CABECALHO).lidos).toEqual([1]);
    for (const mau of [Uint8Array.of(0x50, 0x4b, 3, 4, 0, 0), new TextEncoder().encode("%PDF-1.7\n")])
      expect(() => textoDeBytes(mau)).toThrow(ErroLista);
    expect(() => textoDeBytes(new Uint8Array(MAX_MB * 1_000_000 + 1).fill(49))).toThrow(ErroLista);
  });

  it("100 000 números soltos leem-se depressa", () => {
    const texto = canonica(soltos(200_000));
    const t0 = performance.now();
    const a = apurar(lerLista(texto, CABECALHO), 1, 200_000, [[13, 13]]);
    expect(a.numeros.length).toBeGreaterThan(90_000);
    expect(performance.now() - t0).toBeLessThan(3000);
  });

  it("a impressão digital é o SHA-256 do ficheiro «só números»", () => {
    expect(canonica([3, 7, 12])).toBe("3\n7\n12\n");
    const esperada = createHash("sha256").update("3\n7\n12\n").digest("hex");
    expect(impressao([3, 7, 12])).toBe(esperada);
    expect(
      legivel(esperada)
        .split(" ")
        .map((g) => g.length),
    ).toEqual(Array(8).fill(8));
  });
});

describe("a lista dentro da ligação", () => {
  const LISTAS: [string, number[]][] = [
    ["um só número", [7]],
    ["o zero", [0]],
    ["um intervalo", seguidos(1, 30_000)],
    ["poucos soltos", [1, 5, 6, 7, 900, 999_999]],
    ["muitos soltos", soltos(5000)],
    ["quase todos", soltos(3000, 1.05)],
    ["longe do princípio", soltos(900).map((n) => n + 800_000)],
  ];

  it.each(LISTAS)("codifica e descodifica sem perder nada: %s", (_nome, numeros) => {
    const texto = codificar(numeros);
    expect(texto).toMatch(/^[ib][\w.-]+$/); // nada que precise de «%» num endereço
    expect(descodificar(texto)).toEqual(numeros);
  });

  it("usa intervalos ou o mapa de bits, o que for menor", () => {
    expect(codificar(seguidos(1, 30_000))).toBe("i2-n5b");
    const muitos = soltos(5000);
    expect(codificar(muitos)[0]).toBe("b");
    expect(codificar(muitos).length).toBeLessThan(850);
    expect(emIntervalos([1, 2, 3, 7])).toEqual([
      [1, 3],
      [7, 7],
    ]);
  });

  const PESQUISA = "?l=x&de=1&ate=5000&n=3&s=codigo";
  const ENDERECO = "https://exemplo.pt/sorteio";
  const provaDe = (numeros: number[]) => ({ quantos: numeros.length, impressao: impressao(numeros) });

  it("a lista vai na ligação se couber; senão vai só o aviso de que há um ficheiro", () => {
    const cabe = soltos(5000);
    const a = fragmentoDaLista(ENDERECO, PESQUISA, cabe);
    expect(a.cabe).toBe(true);
    expect((ENDERECO + PESQUISA + a.fragmento).length).toBeLessThanOrEqual(MAX_LIGACAO);
    expect(lerFragmento(a.fragmento, PESQUISA, provaDe(cabe))).toEqual(cabe);
    const grande = soltos(30_000);
    const b = fragmentoDaLista(ENDERECO, PESQUISA, grande);
    expect(b.cabe).toBe(false);
    expect(b.fragmento).toMatch(/^#lista=f\.[0-9a-f]{8}$/);
    expect(lerFragmento(b.fragmento, PESQUISA, provaDe(grande))).toBe("ficheiro");
  });

  it("uma ligação cortada em qualquer sítio, ou mexida, nunca dá uma lista", () => {
    const numeros = [1, 5, 6, 7, 900];
    const prova = provaDe(numeros);
    const { fragmento } = fragmentoDaLista(ENDERECO, PESQUISA, numeros);
    for (let i = 0; i < fragmento.length; i++) {
      expect(lerFragmento(fragmento.slice(0, i), PESQUISA, prova)).toBeNull();
      const mexido = `${fragmento.slice(0, i)}${fragmento[i] === "1" ? "2" : "1"}${fragmento.slice(i + 1)}`;
      expect(lerFragmento(mexido, PESQUISA, prova)).toBeNull();
    }
    expect(lerFragmento(fragmento, PESQUISA.replace("codigo", "codig"), prova)).toBeNull();
    // outra lista com a conferência refeita: a impressão digital não bate certo
    const outra = fragmentoDaLista(ENDERECO, PESQUISA, [1, 5, 6, 7, 901]).fragmento;
    expect(lerFragmento(outra, PESQUISA, prova)).toBeNull();
    expect(ligacaoTemLista("?de=1&ate=9", "")).toBe(false);
    expect(ligacaoTemLista("?l=", "")).toBe(true);
    expect(ligacaoTemLista("", "#lista=")).toBe(true);
  });

  it("recusa textos que não são listas, sem gastar memória com eles", () => {
    for (const mau of ["", "i", "b", "x1", "i1..2", "i1-zzzzzz", "b1", "b1.!", "i1-lfls"])
      expect(descodificar(mau), mau).toBeNull();
    for (const mau of [null, "", "0-ab", `x-${"a".repeat(64)}`, `5-${"A".repeat(64)}`, `5-${"a".repeat(63)}`])
      expect(lerProva(mau), String(mau)).toBeNull();
    expect(lerProva(`5-${"a".repeat(64)}`)).toEqual({ quantos: 5, impressao: "a".repeat(64) });
  });
});
