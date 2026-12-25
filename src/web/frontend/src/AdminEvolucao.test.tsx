import { act, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { Admin } from "./Admin";
import { AdminEvolucao, paraCsv, tendencia } from "./AdminEvolucao";
import type { Evolucao, PainelDiario } from "./admin-api";
import { corDaSerie, GraficoDiario } from "./graficos";

// o `Admin` inteiro leva as chaves da API, que pedem confirmação pelos diálogos da aplicação
vi.mock("./dialogos", () => ({ useDialogos: () => ({ confirmar: async () => true }) }));

const DIAS = ["2027-01-12", "2027-01-13", "2027-01-14", "2027-01-15"];

function painel(
  p: Partial<Omit<PainelDiario, "series">> & {
    id: string;
    titulo: string;
    series: { nome: string; valores: (number | null)[]; agregado?: PainelDiario["agregado"] }[];
  },
): PainelDiario {
  const agregado = p.agregado ?? "soma";
  return {
    grupo: "Utilização",
    explica: `Explicação de ${p.titulo}`,
    tipo: "barras",
    unidade: "",
    rotulos: "",
    ...p,
    agregado,
    series: p.series.map((s) => ({ ...s, agregado: s.agregado ?? agregado })),
  };
}

const EVOLUCAO: Evolucao = {
  dias: 4,
  fuso_min: 0,
  dias_lista: DIAS,
  retencao: { eventos_dias: 90, sistema_dias: 35 },
  dados_desde: 1_800_000_000,
  paineis: [
    painel({
      id: "sessoes",
      titulo: "Sessões abertas",
      series: [{ nome: "Sessões", valores: [1, 1, 3, 5] }],
    }),
    painel({
      id: "geracoes",
      titulo: "Gerações",
      series: [
        { nome: "Concluída", valores: [0, 2, 2, 2] },
        { nome: "Falhou", valores: [0, 0, 1, 0] },
      ],
    }),
    painel({
      id: "numeros",
      titulo: "Números gerados",
      series: [{ nome: "Números", valores: [0, 1200, 0, 300] }],
    }),
    painel({ id: "descargas", titulo: "Descargas", series: [{ nome: "pdf", valores: [0, 0, 0, 0] }] }),
    painel({
      id: "paginas_vistas",
      titulo: "Páginas vistas",
      series: [{ nome: "Pessoas", valores: [2, 2, 2, 2] }],
    }),
    painel({
      id: "paises",
      grupo: "Público",
      titulo: "Países",
      rotulos: "pais",
      series: [
        { nome: "PT", valores: [2, 2, 2, 2] },
        { nome: "??", valores: [0, 1, 0, 0] },
      ],
    }),
    painel({
      id: "cpu",
      grupo: "Sistema",
      titulo: "CPU",
      tipo: "linhas",
      unidade: " %",
      agregado: "media",
      series: [
        { nome: "Média", valores: [null, 10, 30, null] },
        { nome: "Máxima", valores: [null, 40, 90, null], agregado: "max" },
      ],
    }),
  ],
};

let pedidos: string[] = [];

beforeEach(() => {
  pedidos = [];
  vi.stubGlobal(
    "fetch",
    vi.fn((entrada: RequestInfo | URL) => {
      const url = String(entrada);
      pedidos.push(url);
      if (url.startsWith("/api/admin/evolucao")) {
        const dias = Number(new URL(url, "http://x").searchParams.get("dias"));
        const historico = dias > 90 ? { origem: "historico", dias_com_dados: 4 } : {};
        return Promise.resolve(
          new Response(JSON.stringify({ ...EVOLUCAO, dias, ...historico }), { status: 200 }),
        );
      }
      return Promise.resolve(new Response("{}", { status: 404 }));
    }),
  );
});
afterEach(() => vi.unstubAllGlobals());

describe("a vista «Evolução diária»", () => {
  it("pede 30 dias com o fuso do browser e mostra os grupos, os destaques e os painéis", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    expect(await screen.findByTestId("evolucao-grupo-Utilização")).toBeInTheDocument();
    expect(pedidos[0]).toBe(`/api/admin/evolucao?dias=30&fuso=${-new Date().getTimezoneOffset()}`);
    expect(screen.getByTestId("evolucao-grupo-Público")).toBeInTheDocument();
    expect(screen.getByTestId("evolucao-grupo-Sistema")).toBeInTheDocument();
    const destaques = within(screen.getByTestId("evolucao-destaques"));
    expect(destaques.getByText("Sessões")).toBeInTheDocument();
    expect(destaques.getByText("Números gerados")).toBeInTheDocument();
    expect(destaques.getByText("1.5 k")).toBeInTheDocument(); // 1200 + 300 números no período
    const sessoes = within(screen.getByTestId("evolucao-sessoes"));
    expect(sessoes.getByText("10", { selector: "strong" })).toBeInTheDocument(); // 1 + 1 + 3 + 5
    expect(sessoes.getByText(/▲ 300 % face à 1.ª metade/)).toBeInTheDocument(); // (3+5) contra (1+1)
    expect(sessoes.getByRole("img")).toHaveAttribute(
      "aria-label",
      expect.stringContaining("Sessões 10 no total"),
    );
  });

  it("um painel sem registos diz-o em vez de desenhar um gráfico vazio", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    const vazio = await screen.findByTestId("evolucao-descargas");
    expect(within(vazio).getByText(/Ainda sem registos/)).toBeInTheDocument();
    expect(within(vazio).queryByRole("img")).toBeNull();
  });

  it("os países aparecem por extenso e a média/o pico ignoram os dias sem dados", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    const paises = await screen.findByTestId("evolucao-paises");
    expect(within(paises).getByText(/Portugal \(PT\)/)).toBeInTheDocument();
    expect(within(paises).getByText("Desconhecido")).toBeInTheDocument();
    const cpu = within(screen.getByTestId("evolucao-cpu"));
    expect(cpu.getByText("20 %")).toBeInTheDocument(); // a média de 10 e 30, sem os dias vazios (e não a soma das séries)
    expect(cpu.getByText("90 %")).toBeInTheDocument(); // a série «Máxima» resume-se pelo pico
    expect(cpu.getByText("média")).toBeInTheDocument();
    expect(cpu.getByText("pico")).toBeInTheDocument();
  });

  it("os robôs não entram no total das sessões e as percentagens usam o resumo do período inteiro", async () => {
    const comRobos: Evolucao = {
      ...EVOLUCAO,
      robos_incluidos_ate: "2027-01-13",
      paineis: [
        painel({
          id: "sessoes",
          titulo: "Sessões abertas",
          series: [
            { nome: "Sessões", valores: [1, 1, 3, 5] },
            { nome: "Robôs", valores: [600, 0, 0, 76] },
          ],
        }),
        {
          ...painel({
            id: "funil",
            titulo: "Do pedido à descarga (%)",
            tipo: "linhas",
            unidade: " %",
            series: [],
          }),
          agregado: "media",
          series: [
            { nome: "Sessões que geraram", valores: [100, 0, null, 50], agregado: "media", resumo: 1.6 },
          ],
        },
      ],
    };
    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.resolve(new Response(JSON.stringify(comRobos), { status: 200 }))),
    );
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    const sessoes = within(await screen.findByTestId("evolucao-sessoes"));
    expect(sessoes.getByText("10", { selector: "strong" })).toBeInTheDocument();
    expect(sessoes.getByText("total no período, sem robôs")).toBeInTheDocument();
    expect(within(screen.getByTestId("evolucao-destaques")).getByText("10")).toBeInTheDocument();
    const linhas = screen.getAllByTestId("evolucao-tabela-linha");
    expect(within(linhas[0] as HTMLElement).getByText("5")).toBeInTheDocument(); // o último dia, sem os 76 robôs
    const funil = within(screen.getByTestId("evolucao-funil"));
    expect(funil.getByText(/^1[.,]6 %$/)).toBeInTheDocument(); // e não 50 %, a média dos dias
    expect(funil.getByText("no período")).toBeInTheDocument();
    expect(screen.getByTestId("evolucao-robos")).toHaveTextContent(
      "Até 13/01/2027 os países incluíam os robôs",
    );
  });

  it("mudar o período volta a pedir a evolução com esses dias", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    await userEvent.selectOptions(await screen.findByTestId("evolucao-periodo"), "7");
    await waitFor(() => expect(pedidos.some((u) => u.startsWith("/api/admin/evolucao?dias=7&"))).toBe(true));
  });

  it("avisa quando o período é maior do que o que se guarda", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    await screen.findByTestId("evolucao-grupo-Utilização");
    expect(screen.queryByRole("note")).toBeNull();
    await userEvent.selectOptions(screen.getByTestId("evolucao-periodo"), "90");
    await waitFor(() => expect(screen.getByTestId("evolucao-intervalo")).toBeInTheDocument());
    expect(screen.queryByRole("note")).toBeNull(); // 90 dias cabem na retenção dos eventos
  });

  it("mais de 90 dias vêm do histórico permanente e a vista avisa quantos dias há gravados", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    await userEvent.selectOptions(await screen.findByTestId("evolucao-periodo"), "365");
    const aviso = await screen.findByTestId("evolucao-historico");
    expect(aviso).toHaveTextContent("histórico permanente");
    expect(aviso).toHaveTextContent("Só há 4 dias gravados");
    expect(pedidos.some((u) => u.startsWith("/api/admin/evolucao?dias=365&"))).toBe(true);
  });

  it("marca nos gráficos o dia em que chegou uma versão e explica a marca", async () => {
    const original = fetch;
    vi.stubGlobal(
      "fetch",
      vi.fn(async (entrada: RequestInfo | URL, init?: RequestInit) => {
        const r = await original(entrada, init);
        const corpo = (await r.json()) as Evolucao;
        return new Response(
          JSON.stringify({ ...corpo, versoes: [{ dia: "2027-01-14", versao: "3.57.0" }] }),
          { status: 200 },
        );
      }),
    );
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    await screen.findByTestId("evolucao-grupo-Utilização");
    expect(screen.getByTestId("evolucao-legenda-versoes")).toBeInTheDocument();
    const marcas = screen.getAllByTestId("grafico-versao");
    expect(marcas.length).toBeGreaterThan(0);
    expect(marcas[0]).toHaveTextContent("Versão 3.57.0");
  });

  it("sem versões na janela não aparece legenda nem marcas", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    await screen.findByTestId("evolucao-grupo-Utilização");
    expect(screen.queryByTestId("evolucao-legenda-versoes")).toBeNull();
    expect(screen.queryAllByTestId("grafico-versao")).toHaveLength(0);
  });

  it("a tabela de registos mostra os dias do mais recente para o mais antigo", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    const tabela = await screen.findByTestId("evolucao-tabela-registos");
    const linhas = within(tabela).getAllByTestId("evolucao-tabela-linha");
    expect(linhas).toHaveLength(4);
    expect(within(linhas[0] as HTMLElement).getByText(DIAS[3] as string)).toBeInTheDocument();
    expect(within(linhas[3] as HTMLElement).getByText(DIAS[0] as string)).toBeInTheDocument();
    // dia mais recente (2027-01-15): sessões=5, gerações=2, números=300, descargas=0, páginas vistas=2
    expect(
      within(linhas[0] as HTMLElement)
        .getAllByRole("cell")
        .map((c) => c.textContent),
    ).toEqual(["5", "2", "300", "0", "2", "—"]);
    expect(screen.queryByTestId("evolucao-tabela-paginacao")).toBeNull(); // só 4 dias: cabem numa página
  });

  it("pagina a tabela de registos quando há mais de 20 dias, sem perder a ordem mais-recente-primeiro", async () => {
    const lista = Array.from({ length: 25 }, (_, i) => {
      const d = new Date(Date.UTC(2027, 1, 1 + i));
      return d.toISOString().slice(0, 10);
    });
    const evolucao25: Evolucao = {
      ...EVOLUCAO,
      dias: 25,
      dias_lista: lista,
      paineis: EVOLUCAO.paineis.map((p) => ({
        ...p,
        series: p.series.map((s, i) => ({
          ...s,
          valores: lista.map((_, d) => (i === 0 ? d + 1 : 0)),
        })),
      })),
    };
    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.resolve(new Response(JSON.stringify(evolucao25), { status: 200 }))),
    );
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    const tabela = await screen.findByTestId("evolucao-tabela-registos");
    expect(within(tabela).getAllByTestId("evolucao-tabela-linha")).toHaveLength(20);
    expect(within(tabela).getByText(lista[24] as string)).toBeInTheDocument(); // o mais recente, na 1.ª página
    expect(within(tabela).queryByText(lista[4] as string)).toBeNull(); // o mais antigo fica na 2.ª página
    expect(screen.getByTestId("evolucao-tabela-pagina")).toHaveTextContent("Página 1 de 2");
    expect(screen.getByTestId("evolucao-tabela-anterior")).toBeDisabled();

    const seguinte = screen.getByTestId("evolucao-tabela-seguinte");
    expect(seguinte).toBeEnabled();
    await userEvent.click(seguinte);
    expect(screen.getByTestId("evolucao-tabela-pagina")).toHaveTextContent("Página 2 de 2");
    expect(
      within(screen.getByTestId("evolucao-tabela-registos")).getAllByTestId("evolucao-tabela-linha"),
    ).toHaveLength(5);
    expect(screen.getByText(lista[0] as string)).toBeInTheDocument();
    expect(seguinte).toBeDisabled();

    await userEvent.click(screen.getByTestId("evolucao-tabela-anterior"));
    expect(screen.getByTestId("evolucao-tabela-pagina")).toHaveTextContent("Página 1 de 2");
  });

  it("mudar o período volta a pôr a tabela de registos na 1.ª página", async () => {
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    await screen.findByTestId("evolucao-tabela-registos");
    await userEvent.selectOptions(screen.getByTestId("evolucao-periodo"), "7");
    await waitFor(() => expect(pedidos.some((u) => u.startsWith("/api/admin/evolucao?dias=7&"))).toBe(true));
    expect(screen.queryByTestId("evolucao-tabela-paginacao")).toBeNull(); // continua a caber numa página
  });

  it("sem sessão (404) avisa o painel para voltar a pedir a palavra-passe", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.resolve(new Response("{}", { status: 404 }))),
    );
    const aoSair = vi.fn();
    render(<AdminEvolucao aoSairDaSessao={aoSair} />);
    await waitFor(() => expect(aoSair).toHaveBeenCalled());
  });

  it("um erro do servidor mostra um aviso e não parte a página", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.resolve(new Response("{}", { status: 500 }))),
    );
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    expect(await screen.findByRole("alert")).toHaveTextContent(/Não foi possível carregar a evolução/);
  });
});

