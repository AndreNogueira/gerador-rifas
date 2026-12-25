import { describe, expect, test } from "vitest";
import { reconciliar } from "./reconciliacao";
import {
  calcular,
  camposIlegiveis,
  centavos,
  inteiroPositivo,
  lerDinheiro,
  lerInteiro,
  lerPreco,
  MOEDAS,
  moedaPadrao,
} from "./rentabilidade";

const campos = (p: Partial<Parameters<typeof calcular>[0]> = {}) => ({
  custoPremios: "100",
  outrosCustos: "50",
  precoBilhete: "2",
  nBilhetes: "100",
  percentagem: "100",
  ...p,
});

describe("calculadora", () => {
  test("lucro e ponto de equilíbrio com números simples", () => {
    const r = calcular(campos());
    expect(r.custosTotais).toBe(15000); // 150,00€
    expect(r.receitaTotal).toBe(20000); // 200,00€
    expect(r.lucroTotal).toBe(5000);
    expect(r.equilibrio).toBe(75); // 150/2 = 75 bilhetes
    expect(r.prejuizo).toBe(false);
  });

  test("vírgula decimal e prejuízo mesmo vendendo tudo", () => {
    const r = calcular(campos({ custoPremios: "200,5", precoBilhete: "1", nBilhetes: "100" }));
    expect(r.custosTotais).toBe(20050 + 5000);
    expect(r.lucroTotal).toBeLessThan(0);
    expect(r.prejuizo).toBe(true);
  });

  test("sem preço não há ponto de equilíbrio", () => {
    expect(calcular(campos({ precoBilhete: "0" })).equilibrio).toBeNull();
  });

  test("percentagem vendida é usada e fica entre 0 e 100", () => {
    const r = calcular(campos({ percentagem: "50" }));
    expect(r.receitaPercentagem).toBe(10000);
    expect(calcular(campos({ percentagem: "150" })).receitaPercentagem).toBe(20000);
  });

  test("entradas inválidas ou negativas contam como zero", () => {
    const r = calcular(campos({ custoPremios: "abc", nBilhetes: "-5" }));
    expect(r.custosTotais).toBe(5000);
    expect(r.receitaTotal).toBe(0);
  });

  test("moeda por omissão segue a língua", () => {
    expect(moedaPadrao("pt")).toBe("EUR");
    expect(moedaPadrao("pt-br")).toBe("BRL");
    expect(moedaPadrao("ja")).toBe("JPY");
    expect(moedaPadrao("zz")).toBe("EUR");
  });
});

