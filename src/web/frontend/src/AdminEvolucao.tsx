import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { adminApi, type Evolucao, NaoAutenticado, type PainelDiario } from "./admin-api";
import { corDaSerie, formatarNumero, GraficoDiario, rotuloDia } from "./graficos";
import { Icone } from "./icones";

/*
 * A vista «Evolução diária» do painel: TUDO o que o servidor grava na base (sessões, gerações, línguas, países, pedidos, CPU…), dia a dia, até
 * 90 dias. Os painéis vêm prontos do servidor (`GET /api/admin/evolucao`); aqui só se desenham, resumem e exportam. Texto só em português
 * (o painel é do dono).
 */

const PERIODOS = [7, 14, 30, 60, 90, 180, 365, 730] as const;

const resumir = (valores: (number | null)[], como: PainelDiario["agregado"]): number | null => {
  const reais = valores.filter((v): v is number => v !== null);
  if (reais.length === 0) return null;
  if (como === "max") return Math.max(...reais);
  const soma = reais.reduce((a, b) => a + b, 0);
  return como === "media" ? soma / reais.length : soma;
};

/** Soma (ou média) por dia de todas as séries do painel. */
const porDia = (p: PainelDiario): (number | null)[] =>
  (p.series[0]?.valores ?? []).map((_, i) =>
    p.series.every((s) => s.valores[i] === null)
      ? null
      : p.series.reduce((a, s) => a + (s.valores[i] ?? 0), 0),
  );

/** O painel das sessões traz os robôs numa série à parte: os totais são só das pessoas. */
const semRobos = (p: PainelDiario): PainelDiario =>
  p.id === "sessoes" ? { ...p, series: p.series.filter((s) => s.nome !== "Robôs") } : p;

const temDados = (p: PainelDiario) => p.series.some((s) => s.valores.some((v) => v !== null && v !== 0));

/** A variação da segunda metade do período face à primeira (só faz sentido com contagens: «soma»). */
export function tendencia(valores: (number | null)[]): number | null {
  const meio = Math.floor(valores.length / 2);
  if (meio < 1) return null;
  const antes = valores.slice(0, meio).reduce<number>((a, v) => a + (v ?? 0), 0);
  const depois = valores.slice(valores.length - meio).reduce<number>((a, v) => a + (v ?? 0), 0);
  if (antes === 0) return depois === 0 ? 0 : null;
  return ((depois - antes) / antes) * 100;
}

function Tendencia({ valor }: { valor: number | null }) {
  if (valor === null) return <span className="tendencia">novo</span>;
  const r = Math.round(valor);
  if (r === 0) return <span className="tendencia">igual à 1.ª metade</span>;
  return (
    <span className={`tendencia ${r > 0 ? "sobe" : "desce"}`}>
      {r > 0 ? "▲" : "▼"} {Math.abs(r)} % face à 1.ª metade
    </span>
  );
}

/** Nomes de países por extenso (os painéis trazem os códigos de duas letras). */
export function nomePais(codigo: string): string {
  if (!/^[A-Z]{2}$/.test(codigo)) return codigo === "Outros" ? "Outros" : "Desconhecido";
  try {
    const nome = new Intl.DisplayNames(["pt-PT"], { type: "region" }).of(codigo);
    return nome && nome !== codigo ? `${nome} (${codigo})` : codigo;
  } catch {
    return codigo;
  }
}

function formatarValor(v: number | null, p: PainelDiario): string {
  return v === null ? "—" : `${formatarNumero(v)}${p.unidade}`;
}