describe("funções da evolução", () => {
  it("a tendência compara a segunda metade com a primeira", () => {
    expect(tendencia([1, 1, 3, 5])).toBe(300);
    expect(tendencia([4, 4, 2, 2])).toBe(-50);
    expect(tendencia([0, 0, 0, 0])).toBe(0);
    expect(tendencia([0, 0, 3, 3])).toBeNull(); // não há com que comparar
    expect(tendencia([5])).toBeNull();
  });

  it("o CSV tem uma linha por série, vírgula decimal, país por extenso e BOM", () => {
    const e: Evolucao = {
      ...EVOLUCAO,
      paineis: [
        painel({
          id: "x",
          titulo: "Com; ponto e vírgula",
          series: [{ nome: 'Aspas "a"', valores: [1.5, null, 3, 0] }],
        }),
        painel({
          id: "paises",
          titulo: "Países",
          rotulos: "pais",
          series: [{ nome: "PT", valores: [1, 2, 3, 4] }],
        }),
      ],
    };
    const linhas = paraCsv(e).replace("﻿", "").trim().split("\r\n");
    expect(paraCsv(e).startsWith("﻿")).toBe(true);
    expect(linhas[0]).toBe("Grupo;Painel;Série;2027-01-12;2027-01-13;2027-01-14;2027-01-15");
    expect(linhas[1]).toBe('Utilização;"Com; ponto e vírgula";"Aspas ""a""";1,5;;3;0');
    expect(linhas[2]).toBe("Utilização;Países;Portugal (PT);1;2;3;4");
  });

  it("as cores têm significado fixo para certo, erro, aviso e outros", () => {
    expect(corDaSerie("Concluída", 0)).toBe("var(--ok)");
    expect(corDaSerie("Falhou", 1)).toBe("var(--erro)");
    expect(corDaSerie("Erros do servidor (5xx)", 2)).toBe("var(--erro)");
    expect(corDaSerie("Erros do cliente (4xx)", 0)).toBe("var(--aviso)");
    expect(corDaSerie("Outros", 3)).toBe("var(--suave)");
    expect(corDaSerie("pt", 0)).not.toBe(corDaSerie("en", 1));
  });

  it("o gráfico desenha uma barra por série e dia com valor, e diz que hoje está incompleto", async () => {
    const { container } = render(
      <GraficoDiario
        titulo="T"
        dias={DIAS}
        tipo="barras"
        series={[
          { nome: "A", cor: "red", valores: [1, 0, 2, 3] },
          { nome: "B", cor: "blue", valores: [0, 0, 1, 0] },
        ]}
      />,
    );
    expect(container.querySelectorAll("rect[style*='fill']")).toHaveLength(4); // A: 3 dias com valor; B: 1
    expect(screen.getByRole("img")).toHaveAttribute("aria-label", expect.stringContaining("A 6 no total"));
  });
});