describe("leitura do que se escreve (#329)", () => {
  test.each([
    ["1500", "1", "2000"],
    ["1.500", "1", "2.000"],
    ["1.500,00", "1", "2000"],
    ["1 500", "1", "2 000"],
    ["1500 €", "1 €", "2000"],
  ])("a mesma rifa escrita de outra forma: %s / %s / %s", (custoPremios, precoBilhete, nBilhetes) => {
    const c = campos({ custoPremios, outrosCustos: "", precoBilhete, nBilhetes });
    expect(camposIlegiveis(c, "pt")).toEqual([]);
    const r = calcular(c, "pt");
    expect([r.receitaTotal, r.lucroTotal]).toEqual([200_000, 50_000]);
  });

  test.each([
    ["1.000", "pt", 100_000],
    ["1.000,50", "pt", 100_050],
    ["1 000", "pt", 100_000],
    ["1\u00a0000,50\u00a0€", "fr", 100_050],
    ["2 €", "pt", 200],
    ["€2.50", "en", 250],
    ["R$ 1.500,00", "pt-br", 150_000],
    ["1,000", "en", 100_000],
    ["1,000.5", "en", 100_050],
    ["1.500", "en", 150],
    ["1,500", "de", 150],
    ["1.500", "de", 150_000],
    ["1'500.00", "de", 150_000],
    ["1,00,000", "hi", 10_000_000],
    ["1.234.567", "pt", 123_456_700],
    ["1,5", "pt", 150],
    ["1.50", "pt", 150],
    ["1,5", "en", 150],
    ["0.500", "pt", 50],
    [",5", "pt", 50],
    ["12.", "en", 1200],
    // os mesmos casos de `tests/test_moeda.py`
    ["1,00,000.50", "hi", 10_000_050],
    ["0,500", "en", 50],
    [".500", "pt", 50],
    ["2 euros", "pt", 200],
    ["2euros", "pt", 200],
    ["US$ 5", "en", 500],
    ["5 Ft", "hu", 500],
    ["1500Kč", "cs", 150_000],
    ["2 zl", "pl", 200],
    ["5 eur", "pt", 500],
    ["1500円", "ja", 150_000],
    ["50.000đ", "vi", 5_000_000],
    ["50.000 VNĐ", "vi", 5_000_000],
    ["50.000₫", "vi", 5_000_000],
    ["5грн", "uk", 500],
    ["5 грн.", "uk", 500],
    ["150руб.", "ru", 15_000],
    ["150 р.", "ru", 15_000],
    ["1 500,50руб", "ru", 150_050],
    ["15kc", "cs", 1_500],
    ["15 Kč.", "cs", 1_500],
    ["50TL", "tr", 5_000],
    ["5zł", "pl", 500],
    ["2,50ευρώ", "el", 250],
    ["5kr.", "sv", 500],
    ["kr. 5", "sv", 500],
    ["Rs.500", "hi", 50_000],
    ["500रु", "hi", 50_000],
    ["Rp.50.000", "id", 5_000_000],
    ["S/.5", "es", 500],
    ["Fr. 5", "de", 500],
    ["EUR .50", "en", 50],
    ["EUR.50", "en", 50],
    ["", "pt", 0],
  ])("%s em %s são %d cêntimos", (texto, lingua, centimos) => {
    expect(lerDinheiro(texto, lingua)).toBe(centimos);
  });

  test("o que o site mostra pode ser escrito de volta, em todas as línguas e moedas", () => {
    const linguas = "pt pt-br en es fr de it nl pl sv cs ro el ru tr zh ja ko hi ca uk id vi".split(" ");
    for (const lingua of linguas)
      for (const currency of MOEDAS) {
        const nf = new Intl.NumberFormat(lingua, { style: "currency", currency });
        const casas = nf.resolvedOptions().maximumFractionDigits ?? 2;
        const esperado = casas === 0 ? 123_456_700 : 123_456_750;
        const escrito = nf.format(esperado / 100);
        expect(lerDinheiro(escrito, lingua), `${lingua} ${currency} «${escrito}»`).toBe(esperado);
      }
  });

  test.each([
    ...["abc", "-5", "2 ou 3", "1.5.0", "1,2,3", "2 5", "1500.000", "1.000,5,0", "€", "1e3", "."],
    ...["2abc", "abc2", "2x1", "2x", "0.500.000", "1.50.000,5", "5 %", "2²"],
  ])("«%s» não se percebe (nem se adivinha)", (texto) => {
    expect(lerDinheiro(texto, "pt")).toBeNull();
    expect(centavos(texto, "pt")).toBe(0);
  });

  test("o teto do preço é o de `core/moeda.py`: 9 999 999,99 passa, dez milhões não (#461)", () => {
    expect(lerPreco("9999999,99", "pt")).toBe(999_999_999);
    expect(lerPreco("10000000", "pt")).toBeNull();
    const c = { outrosCustos: "", nBilhetes: "100", percentagem: "" };
    // os custos não têm esse teto: 25 milhões de dongs são menos de mil euros
    expect(camposIlegiveis({ ...c, custoPremios: "25.000.000đ", precoBilhete: "50.000đ" }, "vi")).toEqual([]);
    expect(camposIlegiveis({ ...c, custoPremios: "", precoBilhete: "10000000" }, "pt")).toEqual([
      "precoBilhete",
    ]);
  });

  test("quantidades: qualquer separador de milhares sai; decimais não são quantidades", () => {
    for (const v of ["2000", "2.000", "2,000", "2 000", "2\u202f000", "2'000"])
      expect(lerInteiro(v)).toBe(2000);
    for (const v of ["2,5", "2.5", "abc", "-3", "2 €"]) expect(lerInteiro(v)).toBeNull();
    expect(inteiroPositivo("abc")).toBe(0);
  });

  test("a percentagem aceita o sinal e, vazia, são 100 (o que o rótulo diz)", () => {
    expect(calcular(campos({ percentagem: "50 %" })).receitaPercentagem).toBe(10_000);
    expect(calcular(campos({ percentagem: "" })).receitaPercentagem).toBe(20_000);
    expect(camposIlegiveis(campos({ percentagem: "metade", custoPremios: "x" }))).toEqual([
      "custoPremios",
      "percentagem",
    ]);
  });

  test("acerto de contas: 625 bilhetes a 2 € e entregues «1.250» batem certo", () => {
    const r = reconciliar(centavos("2", "pt"), inteiroPositivo("625"), centavos("1.250", "pt"));
    expect(r.diferenca).toBe(0);
  });
});
