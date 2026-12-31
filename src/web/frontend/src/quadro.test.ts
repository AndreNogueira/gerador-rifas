import { describe, expect, it } from "vitest";
import { apurar, lerLista } from "./listaSorteio";
import {
  comIntervalo,
  comNumero,
  deTexto,
  ErroQuadro,
  MAX_FICHEIRO_MB,
  MAX_NOME,
  MAX_QUADRO,
  NOVO,
  paraCsv,
  paraTexto,
  type Quadro,
} from "./quadro";
import { ALTURA_MAX, alturaDaImagem, desenhar, planear } from "./quadroImagem";

const CABECALHO = "Série;Número;Nome;Contacto;Pago";
const quadro = (ocupados: [number, string][], mais: Partial<Quadro> = {}): Quadro => ({
  ...NOVO,
  ...mais,
  ocupados: new Map(ocupados),
});

describe("o ficheiro do quadro (#502)", () => {
  it("o que se guarda volta igual, com nomes de qualquer língua", () => {
    const q = quadro(
      [
        [12, "अनीता 👩‍👩‍👧"],
        [3, "José «Zé» <b>&\"'"],
        [5, ""],
      ],
      { titulo: "Rifa da turma", de: 0, ate: 99 },
    );
    expect(deTexto(paraTexto(q))).toEqual(q);
    expect(deTexto(`\ufeff${paraTexto(q)}`)).toEqual(q); // um editor de texto juntou o BOM
  });

  it("um quadro cheio, com os nomes no máximo, cabe no limite do ficheiro", () => {
    const cheio = quadro(
      Array.from({ length: MAX_QUADRO }, (_, i) => [i + 1, "👩".repeat(MAX_NOME)]),
      { ate: MAX_QUADRO },
    );
    const texto = paraTexto(cheio);
    expect(new Blob([texto]).size).toBeLessThan(MAX_FICHEIRO_MB * 1_000_000);
    expect(deTexto(texto)).toEqual(cheio);
  });

  const bom = JSON.parse(paraTexto(quadro([[3, "Ana"]])));
  it.each([
    ["não é JSON", "{"],
    ["vazio", ""],
    ["null", "null"],
    ["uma lista", "[]"],
    ["outro formato", { ...bom, formato: "outro" }],
    ["uma versão mais nova", { ...bom, versao: 2 }],
    ["intervalo ao contrário", { ...bom, de: 100, ate: 1 }],
    ["intervalo em texto", { ...bom, ate: "100" }],
    ["números a mais", { ...bom, ate: MAX_QUADRO + 1 }],
    ["negativos", { ...bom, de: -1 }],
    ["título que não é texto", { ...bom, titulo: { a: 1 } }],
    ["título comprido", { ...bom, titulo: "x".repeat(61) }],
    ["sem ocupados", { ...bom, ocupados: undefined }],
    ["ocupados que não são lista", { ...bom, ocupados: { 3: "Ana" } }],
    ["número fora do intervalo", { ...bom, ocupados: [[101, "Ana"]] }],
    ["número com vírgula", { ...bom, ocupados: [[1.5, "Ana"]] }],
    [
      "repetido",
      {
        ...bom,
        ocupados: [
          [3, "Ana"],
          [3, "Rui"],
        ],
      },
    ],
    ["nome que não é texto", { ...bom, ocupados: [[3, 7]] }],
    ["nome comprido", { ...bom, ocupados: [[3, "x".repeat(MAX_NOME + 1)]] }],
    ["par incompleto", { ...bom, ocupados: [[3]] }],
  ])("recusa o ficheiro inteiro: %s", (_, conteudo) => {
    const texto = typeof conteudo === "string" ? conteudo : JSON.stringify(conteudo);
    expect(() => deTexto(texto)).toThrow(ErroQuadro);
  });

  it("um nome é uma linha de texto: saem as quebras e os carateres que trocam a ordem no ecrã", () => {
    const q = deTexto(JSON.stringify({ ...bom, ocupados: [[3, "Ana\n\u202eRui"]] }));
    expect(q.ocupados.get(3)).toBe("Ana Rui");
  });

  it("encurtar o intervalo tira só o que fica de fora, e um número de fora não entra", () => {
    const q = quadro([
      [3, "Ana"],
      [90, "Rui"],
    ]);
    expect([...comIntervalo(q, 1, 50).ocupados]).toEqual([[3, "Ana"]]);
    expect(comNumero(q, 101, "Eva")).toBe(q);
  });
});