describe("as abas do painel", () => {
  it("a vista «Evolução diária» esconde a visão geral e volta a mostrá-la", async () => {
    const estado = {
      versao: "3.49.0",
      agora: 1_800_000_000,
      arranque: 1_799_990_000,
      dados_desde: 1_799_990_000,
      dados_efemeros: false,
      base_de_dados: { tipo: "postgres", erro: false, intervalo_min: 60 },
      sistema: {
        cpu: 1,
        cpu_nucleos: 1,
        mem_servidor_mb: 1,
        mem_motor_mb: 1,
        mem_contentor_mb: 1,
        mem_limite_mb: null,
        mem_no_contentor: false,
        disco_usado_mb: 1,
        disco_livre_mb: 1,
        sessoes_ativas: 0,
        geracao_em_curso: false,
        motor_vivo: true,
        motor_reinicios: 0,
        python: "3",
        plataforma: "x",
      },
      limites: {},
      proxy: {
        pedidos: 0,
        ips_distintos: 0,
        privados_pct: null,
        xff_pct: null,
        pais_pct: null,
        veredicto: "sem_dados",
      },
      acordado: {
        ativo: false,
        cada_min: 10,
        chamadas: 0,
        falhas: 0,
        ultima_em: null,
        ultima_ok: null,
        ultimo_ms: 0,
      },
      intervalos: ["1h", "6h"],
    };
    vi.stubGlobal(
      "fetch",
      vi.fn((entrada: RequestInfo | URL) => {
        const url = String(entrada);
        const corpo = url.startsWith("/api/admin/estado")
          ? estado
          : url.startsWith("/api/admin/evolucao")
            ? EVOLUCAO
            : null;
        if (!corpo) return new Promise<Response>(() => {}); // dados, erros e SEO ficam por responder: só interessam as abas
        return Promise.resolve(new Response(JSON.stringify(corpo), { status: 200 }));
      }),
    );
    render(<Admin />);
    const aba = await screen.findByTestId("admin-vista-evolucao");
    expect(screen.getByTestId("admin-vista-geral")).toHaveAttribute("aria-pressed", "true");
    expect(screen.queryByTestId("admin-evolucao")).toBeNull();
    await userEvent.click(aba);
    expect(await screen.findByTestId("admin-evolucao")).toBeInTheDocument();
    expect(aba).toHaveAttribute("aria-pressed", "true");
    expect(screen.queryByTestId("admin-intervalo")).toBeNull(); // o intervalo é da visão geral
    expect(screen.queryByText("Agora")).toBeNull();
    await userEvent.click(screen.getByTestId("admin-vista-geral"));
    expect(screen.queryByTestId("admin-evolucao")).toBeNull();
    expect(await screen.findByTestId("admin-intervalo")).toBeInTheDocument();
  });
});

describe("o período da evolução", () => {
  it("uma resposta atrasada de outro período não substitui a do escolhido", async () => {
    let soltar = () => {};
    vi.stubGlobal(
      "fetch",
      vi.fn(async (entrada: RequestInfo | URL) => {
        const dias = Number(new URL(String(entrada), "http://x").searchParams.get("dias"));
        if (dias === 7)
          await new Promise<void>((r) => {
            soltar = r;
          });
        return new Response(JSON.stringify({ ...EVOLUCAO, dias }));
      }),
    );
    render(<AdminEvolucao aoSairDaSessao={() => {}} />);
    const periodo = await screen.findByTestId("evolucao-periodo");
    await userEvent.selectOptions(periodo, "7");
    await userEvent.selectOptions(periodo, "90");
    await waitFor(() => expect(screen.getByTestId("evolucao-intervalo")).toHaveTextContent("(90 dias)"));
    await act(async () => soltar());
    expect(screen.getByTestId("evolucao-intervalo")).toHaveTextContent("(90 dias)");
  });
});