function Painel({
  p,
  dias,
  versoes,
}: {
  p: PainelDiario;
  dias: string[];
  versoes: Record<string, string[]>;
}) {
  const series = p.series.map((s, i) => {
    const nome = p.rotulos === "pais" ? nomePais(s.nome) : s.nome;
    return { nome, cor: corDaSerie(s.nome, i), valores: s.valores };
  });
  const pessoas = porDia(semRobos(p));
  const total = resumir(pessoas, "soma");
  const nomeDoResumo = { soma: "total", media: "média", max: "pico" } as const;
  return (
    <div className="grafico-bloco painel-diario" data-testid={`evolucao-${p.id}`}>
      <h3>{p.titulo}</h3>
      {temDados(p) ? (
        <>
          {p.agregado === "soma" ? (
            <p className="resumo-diario">
              <strong>{formatarValor(total, p)}</strong>{" "}
              <span>total no período{p.id === "sessoes" ? ", sem robôs" : ""}</span>
              <Tendencia valor={tendencia(pessoas)} />
            </p>
          ) : (
            <ul className="resumo-diario resumo-series">
              {p.series.map((s, i) => (
                <li key={s.nome}>
                  <span className="amostra" style={{ background: corDaSerie(s.nome, i) }} />
                  {s.nome}:{" "}
                  <strong>
                    {formatarValor(s.resumo === undefined ? resumir(s.valores, s.agregado) : s.resumo, p)}
                  </strong>{" "}
                  <span>{s.resumo === undefined ? nomeDoResumo[s.agregado] : "no período"}</span>
                </li>
              ))}
            </ul>
          )}
          <GraficoDiario
            titulo={p.titulo}
            dias={dias}
            series={series}
            tipo={p.tipo}
            unidade={p.unidade}
            versoes={versoes}
          />
        </>
      ) : (
        <p className="sem-dados-diario">Ainda sem registos neste período.</p>
      )}
      <p className="explica">{p.explica}</p>
    </div>
  );
}