describe("a lista em CSV", () => {
  it("nenhum nome é uma fórmula nem estraga as colunas", () => {
    const csv = paraCsv(
      quadro(
        [
          [1, '=HYPERLINK("x";"y")'],
          [2, " +351"],
          [3, "@a"],
          [4, "Silva; Ana"],
        ],
        { ate: 5 },
      ),
      CABECALHO,
      "Ocupado",
    );
    expect(csv.split("\r\n")).toEqual([
      `\ufeff${CABECALHO}`,
      `;1;"'=HYPERLINK(""x"";""y"")";;`,
      ";2;'+351;;",
      ";3;'@a;;",
      ';4;"Silva; Ana";;',
      ";5;;;",
      "",
    ]);
  });

  it("aberta no sorteio, entram exatamente os ocupados, mesmo os sem nome", () => {
    const csv = paraCsv(
      quadro([
        [3, "Ana"],
        [7, ""],
        [50, "Rui"],
      ]),
      CABECALHO,
      "Ocupado",
    );
    const leitura = lerLista(csv, CABECALHO);
    expect(leitura.falta).toBe("");
    expect(apurar(leitura, 1, 100, []).numeros).toEqual([3, 7, 50]);
  });
});

describe("a imagem para partilhar", () => {
  /** Um canvas de faz de conta que só aponta o que se escreve; cada carater mede 0,6 da letra. */
  function escrito(q: Quadro, pagina: number, comNomes: boolean): string[] {
    const textos: string[] = [];
    const nada = () => {};
    const c = {
      font: "",
      fillRect: nada,
      strokeRect: nada,
      beginPath: nada,
      moveTo: nada,
      lineTo: nada,
      stroke: nada,
      fillText: (t: string) => textos.push(t),
      measureText: (t: string) => ({ width: t.length * 0.6 * Number(/(\d+)px/.exec(c.font)?.[1]) }),
    };
    desenhar(c as unknown as CanvasRenderingContext2D, q, pagina, comNomes, {
      livres: "Livres: 98",
      ocupados: "Ocupados: 2",
      data: "26/12/2026",
    });
    return textos;
  }
  const q = quadro(
    [
      [3, "Zulmira"],
      [7, ""],
    ],
    { titulo: "Rifa" },
  );

  it("por omissão mostra os números e os totais, nunca um nome", () => {
    const textos = escrito(q, 0, false);
    expect(textos).toEqual([
      "26/12/2026",
      "Rifa",
      "Livres: 98",
      "Ocupados: 2",
      ...Array.from({ length: 100 }, (_, i) => String(i + 1)),
    ]);
  });

  it("com a escolha expressa, mostra-os", () => {
    expect(escrito(q, 0, true)).toContain("Zulmira");
  });

  it.each([
    [1, false, 1],
    [100, false, 1],
    [500, false, 3],
    [1000, false, 5],
    [100, true, 2],
    [750, true, 10],
    [1000, true, 10],
  ])("%i números (nomes: %s) saem em %i imagens que o WhatsApp não encolhe", (n, comNomes, imagens) => {
    const plano = planear(n, comNomes);
    const porImagem = plano.colunas * plano.linhas;
    expect(Math.ceil(n / porImagem)).toBe(imagens);
    expect(alturaDaImagem(Math.min(n, porImagem), plano)).toBeLessThanOrEqual(ALTURA_MAX);
    const todos = quadro([], { ate: n });
    const vistos = Array.from({ length: imagens }, (_, i) => escrito(todos, i, comNomes)).flat();
    for (const k of [1, n]) expect(vistos).toContain(String(k));
  });
});
