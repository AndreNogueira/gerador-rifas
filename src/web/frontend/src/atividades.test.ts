import { describe, expect, it } from "vitest";
import type { DiaCalendario, PedidoCalendario } from "./api";
import {
  diaDaSemana,
  inicial,
  intervalo,
  marcarNaoConta,
  minutos,
  mudarTipoDeDias,
  nomeDoDia,
  nomesDaSemana,
  rascunhoValido,
  removerDia,
  semanaCheia,
  sobreposicoes,
} from "./atividades";

const ativ = (nome: string, inicio: string, fim: string, local: string, dias: number[], periodo = "") => ({
  nome,
  inicio,
  fim,
  local,
  dias,
  destaque: false,
  periodo,
});
const dia = (semana: number, data = "", titulo = "", conta = true) => ({ semana, data, titulo, conta });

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

  it("um período (em vez de hora exata) tem o intervalo fixo de PERIODOS", () => {
    expect(intervalo(ativ("Biblioteca", "", "", "", [0], "manha"))).toEqual([480, 780]);
    expect(intervalo(ativ("Quizz", "", "", "", [0], "tarde"))).toEqual([780, 1080]);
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
    expect(diaDaSemana(dia(0, "2027-07-10"))).toBe(5); // um sábado
    expect(nomeDoDia(dia(5, "2027-07-10"), "pt")).toBe("Sábado, 10/07/2027");
    expect(nomeDoDia(dia(2), "en")).toBe("Wednesday");
    expect(nomeDoDia(dia(2, "", "  Dia  da abertura "), "pt")).toBe("Dia da abertura");
  });

  it("marcar um dia como «não conta» tira-o das atividades sem o remover, e desmarcar não as repõe", () => {
    const p: PedidoCalendario = { ...inicial("T", "A"), atividades: [ativ("A", "10:00", "", "", [0, 1])] };
    const feriado = marcarNaoConta(p, 1, false);
    expect(feriado.dias.map((d) => d.conta)).toEqual([true, false, true]);
    expect(feriado.atividades[0]?.dias).toEqual([0]);
    expect(marcarNaoConta(feriado, 1, true).atividades[0]?.dias).toEqual([0]);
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

  it("voltar à semana tipo com datas a uma semana ou mais não repete dias: o repetido passa para o primeiro livre", () => {
    const semanaTipo = (dias: DiaCalendario[]) =>
      mudarTipoDeDias({ ...inicial("T", "A"), dias }, false, "2027-07-09");
    // sábado, sábado seguinte e segunda: o 2.º sábado não pode ficar com a segunda, que é de outro
    const p = semanaTipo([dia(0, "2027-07-10"), dia(0, "2027-07-17"), dia(0, "2027-07-12")]);
    expect(p.dias.map((d) => [d.semana, d.data])).toEqual([
      [5, ""],
      [1, ""],
      [0, ""],
    ]);
    // o mesmo dia da semana com títulos diferentes serve (a mesma regra de `validar` no servidor)
    const comTitulos = semanaTipo([dia(0, "2027-07-10", "Abertura"), dia(0, "2027-07-17", "Fecho")]);
    expect(comTitulos.dias.map((d) => d.semana)).toEqual([5, 5]);
    // com mais de 7 não há dias que cheguem: ficam os 7 e a página avisa que a semana está cheia
    const oito = semanaTipo(Array.from({ length: 8 }, (_, k) => dia(0, `2027-07-${10 + k}`)));
    expect(new Set(oito.dias.map((d) => d.semana)).size).toBe(7);
    expect(semanaCheia(oito)).toBe(true);
  });
});

describe("as sobreposições (a mesma regra do servidor)", () => {
  it("só contam no mesmo dia, no mesmo local e com horas que se cruzam", () => {
    const p: PedidoCalendario = {
      ...inicial("T", "A"),
      dias: [dia(0), dia(2)],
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

  it("um período conta como hora exata nas sobreposições", () => {
    const p: PedidoCalendario = {
      ...inicial("T", "A"),
      dias: [dia(0)],
      atividades: [
        ativ("Biblioteca", "", "", "Sala", [0], "manha"),
        ativ("Reunião", "09:00", "10:00", "Sala", [0]),
      ],
    };
    expect(sobreposicoes(p)).toEqual([{ dia: 0, a: "Biblioteca", b: "Reunião" }]);
  });
});

describe("o rascunho guardado", () => {
  it("só serve com a forma certa", () => {
    expect(rascunhoValido(inicial("T", "A"))).toBe(true);
    expect(rascunhoValido(null)).toBe(false);
    expect(rascunhoValido({ dias: [], atividades: [] })).toBe(false);
    expect(rascunhoValido({ ...inicial("T", "A"), dias: [{ semana: "0" }] })).toBe(false);
    expect(rascunhoValido({ ...inicial("T", "A"), dias: [{ semana: 0, data: "", titulo: "" }] })).toBe(false); // sem "conta": rascunho antigo
    expect(
      rascunhoValido({ ...inicial("T", "A"), atividades: [{ nome: "A", inicio: "", fim: "", dias: [0] }] }),
    ).toBe(false); // sem "periodo": rascunho antigo
  });
});
