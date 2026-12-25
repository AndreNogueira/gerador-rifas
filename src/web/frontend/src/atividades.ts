/**
 * A lógica do calendário de atividades (`CalendarioAtividades.tsx`, bloco B7), sem estado nem DOM: os nomes dos dias da semana (do `Intl`, na língua
 * do site), as horas e o aviso de sobreposições, o mesmo de `core/calendario_atividades.py::sobreposicoes` (o PDF desenha-se na mesma: pode ser de
 * propósito). O nome do ficheiro não é `calendario.ts` porque esse já existe (o calendário da data do sorteio) e, no Windows, `Calendario.tsx` e
 * `calendario.ts` seriam o mesmo ficheiro.
 */
import type { AtividadeCalendario, DiaCalendario, PedidoCalendario } from "./api";
import { dataNumerica, msDeIso, somarDias } from "./calendario";
import { localeDe } from "./i18n";

/** Os mesmos limites de `core/calendario_atividades.py`. */
export const MAX_DIAS = 14;
export const MAX_ATIVIDADES = 150;
export const MAX_NOME = 50;
export const MAX_LOCAL = 30;
export const MAX_DIA = 30;
/** Minutos que uma atividade sem hora de fim ocupa (`DURACAO_SEM_FIM`). */
export const DURACAO_SEM_FIM = 60;
/** O intervalo fixo (em minutos) de cada período, como `core.calendario_atividades.PERIODOS`. */
export const PERIODOS: Record<string, [number, number]> = {
  manha: [8 * 60, 13 * 60],
  tarde: [13 * 60, 18 * 60],
};

const HORA = /^([01]?\d|2[0-3]):([0-5]\d)$/;

/** `HH:MM` em minutos desde a meia-noite, ou `NaN` se não é uma hora de 00:00 a 23:59. */
export function minutos(hora: string): number {
  const m = HORA.exec(hora.trim());
  return m ? Number(m[1]) * 60 + Number(m[2]) : Number.NaN;
}

/** [início, fim] em minutos: um fim menor do que o início acaba no dia seguinte; sem fim, `DURACAO_SEM_FIM` minutos. Com `periodo` (em vez de hora
 * exata), o intervalo fixo de `PERIODOS`. */
export function intervalo(a: AtividadeCalendario): [number, number] {
  if (a.periodo) return PERIODOS[a.periodo] ?? [0, 0];
  const i = minutos(a.inicio);
  if (!a.fim.trim()) return [i, i + DURACAO_SEM_FIM];
  const f = minutos(a.fim);
  return [i, f > i ? f : f + 24 * 60];
}

/** Os 7 nomes dos dias da semana na língua do site, de segunda a domingo (com maiúscula: «Segunda-feira»). */
export function nomesDaSemana(lingua: string): string[] {
  const f = new Intl.DateTimeFormat(localeDe(lingua), { weekday: "long", timeZone: "UTC" });
  // 1 de janeiro de 2024 foi uma segunda-feira
  return Array.from({ length: 7 }, (_, k) => {
    const nome = f.format(new Date(Date.UTC(2024, 0, 1 + k)));
    return nome.charAt(0).toLocaleUpperCase(localeDe(lingua)) + nome.slice(1);
  });
}

/** O dia da semana (0 = segunda … 6 = domingo) de um dia: o da data, se a tem. */
export function diaDaSemana(d: DiaCalendario): number {
  const ms = msDeIso(d.data);
  return Number.isNaN(ms) ? d.semana : (new Date(ms).getUTCDay() + 6) % 7;
}

/** O nome com que o dia aparece na interface: o escrito pela pessoa, ou o dia da semana (e a data, se a tem). */
export function nomeDoDia(d: DiaCalendario, lingua: string): string {
  if (d.titulo.trim()) return d.titulo.trim().replace(/\s+/g, " ");
  const nome = nomesDaSemana(lingua)[diaDaSemana(d)] ?? "";
  return d.data && !Number.isNaN(msDeIso(d.data)) ? `${nome}, ${dataNumerica(lingua, d.data)}` : nome;
}

const normalizar = (s: string) => s.trim().replace(/\s+/g, " ").toLocaleLowerCase();

/** As atividades que se cruzam no mesmo dia **e no mesmo local** (sem local não conta): [{dia (índice), a, b}], pela ordem dos dias e das horas. */
export function sobreposicoes(p: PedidoCalendario): { dia: number; a: string; b: string }[] {
  const achadas: { dia: number; a: string; b: string }[] = [];
  p.dias.forEach((_, i) => {
    const doDia = p.atividades
      .filter(
        (a) =>
          a.dias.includes(i) &&
          (a.periodo
            ? a.periodo in PERIODOS
            : !Number.isNaN(minutos(a.inicio)) && (!a.fim.trim() || !Number.isNaN(minutos(a.fim)))),
      )
      .map((a) => ({ a, iv: intervalo(a) }))
      .sort((x, y) => x.iv[0] - y.iv[0] || x.iv[1] - y.iv[1]);
    doDia.forEach((x, k) => {
      for (const y of doDia.slice(k + 1)) {
        const lx = normalizar(x.a.local);
        if (!lx || lx !== normalizar(y.a.local)) continue;
        if (x.iv[0] < y.iv[1] && y.iv[0] < x.iv[1])
          achadas.push({ dia: i, a: x.a.nome.trim(), b: y.a.nome.trim() });
      }
    });
  });
  return achadas;
}

/** Marca (ou desmarca) um dia como «não conta» (feriado/interrupção): as atividades deixam de o ter, tal como ao remover o dia (`removerDia`), mas o
 * dia continua lá, só que em branco. */
