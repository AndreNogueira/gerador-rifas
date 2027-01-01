import { describe, expect, it } from "vitest";
import {
  deTexto,
  faltamLugares,
  juntar,
  lerNomes,
  lerNumero,
  levantarTodos,
  MAX_PESSOAS,
  type Mapa,
  mover,
  NOVO,
  paraTexto,
  porMesa,
  sentar,
  tirar,
} from "./mesas";

const com = (nomes: string[], mais: Partial<Mapa> = {}): Mapa => juntar({ ...NOVO, ...mais }, nomes).mapa;
const nomesPorMesa = (m: Mapa) => porMesa(m).map((g) => g.map((p) => p.nome));

describe("o mapa de mesas (#518)", () => {
  it("lê um nome por linha, sem vazias nem invisíveis; nomes iguais são pessoas diferentes", () => {
    expect(lerNomes("  Ana \r\n\n\tRui   Silva\n\u200e\nAna")).toEqual(["Ana", "Rui Silva", "Ana"]);
    expect(com(["Ana", "Ana"]).pessoas.map((p) => p.id)).toEqual([1, 2]);
  });

  it("não passa do limite de pessoas e diz quantas ficaram de fora", () => {
    const r = juntar(
      NOVO,
      Array.from({ length: MAX_PESSOAS + 3 }, (_, i) => `P${i}`),
    );
    expect([r.mapa.pessoas.length, r.fora]).toEqual([MAX_PESSOAS, 3]);
    expect(juntar(r.mapa, ["Mais"])).toEqual({ mapa: r.mapa, fora: 1 });
  });

  it("senta quem falta pela ordem da lista, sem mexer em quem já tem mesa", () => {
    const m = mover(com(["A", "B", "C", "D", "E"], { mesas: 2, lugares: 2 }), 5, 1);
    const s = sentar(m);
    expect(nomesPorMesa(s)).toEqual([["D"], ["A", "E"], ["B", "C"]]);
    expect(sentar(s)).toBe(s); // cheio: nada muda
    expect(nomesPorMesa(levantarTodos(s))[0]).toHaveLength(5);
  });

  it("avisa dos lugares que faltam", () => {
    expect(faltamLugares(com(["A", "B", "C"], { mesas: 1, lugares: 2 }))).toBe(1);
    expect(faltamLugares(com(["A"], { mesas: 1, lugares: 2 }))).toBe(0);
  });

  it("baixar as mesas não perde quem lá estava", () => {
    const m = mover(com(["A"]), 1, 5);
    expect(nomesPorMesa({ ...m, mesas: 2 })[0]).toEqual(["A"]);
    expect(nomesPorMesa({ ...m, mesas: 5 })[5]).toEqual(["A"]);
  });

  it("mover para uma mesa que não há ou para onde já está não muda nada", () => {
    const m = com(["A"]);
    expect(mover(m, 1, 99)).toBe(m);
    expect(mover(m, 1, 0)).toBe(m);
    expect(mover(m, 7, 1)).toBe(m);
    expect(tirar(m, 1).pessoas).toEqual([]);
  });

  it("guarda e volta a ler; o estragado não se lê pela metade", () => {
    const m = { ...mover(com(["Ana", "Rui"]), 2, 3), titulo: "Jantar" };
    expect(deTexto(paraTexto(m))).toEqual(m);
    for (const mau of [
      "lixo",
      "null",
      "{}",
      paraTexto(m).replace('["Rui",3]', '["Rui",-1]'),
      paraTexto(m).replace('"lugares":8', '"lugares":0'),
      paraTexto(m).replace('["Ana",0]', "7"),
    ])
      expect(() => deTexto(mau)).toThrow();
  });

  it("os campos de número só aceitam inteiros dentro do limite", () => {
    expect(["1", " 8 ", "80"].map((x) => lerNumero(x, 80))).toEqual([1, 8, 80]);
    expect(["", "0", "81", "1.5", "-1", "1e2"].map((x) => lerNumero(x, 80))).toEqual(Array(6).fill(null));
  });
});
