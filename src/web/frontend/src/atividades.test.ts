import { describe, expect, it } from "vitest";
import type { PedidoCalendario } from "./api";
import {
  diaDaSemana,
  inicial,
  intervalo,
  minutos,
  mudarTipoDeDias,
  nomeDoDia,
  nomesDaSemana,
  rascunhoValido,
  removerDia,
  sobreposicoes,
} from "./atividades";

const ativ = (nome: string, inicio: string, fim: string, local: string, dias: number[]) => ({
  nome,
  inicio,
  fim,
  local,
  dias,
  destaque: false,
});

describe("as horas do calendário de atividades", () => {
  it("lê HH:MM de 00:00 a 23:59 e recusa o resto (como o servidor)", () => {
    expect(minutos("09:05")).toBe(545);
    expect(minutos(" 9:05 ")).toBe(545);
    expect(minutos("23:59")).toBe(1439);
    for (const h of ["24:00", "12:60", "12h30", "", "1230"]) expect(minutos(h)).toBeNaN();
  });

  it("um fim antes do início acaba no dia seguinte e sem fim dura uma hora", () => {
    expect(intervalo(ativ("Arraial", "22:00", "02:00", "", [0]))).toEqual([1320, 1560]);
    expect(intervalo(ativ("Missa", "11:00", "", "", [0]))).toEqual([660, 720]);
  });
});

describe("os dias", () => {
  it("os nomes da semana vêm do Intl, de segunda a domingo, com maiúscula", () => {
    expect(nomesDaSemana("pt")[0]).toBe("Segunda-feira");
    expect(nomesDaSemana("en")).toEqual([
      "Monday",
      "Tuesday",
      "Wednesday",
      "Thursday",
      "Friday",
      "Saturday",
      "Sunday",
    ]);
  });

  it("um dia com data tem o dia da semana da data, e um título escrito ganha ao nome automático", () => {
    expect(diaDaSemana({ semana: 0, data: "2027-07-10", titulo: "" })).toBe(5); // um sábado
    expect(nomeDoDia({ semana: 5, data: "2027-07-10", titulo: "" }, "pt")).toBe("Sábado, 10/07/2027");
    expect(nomeDoDia({ semana: 2, data: "", titulo: "" }, "en")).toBe("Wednesday");
    expect(nomeDoDia({ semana: 2, data: "", titulo: "  Dia  da abertura " }, "pt")).toBe("Dia da abertura");
  });

  it("tirar um dia tira-o das atividades e desce os índices dos seguintes", () => {
    const p: PedidoCalendario = { ...inicial("T", "A"), atividades: [ativ("A", "10:00", "", "", [0, 1, 2])] };
    expect(removerDia(p, 1).atividades[0]?.dias).toEqual([0, 1]);
    expect(removerDia(p, 1).dias.map((d) => d.semana)).toEqual([4, 6]);
  });

  it("passar a dias com data dá datas seguidas a partir de hoje, e voltar guarda o dia da semana", () => {
    const comDatas = mudarTipoDeDias(inicial("T", "A"), true, "2027-07-09");
    expect(comDatas.dias.map((d) => d.data)).toEqual(["2027-07-09", "2027-07-10", "2027-07-11"]);
    expect(mudarTipoDeDias(comDatas, false, "2027-07-09").dias.map((d) => [d.semana, d.data])).toEqual([
      [4, ""],
      [5, ""],
      [6, ""],
    ]);
  });
});

describe("as sobreposições (a mesma regra do servidor)", () => {
  it("só contam no mesmo dia, no mesmo local e com horas que se cruzam", () => {
    const p: PedidoCalendario = {
      ...inicial("T", "A"),
      dias: [
        { semana: 0, data: "", titulo: "" },
        { semana: 2, data: "", titulo: "" },
      ],
      atividades: [
        ativ("Zumba", "18:00", "19:00", "Ginásio", [0, 1]),
        ativ("Pilates", "18:30", "19:30", " ginásio ", [0]),
        ativ("Futebol", "18:00", "19:00", "Campo", [0]),
        ativ("Leitura", "18:00", "19:00", "", [1]),
        ativ("Ioga", "19:00", "20:00", "Ginásio", [1]),
        ativ("Mal escrita", "25:00", "", "Ginásio", [0]),
      ],
    };
    expect(sobreposicoes(p)).toEqual([{ dia: 0, a: "Zumba", b: "Pilates" }]);
  });
});

describe("o rascunho guardado", () => {
  it("só serve com a forma certa", () => {
    expect(rascunhoValido(inicial("T", "A"))).toBe(true);
    expect(rascunhoValido(null)).toBe(false);
    expect(rascunhoValido({ dias: [], atividades: [] })).toBe(false);
    expect(rascunhoValido({ ...inicial("T", "A"), dias: [{ semana: "0" }] })).toBe(false);
  });
});
