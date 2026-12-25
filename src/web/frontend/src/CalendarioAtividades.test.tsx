import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import type { PedidoCalendario } from "./api";
import { inicial } from "./atividades";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
const previas = () => servidor.pedidos.filter((p) => p.url === "/api/calendario/previa.png");
const ultimo = () => previas().at(-1)?.corpo as PedidoCalendario;

beforeEach(() => {
  localStorage.clear();
  servidor = new ServidorFalso();
  servidor.instalar();
  URL.createObjectURL = vi.fn(() => "blob:previa");
  URL.revokeObjectURL = vi.fn();
  window.history.pushState({}, "", "/calendario-de-atividades");
  montar();
});

const montar = () =>
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );

describe("o calendário de atividades", () => {
  it("abre com três dias e uma atividade, e mostra logo a pré-visualização", async () => {
    expect(await screen.findByTestId("calendario-previa")).toBeInTheDocument();
    const p = ultimo();
    expect(p.dias.map((d) => d.semana)).toEqual([4, 5, 6]);
    expect(p.atividades).toHaveLength(1);
    await waitFor(() => expect(document.title).toContain("Calendário de atividades")); // vem de outro pedido (/api/titulos)
  });

  it("acrescentar uma atividade, escolher os dias e o local vai no pedido; duas no mesmo local avisam", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.type(screen.getByTestId("calendario-atividade-0-local"), "Palco");
    await u.click(screen.getByTestId("calendario-mais-atividade"));
    await u.type(screen.getByTestId("calendario-atividade-1-nome"), "Concerto");
    await u.type(screen.getByTestId("calendario-atividade-1-inicio"), "11:00");
    await u.type(screen.getByTestId("calendario-atividade-1-local"), "palco");
    await u.click(screen.getByTestId("calendario-atividade-1-dia-1"));
    // a 1.ª (10:00–12:00) e a nova (11:00) estão as duas no palco à sexta e ao sábado: um aviso por dia
    expect(await screen.findAllByTestId("calendario-sobreposicao")).toHaveLength(2);
    await waitFor(() =>
      expect(ultimo().atividades[1]).toMatchObject({ nome: "Concerto", dias: [0, 1], local: "palco" }),
    );
  });

  it("tirar um dia tira-o das atividades", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.click(screen.getByTestId("calendario-dia-0-remover"));
    await waitFor(() => expect(ultimo().dias.map((d) => d.semana)).toEqual([5, 6]));
    expect(ultimo().atividades[0]?.dias).toEqual([0]);
  });

  it("um calendário que o servidor recusa mostra o aviso e desliga o PDF", async () => {
    servidor.calendarioErro = "«25:00» não é uma hora válida";
    const u = userEvent.setup();
    await u.type(await screen.findByTestId("calendario-atividade-0-inicio"), "x");
    expect(await screen.findByTestId("calendario-erro")).toHaveTextContent("25:00");
    expect(screen.getByTestId("calendario-pdf")).toBeDisabled();
  });

  it("a disposição e o formato vão no pedido e o PDF descarrega-se", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.selectOptions(screen.getByTestId("calendario-disposicao"), "grelha");
    await u.selectOptions(screen.getByTestId("calendario-formato"), "A3");
    await waitFor(() => expect(ultimo()).toMatchObject({ disposicao: "grelha", formato: "A3" }));
    await u.click(screen.getByTestId("calendario-pdf"));
    await waitFor(() => expect(servidor.pedidos.some((p) => p.url === "/api/calendario/pdf")).toBe(true));
  });

  it("escolher «Manhã» em vez de hora exata esconde os campos de hora e limpa-os no pedido", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.click(screen.getByTestId("calendario-atividade-0-manha"));
    expect(screen.queryByTestId("calendario-atividade-0-inicio")).not.toBeInTheDocument();
    await waitFor(() =>
      expect(ultimo().atividades[0]).toMatchObject({ periodo: "manha", inicio: "", fim: "" }),
    );
    await u.click(screen.getByTestId("calendario-atividade-0-hora-exata"));
    expect(await screen.findByTestId("calendario-atividade-0-inicio")).toBeInTheDocument();
    await waitFor(() => expect(ultimo().atividades[0]).toMatchObject({ periodo: "" }));
  });

  it("marcar um dia como «não conta» tira as atividades desse dia e desliga a caixa na atividade", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.click(screen.getByTestId("calendario-dia-1-nao-conta"));
    expect(screen.getByTestId("calendario-atividade-0-dia-1")).toBeDisabled();
    await waitFor(() => expect(ultimo().atividades[0]?.dias).toEqual([0]));
    await waitFor(() => expect(ultimo().dias[1]).toMatchObject({ conta: false }));
  });
});

