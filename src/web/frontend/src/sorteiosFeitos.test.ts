import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import {
  apagarFeito,
  apagarFeitos,
  CHAVE,
  juntarFeito,
  lerFeitos,
  MAX_FEITOS,
  mudarTitulo,
  type SorteioFeito,
} from "./sorteiosFeitos";

const feito = (i: number, titulo = ""): SorteioFeito => ({
  data: 1_700_000_000_000 + i,
  titulo,
  numeros: [i],
  ligacao: `?de=1&ate=100&n=1&s=${i}`,
});

beforeEach(() => localStorage.clear());
afterEach(() => vi.restoreAllMocks());

describe("sorteios feitos neste aparelho (#511)", () => {
  it("guarda os últimos 20, o mais recente à frente", () => {
    for (let i = 0; i < 25; i++) juntarFeito(feito(i));
    const lista = lerFeitos();
    expect(lista).toHaveLength(MAX_FEITOS);
    expect(lista[0]?.numeros).toEqual([24]);
    expect(lista.at(-1)?.numeros).toEqual([5]);
  });

  it("o mesmo sorteio não se repete e fica com a data de quando se fez; o título pode mudar", () => {
    juntarFeito(feito(1, "Natal"));
    juntarFeito(feito(2));
    juntarFeito({ ...feito(1), data: 9 });
    expect(lerFeitos().map((s) => [s.numeros[0], s.data, s.titulo])).toEqual([
      [2, feito(2).data, ""],
      [1, feito(1).data, "Natal"],
    ]);
    mudarTitulo(feito(2).ligacao, "Festa");
    expect(lerFeitos()[0]?.titulo).toBe("Festa");
  });

  it("apaga um e apaga todos; mudar o título de um apagado não o volta a juntar", () => {
    juntarFeito(feito(1));
    juntarFeito(feito(2));
    expect(apagarFeito(feito(2).ligacao).map((s) => s.numeros[0])).toEqual([1]);
    expect(mudarTitulo(feito(2).ligacao, "x")).toHaveLength(1);
    expect(apagarFeitos()).toEqual([]);
    expect(lerFeitos()).toEqual([]);
  });

  it("um armazenamento estragado não parte nada, e de fora nunca vem um endereço", () => {
    for (const mau of ["{", '"texto"', "{}", "[null, 3]"]) {
      localStorage.setItem(CHAVE, mau);
      expect(lerFeitos()).toEqual([]);
    }
    const maus = [
      { ...feito(1), ligacao: "javascript:alert(1)" },
      { ...feito(2), numeros: ["2"] },
      { ...feito(3), data: "ontem" },
      { ...feito(4), numeros: [] },
    ];
    localStorage.setItem(CHAVE, JSON.stringify([...maus, feito(5)]));
    expect(lerFeitos()).toEqual([feito(5)]);
  });

  it("cheio, larga os mais antigos; bloqueado, fica em silêncio", () => {
    for (let i = 0; i < 4; i++) juntarFeito(feito(i));
    const original = Storage.prototype.setItem;
    vi.spyOn(Storage.prototype, "setItem").mockImplementation(function (this: Storage, k, v) {
      if (JSON.parse(v).length > 2) throw new DOMException("cheio", "QuotaExceededError");
      original.call(this, k, v);
    });
    expect(juntarFeito(feito(9)).map((s) => s.numeros[0])).toEqual([9, 3]);
    vi.spyOn(Storage.prototype, "getItem").mockImplementation(() => {
      throw new DOMException("bloqueado", "SecurityError");
    });
    vi.spyOn(Storage.prototype, "removeItem").mockImplementation(() => {
      throw new DOMException("bloqueado", "SecurityError");
    });
    vi.mocked(Storage.prototype.setItem).mockImplementation(() => {
      throw new DOMException("bloqueado", "SecurityError");
    });
    expect(juntarFeito(feito(10))).toEqual([]);
    expect(apagarFeitos()).toEqual([]);
  });
});