export function marcarNaoConta(p: PedidoCalendario, i: number, conta: boolean): PedidoCalendario {
  return {
    ...p,
    dias: p.dias.map((d, k) => (k === i ? { ...d, conta } : d)),
    atividades: conta
      ? p.atividades
      : p.atividades.map((a) => ({ ...a, dias: a.dias.filter((d) => d !== i) })),
  };
}

/** Tira um dia do calendário: as atividades deixam de o ter e os índices dos dias seguintes descem um. */
export function removerDia(p: PedidoCalendario, i: number): PedidoCalendario {
  return {
    ...p,
    dias: p.dias.filter((_, k) => k !== i),
    atividades: p.atividades.map((a) => ({
      ...a,
      dias: a.dias.filter((d) => d !== i).map((d) => (d > i ? d - 1 : d)),
    })),
  };
}

/** O primeiro dia da semana (0 = segunda) que não está em `usados`. */
const primeiroLivre = (usados: Set<number>) => [0, 1, 2, 3, 4, 5, 6].find((s) => !usados.has(s));

/** Passa de semana tipo a dias com data (ou ao contrário): os dias mantêm-se, só ganham (ou perdem) a data. Duas datas podem calhar no mesmo dia da
 * semana, que na semana tipo seria um repetido (o servidor recusa-o, a não ser que os títulos sejam diferentes): o segundo passa para o primeiro dia
 * livre. Com mais de 7 sobram repetidos, e a página avisa (`semanaCheia`). */
export function mudarTipoDeDias(p: PedidoCalendario, comDatas: boolean, hoje: string): PedidoCalendario {
  if (comDatas) {
    const base = msDeIso(hoje);
    return {
      ...p,
      dias: p.dias.map((d, k) => ({
        ...d,
        data: d.data || new Date(base + k * 86_400_000).toISOString().slice(0, 10),
      })),
    };
  }
  const usados = new Set(p.dias.map(diaDaSemana));
  const vistos = new Set<string>();
  return {
    ...p,
    dias: p.dias.map((d) => {
      const chave = (s: number) => `${s} ${normalizar(d.titulo)}`;
      let semana = diaDaSemana(d);
      if (vistos.has(chave(semana))) semana = primeiroLivre(usados) ?? semana;
      usados.add(semana);
      vistos.add(chave(semana));
      return { ...d, semana, data: "" };
    }),
  };
}

/** Na semana tipo, os 7 dias já estão todos usados: um dia a mais seria um repetido, que o servidor recusa. */
export function semanaCheia(p: PedidoCalendario): boolean {
  return !p.dias.some((d) => d.data) && new Set(p.dias.map((d) => d.semana)).size >= 7;
}

/** O dia de «Acrescentar dia»: com datas, o seguinte à data mais tardia da lista (que pode não estar por ordem), ou `hoje` se não há nenhuma;
 * na semana tipo, o primeiro dia da semana ainda por usar. */
export function diaNovo(p: PedidoCalendario, hoje: string): DiaCalendario {
  if (p.dias.some((d) => d.data)) {
    const datas = p.dias.map((d) => d.data).filter((d) => !Number.isNaN(msDeIso(d)));
    const maisTardia = datas.sort().at(-1);
    return { semana: 0, titulo: "", conta: true, data: maisTardia ? somarDias(maisTardia, 1) : hoje };
  }
  const usados = new Set(p.dias.map((d) => d.semana));
  const livre = primeiroLivre(usados) ?? 0;
  return { semana: livre, data: "", titulo: "", conta: true };
}

/** O calendário com que a página abre: sexta, sábado e domingo, com uma atividade (para a pré-visualização aparecer logo). */
export function inicial(titulo: string, atividade: string): PedidoCalendario {
  return {
    dias: [
      { semana: 4, data: "", titulo: "", conta: true },
      { semana: 5, data: "", titulo: "", conta: true },
      { semana: 6, data: "", titulo: "", conta: true },
    ],
    atividades: [
      {
        nome: atividade,
        inicio: "10:00",
        fim: "12:00",
        local: "",
        dias: [0, 1],
        destaque: false,
        periodo: "",
      },
    ],
    titulo,
    subtitulo: "",
    rodape: "",
    desenho: "arraial",
    cores: ["", "", ""],
    formato: "A4",
    orientacao: "horizontal",
    disposicao: "lista",
    mostrar_fim: true,
    mostrar_local: true,
    domingo_primeiro: false,
  };
}

/** Um rascunho guardado no browser só serve se tiver a forma certa (uma versão antiga ou estragada dá o calendário inicial). */
export function rascunhoValido(x: unknown): x is PedidoCalendario {
  if (!x || typeof x !== "object") return false;
  const p = x as Partial<PedidoCalendario>;
  return (
    Array.isArray(p.dias) &&
    Array.isArray(p.atividades) &&
    Array.isArray(p.cores) &&
    p.cores.length === 3 &&
    typeof p.titulo === "string" &&
    typeof p.desenho === "string" &&
    p.dias.every(
      (d) =>
        d &&
        typeof d.semana === "number" &&
        typeof d.data === "string" &&
        typeof d.titulo === "string" &&
        typeof d.conta === "boolean",
    ) &&
    p.atividades.every(
      (a) =>
        a &&
        typeof a.nome === "string" &&
        typeof a.inicio === "string" &&
        typeof a.fim === "string" &&
        typeof a.periodo === "string" &&
        Array.isArray(a.dias),
    )
  );
}