const celulaCsv = (v: string) => (/[;"\n]/.test(v) ? `"${v.replaceAll('"', '""')}"` : v);

/** Todas as séries numa tabela (uma linha por série, uma coluna por dia), em CSV com `;` e vírgula decimal para o Excel em português. */
export function paraCsv(e: Evolucao): string {
  const linhas = [["Grupo", "Painel", "Série", ...e.dias_lista]];
  for (const p of e.paineis)
    for (const s of p.series)
      linhas.push([
        p.grupo,
        p.titulo,
        p.rotulos === "pais" ? nomePais(s.nome) : s.nome,
        ...s.valores.map((v) => (v === null ? "" : String(v).replace(".", ","))),
      ]);
  return `﻿${linhas.map((l) => l.map(celulaCsv).join(";")).join("\r\n")}\r\n`;
}

const DESTAQUES: [string, string, string][] = [
  ["sessoes", "Sessões", "abertas por pessoas"],
  ["geracoes", "Gerações", "pedidos de «Gerar»"],
  ["numeros", "Números gerados", "números de rifa escritos"],
  ["descargas", "Descargas", "ficheiros descarregados"],
  ["paginas_vistas", "Páginas vistas", "pessoas e robôs"],
];

const REGISTOS_POR_PAGINA = 20;

/** Uma linha por dia (do mais recente ao mais antigo) com o total de cada destaque nesse dia, para a tabela paginada. */
function registosDiarios(
  dados: Evolucao | null,
  versoesPorDia: Record<string, string[]>,
): { dia: string; versoes: string[]; valores: (number | null)[] }[] {
  if (!dados) return [];
  const porDiaDestaques = DESTAQUES.map(([id]) => {
    const p = dados.paineis.find((x) => x.id === id);
    return p ? porDia(semRobos(p)) : null;
  });
  return dados.dias_lista
    .map((dia, i) => ({
      dia,
      versoes: versoesPorDia[dia] ?? [],
      valores: porDiaDestaques.map((v) => v?.[i] ?? null),
    }))
    .reverse();
}

export function AdminEvolucao({ aoSairDaSessao }: { aoSairDaSessao: () => void }) {
  const [dias, setDias] = useState<number>(30);
  const [dados, setDados] = useState<Evolucao | null>(null);
  const [falha, setFalha] = useState(false);
  const [pagina, setPagina] = useState(1);

  const ultimo = useRef(0);

  const carregar = useCallback(async () => {
    const pedido = ++ultimo.current;
    try {
      const d = await adminApi.evolucao(dias);
      if (pedido !== ultimo.current) return; // resposta de um período que já não é o escolhido
      setDados(d);
      setFalha(false);
    } catch (e) {
      if (pedido !== ultimo.current) return;
      if (e instanceof NaoAutenticado) aoSairDaSessao();
      else setFalha(true);
    }
  }, [dias, aoSairDaSessao]);

  useEffect(() => {
    void carregar();
    const a = setInterval(() => void carregar(), 60000);
    return () => clearInterval(a);
  }, [carregar]);

  // biome-ignore lint/correctness/useExhaustiveDependencies: a tabela volta à 1.ª página (mais recente) quando o período muda
  useEffect(() => setPagina(1), [dias]);

  const versoesPorDia = useMemo(() => {
    const m: Record<string, string[]> = {};
    for (const v of dados?.versoes ?? []) m[v.dia] = [...(m[v.dia] ?? []), v.versao];
    return m;
  }, [dados]);

  const registos = useMemo(() => registosDiarios(dados, versoesPorDia), [dados, versoesPorDia]);
  const totalPaginas = Math.max(1, Math.ceil(registos.length / REGISTOS_POR_PAGINA));
  const paginaAtual = Math.min(pagina, totalPaginas);
  const registosDaPagina = registos.slice(
    (paginaAtual - 1) * REGISTOS_POR_PAGINA,
    paginaAtual * REGISTOS_POR_PAGINA,
  );

  const grupos = useMemo(() => {
    const m = new Map<string, PainelDiario[]>();
    for (const p of dados?.paineis ?? []) m.set(p.grupo, [...(m.get(p.grupo) ?? []), p]);
    return [...m.entries()];
  }, [dados]);

  function descarregarCsv() {
    if (!dados) return;
    const url = URL.createObjectURL(new Blob([paraCsv(dados)], { type: "text/csv;charset=utf-8" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = `evolucao-${dados.dias_lista[0]}_${dados.dias_lista[dados.dias_lista.length - 1]}.csv`;
    a.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="admin-evolucao" data-testid="admin-evolucao">
      <section className="cartao admin-seccao" aria-labelledby="evolucao-t">
        <h2 id="evolucao-t">Evolução dia a dia</h2>
        <p className="explica">
          Tudo o que o servidor guarda na base de dados, dia a dia, para ver para onde as coisas vão: uso,
          funcionalidades, público, saúde do serviço e consumo de recursos. Os dias são os do seu fuso horário
          e o último (hoje) está incompleto. Só há contagens: nunca se guarda quem fez o quê.
        </p>
        <div className="botoes">
          <label className="seletor-admin">
            <span className="so-leitores">Período</span>
            <select
              value={dias}
              onChange={(e) => setDias(Number(e.target.value))}
              data-testid="evolucao-periodo"
            >
              {PERIODOS.map((d) => (
                <option key={d} value={d}>
                  Últimos {d} dias{d > 90 ? " (histórico)" : ""}
                </option>
              ))}
            </select>
          </label>
          <button type="button" className="secundario" onClick={() => void carregar()}>
            <Icone nome="auto" />
            Atualizar
          </button>
          <button
            type="button"
            className="secundario"
            onClick={descarregarCsv}
            disabled={!dados}
            data-testid="evolucao-csv"
          >
            <Icone nome="descarregar" />
            Descarregar CSV
          </button>
        </div>
        {falha && (
          <p role="alert" className="cor-aviso">
            Não foi possível carregar a evolução (a base de dados pode estar a acordar). Tente outra vez daqui
            a pouco.
          </p>
        )}
        {dados?.origem === "historico" && (
          <p className="aviso-efemero" role="note" data-testid="evolucao-historico">
            Vista do histórico permanente: um resumo por dia, gravado depois da meia-noite (hora de Lisboa),
            até ontem. Só há {dados.dias_com_dados ?? 0} dias gravados (o histórico só existe desde que foi
            ligado); os outros aparecem vazios.
          </p>
        )}
        {dados?.robos_incluidos_ate && (
          <p className="aviso-efemero" role="note" data-testid="evolucao-robos">
            Até {rotuloDia(dados.robos_incluidos_ate)}/{dados.robos_incluidos_ate.slice(0, 4)}{" "}
            {dados.origem === "historico"
              ? "as sessões, as línguas, os visuais e os países incluíam os robôs"
              : "os países incluíam os robôs"}
            ; desde então contam à parte. Uma descida nessa data não é perda de visitas.
          </p>
        )}
        {dados && dados.origem !== "historico" && dados.dias > dados.retencao.eventos_dias && (
          <p className="aviso-efemero" role="note">
            Só se guardam {dados.retencao.eventos_dias} dias de eventos e {dados.retencao.sistema_dias} de
            pedidos e sistema: os dias mais antigos aparecem vazios.
          </p>
        )}
        {Object.keys(versoesPorDia).length > 0 && (
          <p className="explica" data-testid="evolucao-legenda-versoes">
            <span className="marca-versao">▲</span> nos gráficos marca o dia em que chegou uma versão nova da
            app (passe o rato para ver qual).
          </p>
        )}
        {dados && (
          <div className="stats" data-testid="evolucao-destaques">
            {DESTAQUES.map(([id, rotulo, sub]) => {
              const p = dados.paineis.find((x) => x.id === id);
              if (!p) return null;
              const v = porDia(semRobos(p));
              return (
                <div className="stat" key={id}>
                  <span className="rotulo">{rotulo}</span>
                  <span className="valor">{formatarNumero(resumir(v, "soma") ?? 0)}</span>
                  <span className="sub">
                    {sub} · {dados.dias} dias
                  </span>
                  <Tendencia valor={tendencia(v)} />
                </div>
              );
            })}
          </div>
        )}
      </section>

      {!dados && !falha && <p aria-busy="true">…</p>}

      {dados && (
        <section
          className="cartao admin-seccao"
          aria-labelledby="evolucao-registos-t"
          data-testid="admin-evolucao-registos"
        >
          <h2 id="evolucao-registos-t">Registos diários</h2>
          <p className="explica">Os destaques acima, um dia por linha, do mais recente para o mais antigo.</p>
          <section
            className="tabela-rolavel"
            // com o teclado também se desloca (#542): o Safari não dá foco sozinho a uma zona rolável
            // biome-ignore lint/a11y/noNoninteractiveTabindex: zona rolável
            tabIndex={0}
            aria-label="Registos diários"
          >
            <table data-testid="evolucao-tabela-registos">
              <caption className="so-leitores">Registos diários</caption>
              <thead>
                <tr>
                  <th scope="col">Dia</th>
                  {DESTAQUES.map(([id, rotulo]) => (
                    <th scope="col" key={id}>
                      {rotulo}
                    </th>
                  ))}
                  <th scope="col">Versão nova</th>
                </tr>
              </thead>
              <tbody>
                {registosDaPagina.map((r) => (
                  <tr key={r.dia} data-testid="evolucao-tabela-linha">
                    <th scope="row">{r.dia}</th>
                    {r.valores.map((v, i) => (
                      <td key={DESTAQUES[i]?.[0]}>{v === null ? "—" : formatarNumero(v)}</td>
                    ))}
                    <td>{r.versoes.length > 0 ? r.versoes.join(", ") : "—"}</td>
                  </tr>
                ))}
                {registosDaPagina.length === 0 && (
                  <tr>
                    <td colSpan={DESTAQUES.length + 2} className="suave">
                      Ainda sem registos neste período.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </section>
          {totalPaginas > 1 && (
            <div className="botoes paginacao" data-testid="evolucao-tabela-paginacao">
              <button
                type="button"
                className="secundario"
                onClick={() => setPagina((p) => Math.max(1, p - 1))}
                disabled={paginaAtual <= 1}
                aria-label="Página anterior"
                data-testid="evolucao-tabela-anterior"
              >
                <Icone nome="anterior" tamanho={18} />
              </button>
              <span aria-live="polite" data-testid="evolucao-tabela-pagina">
                Página {paginaAtual} de {totalPaginas}
              </span>
              <button
                type="button"
                className="secundario"
                onClick={() => setPagina((p) => Math.min(totalPaginas, p + 1))}
                disabled={paginaAtual >= totalPaginas}
                aria-label="Página seguinte"
                data-testid="evolucao-tabela-seguinte"
              >
                <Icone nome="seguinte" tamanho={18} />
              </button>
            </div>
          )}
        </section>
      )}

      {dados &&
        grupos.map(([grupo, paineis]) => (
          <section
            className="cartao admin-seccao"
            key={grupo}
            aria-labelledby={`evolucao-g-${grupo}`}
            data-testid={`evolucao-grupo-${grupo}`}
          >
            <h2 id={`evolucao-g-${grupo}`}>{grupo}</h2>
            <div className="graficos">
              {paineis.map((p) => (
                <Painel key={p.id} p={p} dias={dados.dias_lista} versoes={versoesPorDia} />
              ))}
            </div>
          </section>
        ))}
      {dados && (
        <p className="explica" data-testid="evolucao-intervalo">
          De {rotuloDia(dados.dias_lista[0] as string)} a{" "}
          {rotuloDia(dados.dias_lista[dados.dias_lista.length - 1] as string)} ({dados.dias} dias).
        </p>
      )}
    </div>
  );
}