describe("«Acrescentar dia» (#423)", () => {
  const fuso = process.env.TZ;
  afterEach(() => {
    vi.useRealTimers();
    if (fuso === undefined) delete process.env.TZ;
    else process.env.TZ = fuso;
  });
  const datas = () => ultimo().dias.map((d) => d.data);

  it("às 21h30 em Nova Iorque os dias com data começam hoje, não amanhã", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    process.env.TZ = "America/New_York";
    vi.setSystemTime(new Date("2026-12-25T02:30:00Z")); // 24/12 às 21h30
    await u.click(screen.getByTestId("calendario-com-datas"));
    await waitFor(() => expect(datas()).toEqual(["2026-12-24", "2026-12-25", "2026-12-26"]));
  });

  it("com datas fora de ordem, o dia novo é o seguinte à data mais tardia", async () => {
    const u = userEvent.setup();
    const dia = (data: string) => ({ semana: 0, data, titulo: "", conta: true });
    const rascunho = {
      ...inicial("Calendário", "Atividade"),
      dias: [dia("2026-06-13"), dia("2026-06-11"), dia("2026-06-12")],
    };
    cleanup();
    localStorage.setItem("rifas.calendario", JSON.stringify(rascunho));
    montar();
    await u.click(await screen.findByTestId("calendario-mais-dia"));
    await waitFor(() => expect(datas()).toEqual(["2026-06-13", "2026-06-11", "2026-06-12", "2026-06-14"]));
  });

  it("na semana tipo com os 7 dias usados o botão desativa-se e diz porquê", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    const botao = screen.getByTestId("calendario-mais-dia");
    for (let i = 0; i < 4; i++) await u.click(botao);
    expect(botao).toBeDisabled();
    expect(botao).toHaveAccessibleDescription(/7 dias da semana/);
    await waitFor(() => expect(ultimo().dias.map((d) => d.semana)).toEqual([4, 5, 6, 0, 1, 2, 3]));
  });

  it("com datas, o botão não passa dos 14 dias", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.click(screen.getByTestId("calendario-com-datas"));
    const botao = screen.getByTestId("calendario-mais-dia");
    for (let i = 0; i < 15; i++) await u.click(botao);
    expect(botao).toBeDisabled();
    await waitFor(() => expect(new Set(datas()).size).toBe(14));
    expect(datas()).toHaveLength(14);
  });
});

describe("mudar de língua sem mexer", () => {
  it("o título e a atividade de partida seguem a língua e «Recomeçar» não pergunta", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.selectOptions(screen.getByTestId("lingua"), "en");
    await waitFor(() => expect(screen.getByTestId("calendario-titulo")).toHaveValue("Activity calendar"));
    expect(screen.getByTestId("calendario-atividade-0-nome")).toHaveValue("Activity");
    await u.click(screen.getByTestId("calendario-recomecar"));
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    expect(localStorage.getItem("rifas.calendario")).toBeNull();
  });
});

describe("«Recomeçar»", () => {
  it("sem alterações não pergunta; com alterações pede confirmação e cancelar não apaga nada", async () => {
    const u = userEvent.setup();
    await screen.findByTestId("calendario-previa");
    await u.click(screen.getByTestId("calendario-recomecar"));
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    const local = screen.getByTestId("calendario-atividade-0-local");
    await u.type(local, "Palco");
    await u.click(screen.getByTestId("calendario-recomecar"));
    await u.click(await screen.findByTestId("dialogo-cancelar"));
    expect(local).toHaveValue("Palco");
    await u.click(screen.getByTestId("calendario-recomecar"));
    await u.click(await screen.findByTestId("dialogo-ok"));
    expect(screen.getByTestId("calendario-atividade-0-local")).toHaveValue("");
  });
});
