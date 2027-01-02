import { cleanup, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, onTestFinished, vi } from "vitest";
import { App } from "./App";
import type { Sessao, Trabalho } from "./api";
import { ProvedorI18n } from "./i18n";
import { ServidorFalso, TEXTOS } from "./servidor-falso";

let servidor: ServidorFalso;

function abrir() {
  render(
    <ProvedorI18n>
      <App />
    </ProvedorI18n>,
  );
}
const t = (id: string) => screen.getByTestId(id);
const ficheiro = (nome: string, tipo = "application/pdf") => new File(["%PDF-1.4 x"], nome, { type: tipo });

async function carregarTemplateEAlgarismos() {
  await userEvent.upload(t("upload-template"), ficheiro("Rifa Natal.pdf"));
  await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
  await userEvent.upload(t("upload-algarismos"), ficheiro("digitos.png", "image/png"));
  await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("digitos.png"));
}

const gerando = (extra: Partial<Trabalho> = {}): Trabalho => ({
  estado: "a_gerar",
  texto: "A gerar…",
  cor: "suave",
  feitas: 0,
  total: 0,
  registo: [],
  proximo: 0,
  erro: "",
  entrega: null,
  ...extra,
});

beforeEach(() => {
  localStorage.clear();
  window.history.pushState(null, "", "/criar"); // a ferramenta (desde o B5b; "/" passou a ser a landing)
  servidor = new ServidorFalso().instalar();
});
afterEach(() => vi.unstubAllGlobals());

describe("sessão", () => {
  it("cria uma sessão, guarda-lhe o id e retoma-a ao recarregar", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(localStorage.getItem("rifas.sessao")).toBe("sessao1"));
    expect(servidor.chamadas("POST", /\/api\/sessoes$/)).toHaveLength(1);
    document.body.innerHTML = "";
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() =>
      expect(servidor.chamadas("GET", /\/api\/sessoes\/sessao1\?desde=0$/).length).toBeGreaterThan(0),
    );
    expect(servidor.chamadas("POST", /\/api\/sessoes$/)).toHaveLength(1); // não criou outra
  });

  it("se o servidor perdeu a sessão com ficheiros, cria outra e avisa no passo 1, sem janela (issue #268)", async () => {
    localStorage.setItem("rifas.sessao", "antiga");
    localStorage.setItem("rifas.sessao.ficheiros", "1");
    abrir();
    expect(await screen.findByTestId("sessao-perdida")).toHaveTextContent("A sessão expirou.");
    await waitFor(() => expect(localStorage.getItem("rifas.sessao")).toBe("sessao1"));
    expect(screen.queryByTestId("dialogo-texto")).not.toBeInTheDocument();
    expect(localStorage.getItem("rifas.sessao.ficheiros")).toBeNull();
    await userEvent.upload(t("upload-template"), ficheiro("a.pdf"));
    await waitFor(() => expect(screen.queryByTestId("sessao-perdida")).not.toBeInTheDocument());
    expect(localStorage.getItem("rifas.sessao.ficheiros")).toBe("1"); // só um sim/não: nunca o nome
  });

  it("uma sessão vazia que expirou troca-se por outra em silêncio, ao abrir e a meio (issue #268)", async () => {
    localStorage.setItem("rifas.sessao", "antiga");
    abrir();
    await screen.findByTestId("upload-template");
    await waitFor(() => expect(localStorage.getItem("rifas.sessao")).toBe("sessao1"));
    servidor.sessoes.clear(); // meia hora depois, o servidor já não a tem
    await userEvent.upload(t("upload-template"), ficheiro("a.pdf"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes")); // à primeira
    expect(localStorage.getItem("rifas.sessao")).toBe("sessao2");
    expect(screen.queryByTestId("dialogo-texto")).not.toBeInTheDocument();
    expect(screen.queryByTestId("sessao-perdida")).not.toBeInTheDocument();
  });

  it("uma ação numa sessão que se perdeu com ficheiros avisa numa janela e no passo 1", async () => {
    abrir();
    await screen.findByTestId("upload-template");
    await carregarTemplateEAlgarismos();
    servidor.sessoes.clear();
    await userEvent.type(t("nome"), "A");
    await userEvent.click(t("gerar"));
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("A sessão expirou.");
    expect(t("sessao-perdida")).toBeInTheDocument();
    await waitFor(() => expect(localStorage.getItem("rifas.sessao")).toBe("sessao2"));
  });

  it.each([
    "/",
    "/rifas-para-escolas",
    "/como-fazer",
    "/perguntas-frequentes",
    "/termos",
    "/sorteio",
    "/calculadora-de-rifa",
  ])(
    "%s não pede sessão nem abre janelas, com a sessão expirada e o servidor cheio (issue #268)",
    async (caminho) => {
      localStorage.setItem("rifas.sessao", "antiga");
      localStorage.setItem("rifas.sessao.ficheiros", "1");
      const deSessao: string[] = [];
      vi.stubGlobal(
        "fetch",
        vi.fn((url: string, init?: RequestInit) => {
          if (!url.startsWith("/api/sessoes")) return servidor.manejar(url, init);
          deSessao.push(url);
          const cheio = init?.method === "POST";
          return servidor.responder({ detail: "x", tipo: "aviso" }, cheio ? 503 : 404);
        }),
      );
      window.history.pushState(null, "", caminho);
      abrir();
      await screen.findByText("v3.0.0"); // o rodapé só aparece depois de o servidor responder
      await new Promise((r) => setTimeout(r, 100));
      expect(screen.queryByTestId("dialogo-texto")).not.toBeInTheDocument();
      expect(deSessao).toEqual([]);
    },
  );

  it("sem rede ao abrir: a primeira ação cria a sessão e segue com o pedido; sem rede, diz porquê (issue #301)", async () => {
    let rede = false;
    vi.stubGlobal(
      "fetch",
      vi.fn((url: string, init?: RequestInit) =>
        !rede && url.startsWith("/api/sessoes")
          ? Promise.reject(new TypeError("Failed to fetch"))
          : servidor.manejar(url, init),
      ),
    );
    abrir();
    // ao entrar ninguém pediu nada: o motivo vê-se no passo 1, sem janela (issue #317)
    expect(await screen.findByTestId("sessao-por-abrir")).toHaveTextContent("Sem ligação ao servidor.");
    expect(screen.queryByTestId("dialogo-texto")).not.toBeInTheDocument();
    // ainda sem rede: escolher um ficheiro mostra o erro habitual (antes não acontecia nada)
    await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("a.pdf"));
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("Sem ligação ao servidor.");
    await userEvent.click(t("dialogo-ok"));
    rede = true;
    await userEvent.upload(t("upload-template"), ficheiro("a.pdf"));
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
    expect(servidor.chamadas("POST", /\/api\/sessoes$/)).toHaveLength(1);
    expect(screen.queryByTestId("dialogo-texto")).not.toBeInTheDocument();
    expect(screen.queryByTestId("sessao-por-abrir")).not.toBeInTheDocument();
  });

  it("duas ações seguidas sem sessão partilham o mesmo pedido: só se cria uma (issue #301)", async () => {
    let soltar = () => {};
    const porta = new Promise<void>((r) => {
      soltar = r;
    });
    vi.stubGlobal(
      "fetch",
      vi.fn(async (url: string, init?: RequestInit) => {
        if (url === "/api/sessoes") await porta;
        return servidor.manejar(url, init);
      }),
    );
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await userEvent.upload(await screen.findByTestId("upload-template"), ficheiro("a.pdf"));
    await userEvent.upload(t("upload-algarismos"), ficheiro("digitos.png", "image/png"));
    soltar();
    await waitFor(() => expect(t("estado-template")).toHaveTextContent("5 bilhetes"));
    await waitFor(() => expect(t("estado-algarismos")).toHaveTextContent("digitos.png"));
    expect(servidor.chamadas("POST", /\/api\/sessoes$/)).toHaveLength(1);
  });

  it("pede ao servidor na língua escolhida (X-Lingua) e volta a pedir o estado quando ela muda", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await userEvent.selectOptions(t("lingua"), "en");
    expect(await screen.findByRole("heading", { name: "Raffle Generator" })).toBeInTheDocument();
    await waitFor(() =>
      expect(servidor.chamadas("GET", /sessao1\?desde=0/).some((p) => p.lingua === "en")).toBe(true),
    );
  });
});

describe("carregar ficheiros", () => {
  it("mostra o estado do template e dos algarismos e o visor com o template", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    // os <input type="file"> escondidos têm o mesmo rótulo do botão visível que lhes dá o clique, não só este
    // (o atributo "hidden" tira-os da árvore de acessibilidade do browser, mas algumas ferramentas leem o atributo direto do DOM)
    expect(t("upload-template")).toHaveAttribute("aria-label", expect.stringContaining("Canva"));
    expect(t("upload-algarismos")).toHaveAttribute("aria-label", expect.stringContaining("PNG"));
    await carregarTemplateEAlgarismos();
    expect(servidor.chamadas("PUT", /template$/)[0]?.nome).toBe("Rifa Natal.pdf");
    expect(t("titulo-visor")).toHaveTextContent("Modelo");
    expect(t("visor")).toHaveAttribute("src", "/api/sessoes/sessao1/modelo.pdf#view=FitH");
    expect(t("previa")).toBeEnabled();
    expect(t("gerar")).toBeEnabled();
  });

  it("o título do passo 2 só diz «(obrigatório)» enquanto o campo está vazio", async () => {
    // em pt os dois títulos são iguais (#280); distinguem-se aqui para se ver qual dos dois o cartão usa
    const pt = TEXTOS.pt as Record<string, string>;
    const original = pt.c2_titulo as string;
    pt.c2_titulo = "Letra dos números (obrigatório)";
    onTestFinished(() => {
      pt.c2_titulo = original;
    });
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    expect(screen.getByRole("region", { name: "Letra dos números (obrigatório)" })).toBeInTheDocument();
    await carregarTemplateEAlgarismos();
    expect(screen.queryByRole("region", { name: "Letra dos números (obrigatório)" })).not.toBeInTheDocument();
    expect(screen.getByRole("region", { name: "Letra dos números (0 a 9)" })).toBeInTheDocument();
  });

  it("B11.3: o 1.º passo mostra o aviso da licença, sem guardar nenhuma resposta", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    expect(t("aviso-licenca")).toHaveTextContent("câmara municipal");
  });

  it("sem template os botões de pré-visualizar e gerar estão desativados", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() =>
      expect(t("estado-template")).toHaveTextContent(
        "Carregue o PDF do seu modelo ou escolha um desenho pronto.",
      ),
    );
    expect(t("previa")).toBeDisabled();
    expect(t("gerar")).toBeDisabled();
  });

  it("um template recusado mostra a mensagem completa num diálogo", async () => {
    servidor.respostaTemplate = (s, nome) => ({
      ...s,
      template: {
        nome,
        estado: "erro",
        texto: "✖ Não consegui abrir o PDF.",
        detalhe: `Não consegui abrir o PDF do template:\n«${nome}»`,
      },
    });
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await userEvent.upload(t("upload-template"), ficheiro("mau.pdf"));
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("«mau.pdf»");
    expect(t("estado-template")).toHaveTextContent("✖ Não consegui abrir o PDF.");
    await userEvent.click(t("dialogo-ok"));
    await waitFor(() => expect(screen.queryByTestId("dialogo-texto")).not.toBeInTheDocument());
  });

  it("um template de uma só rifa mostra o painel da folha", async () => {
    servidor.respostaTemplate = (s, nome) => ({
      ...s,
      template: { nome, estado: "ok", texto: "✔ Template com 1 rifa", detalhe: "" },
      info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true },
    });
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    expect(screen.queryByTestId("papel")).not.toBeInTheDocument();
    await userEvent.upload(t("upload-template"), ficheiro("uma.pdf"));
    expect(await screen.findByTestId("papel")).toBeInTheDocument();
    expect(screen.getByTestId("margem")).toHaveValue("5");
  });

  it("os algarismos do desenho passam a ser os do template novo", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await userEvent.clear(t("algarismos"));
    await userEvent.type(t("algarismos"), "7");
    await userEvent.upload(t("upload-template"), ficheiro("a.pdf"));
    await waitFor(() => expect(t("algarismos")).toHaveValue("4"));
  });
});

describe("formulário", () => {
  it("recalcula o resumo no servidor quando se escreve", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("resumo")).toHaveTextContent("1000 números"));
    await userEvent.clear(t("ate"));
    await userEvent.type(t("ate"), "50");
    await waitFor(() => expect(t("resumo")).toHaveTextContent("50 números"));
  });

  it("lembra números e modo, mas nunca o nome dos ficheiros", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("nome")).toBeInTheDocument());
    await userEvent.type(t("nome"), "Rifa Secreta");
    await userEvent.clear(t("ate"));
    await userEvent.type(t("ate"), "250");
    await userEvent.click(screen.getByRole("radio", { name: "Um único PDF" }));
    await waitFor(() => expect(localStorage.getItem("rifas.campos")).toContain("250"));
    const guardado = JSON.parse(localStorage.getItem("rifas.campos") ?? "{}");
    expect(guardado).toMatchObject({ fim: "250", modo: "unico" });
    expect(JSON.stringify(guardado)).not.toContain("Secreta");
    expect(t("max-ficheiro")).toBeDisabled(); // só conta no modo «vários»
  });
});

describe("quanto se angaria se tudo for vendido (#369)", () => {
  it("com o preço mostra a conta e a calculadora, sem refazer a pré-visualização", async () => {
    abrir();
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await waitFor(() => expect(t("titulo-visor")).toHaveTextContent("números 0001 a 0005"), {
      timeout: 5000,
    });
    expect(t("preco")).toHaveAttribute("placeholder", "1,50 €");
    expect(t("receita")).toBeEmptyDOMElement();
    expect(screen.queryByTestId("ligacao-calculadora")).not.toBeInTheDocument();
    await userEvent.type(t("preco"), "2");
    await waitFor(() => expect(t("receita")).toHaveTextContent("a 2 se vender todos."));
    expect(t("ligacao-calculadora")).toHaveAttribute("href", "/calculadora-de-rifa");
    await new Promise((r) => setTimeout(r, 1200));
    expect(servidor.chamadas("POST", /previa$/)).toHaveLength(1);
    servidor.receitaErro = "Não percebemos este valor.";
    await userEvent.type(t("preco"), "x");
    await waitFor(() => expect(t("preco")).toHaveAttribute("aria-invalid", "true"));
    expect(t("preco")).toHaveAccessibleDescription("Não percebemos este valor.");
    expect(t("gerar")).toBeEnabled(); // é opcional: não impede de gerar
  });
});

describe("erros junto ao campo (#272)", () => {
  it("um número mal escrito marca o campo, explica-se por baixo dele e é anunciado", async () => {
    abrir();
    await waitFor(() => expect(t("resumo")).toHaveTextContent("1000 números"));
    expect(t("resumo")).toHaveAttribute("role", "status");
    expect(t("de")).toHaveAccessibleDescription("1000 números");
    servidor.calculoErro = "«De» tem de ser um número inteiro.";
    servidor.calculoCampo = "inicio";
    await userEvent.clear(t("de"));
    await userEvent.type(t("de"), "abc");
    await waitFor(() => expect(t("de")).toHaveAttribute("aria-invalid", "true"));
    expect(t("de")).toHaveAccessibleDescription("«De» tem de ser um número inteiro.");
    expect(t("ate")).toHaveAttribute("aria-invalid", "false");
    expect(t("resumo")).toHaveTextContent("«De» tem de ser um número inteiro.");
  });

  it("«Gerar PDFs» sem nome leva ao campo, com o erro ao lado e sem janela; o erro sai ao escrever", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    expect(t("nome")).toHaveAttribute("aria-invalid", "false");
    for (let vez = 0; vez < 2; vez++) {
      await userEvent.click(t("gerar"));
      expect(t("nome")).toHaveFocus();
      expect(t("nome")).toHaveAttribute("aria-invalid", "true");
      expect(t("nome")).toHaveAccessibleDescription("Escreva o nome dos ficheiros (passo 4).");
    }
    expect(screen.queryByTestId("dialogo-texto")).not.toBeInTheDocument();
    expect(servidor.chamadas("POST", /gerar$/)).toHaveLength(0);
    await userEvent.type(t("nome"), "A");
    expect(t("nome")).toHaveAttribute("aria-invalid", "false");
    await userEvent.clear(t("nome"));
    expect(screen.queryByTestId("erro-nome")).not.toBeInTheDocument(); // apagar o nome não é um erro até se voltar a gerar
  });
});

describe("pré-visualizar e gerar", () => {
  it("antes de haver ficheiros, o único botão cheio é «Gerar PDFs», e não há barra (#274)", async () => {
    abrir();
    const pagina = await screen.findByTestId("inicio-mais");
    const cheios = [...(pagina.parentElement?.querySelectorAll("button, a.botao") ?? [])].filter(
      (b) =>
        !b.matches(".secundario, .texto") && !b.closest("details, dialog, .cabecalho, .topo, .aviso-cookies"),
    );
    expect(cheios.map((b) => b.getAttribute("data-testid"))).toEqual(["gerar"]);
    // dos guias só a ligação ao índice: quem está aqui já está a fazer a rifa
    expect(within(pagina).getByTestId("inicio-guias")).toHaveAttribute("href", "/como-fazer");
    expect(within(pagina).queryByTestId("outros-guias")).toBeNull();
    expect(screen.queryByTestId("progresso")).not.toBeInTheDocument();
  });

  it("só um toque da pessoa mexe no ecrã: a pré-visualização que se refaz sozinha não (#373)", async () => {
    const deslizou = vi.fn();
    HTMLElement.prototype.scrollIntoView = deslizou;
    const fora = vi
      .spyOn(HTMLElement.prototype, "getBoundingClientRect")
      .mockImplementation(() => new DOMRect(0, 5000, 300, 200));
    abrir();
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await waitFor(() => expect(t("titulo-visor")).toHaveTextContent("números 0001 a 0005"), {
      timeout: 5000,
    });
    expect(deslizou).not.toHaveBeenCalled();
    await userEvent.click(t("previa"));
    await waitFor(() => expect(deslizou).toHaveBeenCalledTimes(1));
    expect(deslizou.mock.contexts[0]).toBe(document.querySelector(".visor"));
    expect(document.querySelector(".visor")).toHaveFocus();
    fora.mockRestore();
  });

  it("recarregar um modelo com o mesmo nome refaz a pré-visualização sozinha (#593)", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    const pedidas = () => servidor.chamadas("POST", /previa$/).length;
    await waitFor(() => expect(pedidas()).toBe(1), { timeout: 5000 });
    await waitFor(() => expect(t("visor").getAttribute("src")).toContain("previa.pdf"), { timeout: 5000 });
    await userEvent.upload(t("upload-template"), ficheiro("Rifa Natal.pdf"));
    await waitFor(() => expect(pedidas()).toBe(2), { timeout: 5000 });
  });

  it("a pré-visualização aparece no visor com o título do servidor", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await userEvent.click(t("previa"));
    await waitFor(() => expect(t("titulo-visor")).toHaveTextContent("números 0001 a 0005"));
    expect(t("visor").getAttribute("src")).toContain("/previa.pdf?n=1");
    expect(servidor.chamadas("POST", /previa$/)[0]?.corpo).toMatchObject({
      inicio: "1",
      fim: "1000",
      digitos: "4",
    });
  });

  it("gera: mostra o progresso e o registo, e no fim a ligação para descarregar", async () => {
    servidor.passos = [
      gerando({ feitas: 2, total: 10, texto: "2 / 10 páginas", registo: ["A gerar «A.pdf»…"], proximo: 1 }),
      {
        ...gerando({ feitas: 10, total: 10, registo: ["✔ A.pdf: 10 páginas"], proximo: 2 }),
        estado: "ok",
        texto: "✔ 1 PDF gerado.",
        cor: "ok",
        entrega: {
          tipo: "pdf",
          nome: "A.pdf",
          ficheiros: ["A.pdf"],
          total: 1,
          url: "/api/sessoes/sessao1/descarregar",
        },
      },
    ];
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await userEvent.type(t("nome"), "A");
    await userEvent.click(t("gerar"));
    await waitFor(() => expect(t("gerar")).toHaveTextContent("Cancelar"));
    expect(t("upload-template")).toBeDisabled; // nada se carrega a meio
    await waitFor(() => expect(t("estado")).toHaveTextContent("2 / 10 páginas"));
    expect(t("progresso")).toHaveValue(0.2);
    expect(t("registo")).toHaveTextContent("A gerar «A.pdf»…");
    await waitFor(() => expect(t("estado")).toHaveTextContent("✔ 1 PDF gerado."), { timeout: 4000 });
    expect(t("registo")).toHaveTextContent("✔ A.pdf: 10 páginas");
    expect(t("gerar")).toHaveTextContent("Gerar PDFs");
    const ligacao = t("descarregar");
    expect(ligacao).toHaveAttribute("href", "/api/sessoes/sessao1/descarregar");
    expect(ligacao).toHaveTextContent("Descarregar — A.pdf");
    expect(t("imprimir-100")).toHaveTextContent("Tamanho real"); // por baixo do botão, sem o empurrar (#307)
    expect(ligacao.nextElementSibling).toBe(t("imprimir-100"));
    expect(screen.queryByTestId("progresso")).not.toBeInTheDocument(); // a barra só se vê a gerar (#274)
    for (const depois of ["registo", "exportar-csv", "copiar-ligacao", "guardados-abrir"])
      expect(ligacao.compareDocumentPosition(t(depois))).toBe(Node.DOCUMENT_POSITION_FOLLOWING);
  });

  it("depois de descarregar convida a deixar um comentário, uma só vez por aparelho, e dispensa-se", async () => {
    localStorage.removeItem("rifas.convite");
    servidor.passos = [
      {
        ...gerando({ feitas: 10, total: 10, registo: ["✔ A.pdf: 10 páginas"], proximo: 1 }),
        estado: "ok",
        texto: "✔ 1 PDF gerado.",
        cor: "ok",
        entrega: {
          tipo: "pdf",
          nome: "A.pdf",
          ficheiros: ["A.pdf"],
          total: 1,
          url: "/api/sessoes/sessao1/descarregar",
        },
      },
    ];
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await userEvent.type(t("nome"), "A");
    await userEvent.click(t("gerar"));
    const ligacao = await screen.findByTestId("descarregar", {}, { timeout: 4000 });
    expect(screen.queryByTestId("convite-comentario")).toBeNull(); // só depois de descarregar, não antes
    ligacao.addEventListener("click", (e) => e.preventDefault()); // o jsdom não navega
    await userEvent.click(ligacao);
    const convite = await screen.findByTestId("convite-comentario");
    expect(convite).toHaveAttribute("role", "status"); // um aviso, não uma janela
    expect(convite).toHaveTextContent("Gostou? Diga-nos o que achou.");
    expect(screen.getByTestId("convite-abrir")).toHaveAttribute("href", "/opiniao");
    expect(localStorage.getItem("rifas.convite")).toBe("1");
    await userEvent.click(screen.getByTestId("convite-depois"));
    expect(screen.queryByTestId("convite-comentario")).toBeNull();
    await userEvent.click(ligacao); // descarregar outra vez: já não convida
    expect(screen.queryByTestId("convite-comentario")).toBeNull();
  });

  it("quem já foi convidado neste aparelho não volta a ver o convite", async () => {
    localStorage.setItem("rifas.convite", "1");
    servidor.passos = [
      {
        ...gerando({ feitas: 10, total: 10, registo: ["✔ A.pdf: 10 páginas"], proximo: 1 }),
        estado: "ok",
        texto: "✔ 1 PDF gerado.",
        cor: "ok",
        entrega: {
          tipo: "pdf",
          nome: "A.pdf",
          ficheiros: ["A.pdf"],
          total: 1,
          url: "/api/sessoes/sessao1/descarregar",
        },
      },
    ];
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await userEvent.type(t("nome"), "A");
    await userEvent.click(t("gerar"));
    const ligacao = await screen.findByTestId("descarregar", {}, { timeout: 4000 });
    ligacao.addEventListener("click", (e) => e.preventDefault());
    await userEvent.click(ligacao);
    expect(screen.queryByTestId("convite-comentario")).toBeNull();
    localStorage.removeItem("rifas.convite");
  });

  it("cancelar pede o cancelamento ao servidor", async () => {
    servidor.passos = [gerando({ feitas: 1, total: 100 })];
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await userEvent.type(t("nome"), "A");
    await userEvent.click(t("gerar"));
    await waitFor(() => expect(t("gerar")).toHaveTextContent("Cancelar"));
    await userEvent.click(t("gerar"));
    await waitFor(() => expect(servidor.chamadas("POST", /cancelar$/)).toHaveLength(1));
    await waitFor(() => expect(t("estado")).toHaveTextContent("A cancelar…"));
    // não se desativa (perdia o foco), mas diz que não faz nada e um segundo clique não pede outra vez (#543)
    expect(t("gerar")).toHaveAttribute("aria-disabled", "true");
    await userEvent.click(t("gerar"));
    expect(servidor.chamadas("POST", /cancelar$/)).toHaveLength(1);
  });

  it("uma geração que falha mostra o erro num diálogo", async () => {
    servidor.passos = [
      gerando({ feitas: 1, total: 10 }),
      {
        ...gerando(),
        estado: "falhou",
        texto: "✖ Falhou.",
        cor: "erro",
        erro: "Erro inesperado: sem memória",
      },
    ];
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await userEvent.type(t("nome"), "A");
    await userEvent.click(t("gerar"));
    expect(await screen.findByTestId("dialogo-texto", undefined, { timeout: 4000 })).toHaveTextContent(
      "sem memória",
    );
  });

  it("um erro de rede mostra uma mensagem clara em vez de rebentar", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.reject(new TypeError("Failed to fetch"))),
    );
    await userEvent.click(t("previa"));
    expect(await screen.findByTestId("dialogo-texto")).toHaveTextContent("Sem ligação ao servidor.");
  });
});

describe("limpar tudo", () => {
  it("sem nada para perder não pergunta; com a rede cortada não toca nos campos", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("limpar")).toBeEnabled());
    await userEvent.click(t("limpar"));
    await waitFor(() => expect(servidor.chamadas("DELETE", /sessao1$/)).toHaveLength(1));
    expect(screen.queryByTestId("dialogo-texto")).toBeNull();
    await waitFor(() => expect(t("limpar")).toBeEnabled());
    await userEvent.type(t("nome"), "Rifa");
    vi.stubGlobal(
      "fetch",
      vi.fn(() => Promise.reject(new TypeError("Failed to fetch"))),
    );
    await userEvent.click(t("limpar"));
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(t("dialogo-texto")).toHaveTextContent("Sem ligação ao servidor."));
    expect(t("nome")).toHaveValue("Rifa");
  });

  it("apaga a sessão no servidor, cria outra e repõe o formulário", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("upload-template")).toBeInTheDocument());
    await carregarTemplateEAlgarismos();
    await userEvent.type(t("nome"), "Rifa");
    await userEvent.clear(t("ate"));
    await userEvent.type(t("ate"), "77");
    await userEvent.click(t("limpar"));
    await userEvent.click(await screen.findByTestId("dialogo-ok"));
    await waitFor(() => expect(servidor.chamadas("DELETE", /sessao1$/)).toHaveLength(1));
    await waitFor(() => expect(localStorage.getItem("rifas.sessao")).toBe("sessao2"));
    await waitFor(() =>
      expect(t("estado-template")).toHaveTextContent(
        "Carregue o PDF do seu modelo ou escolha um desenho pronto.",
      ),
    );
    expect(t("nome")).toHaveValue("");
    expect(t("ate")).toHaveValue("1000");
  });
});

describe("páginas", () => {
  it("a página inicial («/») é a landing, com uma chamada a «/criar» (B5b)", async () => {
    window.history.pushState(null, "", "/");
    abrir();
    await screen.findByTestId("landing");
    expect(screen.queryByTestId("nome")).not.toBeInTheDocument(); // o gerador não está aqui
    const cta = t("landing-cta");
    expect(cta).toHaveAttribute("href", "/criar");
    await userEvent.click(cta);
    await waitFor(() => expect(t("nome")).toBeInTheDocument());
    expect(window.location.pathname).toBe("/criar");
  });

  it("a landing mostra «como funciona», funcionalidades, vantagens, casos de uso ligados aos guias reais e um resumo da FAQ (issues #223/#228, #561)", async () => {
    window.history.pushState(null, "", "/");
    abrir();
    await screen.findByTestId("landing");
    expect(screen.getByText("Como funciona")).toBeInTheDocument();
    expect(screen.getByText("Tudo o que precisa para organizar a sua rifa")).toBeInTheDocument();
    const cartoes = within(t("landing-funcionalidades"));
    expect(cartoes.getByRole("link", { name: "Organizar as vendas" })).toHaveAttribute(
      "href",
      "/quadro-de-numeros",
    );
    expect(t("landing-vantagens")).toHaveTextContent("Sem marca de água");
    expect(t("landing-ferramentas")).toHaveTextContent(
      "Cartões todos diferentes e um sorteador para projetar.",
    );
    await waitFor(() => expect(t("landing-caso-escolas")).toBeInTheDocument());
    expect(t("landing-caso-escolas")).toHaveTextContent("Como fazer uma rifa para a escola");
    expect(t("landing-caso-escolas")).toHaveTextContent("Para a visita de estudo");
    await waitFor(() => expect(t("landing-faq")).toBeInTheDocument());
    expect(t("landing-faq")).toHaveTextContent("É mesmo gratuito?");
  });

  it("a landing tem imagens com dimensões fixas, só a do topo se carrega logo, e não repete os guias dos cartões (issue #247)", async () => {
    window.history.pushState(null, "", "/");
    abrir();
    const landing = await screen.findByTestId("landing");
    await waitFor(() => expect(t("landing-caso-escolas")).toBeInTheDocument());
    const imagens = [...landing.querySelectorAll("img")];
    for (const i of imagens) {
      expect(i).toHaveAttribute("width");
      expect(i).toHaveAttribute("height");
    }
    const logo = imagens.filter((i) => i.getAttribute("loading") !== "lazy");
    expect(logo.map((i) => i.getAttribute("src"))).toEqual(["/landing/folha-pt.webp"]);
    expect(logo[0]).toHaveAccessibleName("Folha com cinco bilhetes de rifa numerados de 0001 a 0005");
    expect(imagens.map((i) => i.getAttribute("src"))).toContain("/landing/passo-1-pt.webp");
    expect(imagens.every((i) => i.getAttribute("src")?.endsWith("-pt.webp"))).toBe(true); // todas na língua da página
    expect(screen.queryByTestId("indice-escolas")).not.toBeInTheDocument();
    expect(screen.queryByTestId("outros-guias")).not.toBeInTheDocument();
  });

  it("a landing mostra os outros guias só pelo título, antes das perguntas frequentes e sem repetir nenhum", async () => {
    window.history.pushState(null, "", "/");
    abrir();
    const landing = await screen.findByTestId("landing");
    const seccao = await screen.findByTestId("landing-guias");
    const faq = await screen.findByTestId("landing-faq");
    await waitFor(() => expect(within(seccao).getAllByRole("link").length).toBeGreaterThan(1));
    expect(seccao.compareDocumentPosition(faq) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
    expect(within(seccao).getByRole("link", { name: "Todos os guias" })).toHaveAttribute(
      "href",
      "/como-fazer",
    );
    for (const a of within(seccao).getAllByRole("link"))
      expect(landing.querySelectorAll(`a[href="${a.getAttribute("href")}"]`)).toHaveLength(1);
    expect(seccao.querySelector('a[href="/rifas-para-graficas"]')).toBeNull();
  });

  it("a landing tem uma secção para gráficas com ligação ao guia delas (issue #356)", async () => {
    window.history.pushState(null, "", "/");
    abrir();
    const seccao = within(await screen.findByTestId("landing-graficas"));
    expect(seccao.getByRole("heading", { name: "Para gráficas" })).toBeInTheDocument();
    expect(seccao.getByRole("link", { name: "Ver guia" })).toHaveAttribute("href", "/rifas-para-graficas");
  });

  it("a landing deixa partilhar nas redes e comentar, sem ter de abrir nenhum menu", async () => {
    window.history.pushState(null, "", "/");
    abrir();
    const zona = within(await screen.findByTestId("landing-participar"));
    for (const id of ["whatsapp", "telegram", "facebook", "email", "copiar"])
      expect(zona.getByTestId(`partilhar-${id}`)).toBeInTheDocument();
    expect(zona.getByTestId("landing-comentar")).toHaveAttribute("href", "/opiniao");
  });

  it("o «Acerca de» mostra a versão e o texto comprido do site, sem a linha das bibliotecas do Windows", async () => {
    window.history.pushState(null, "", "/sobre");
    abrir();
    await waitFor(() => expect(screen.getByTestId("sobre-texto")).toHaveTextContent("Versão 3.0.0"));
    expect(t("sobre-texto")).not.toHaveTextContent("Usa X.");
    const corpo = t("sobre-corpo");
    expect(corpo.querySelectorAll("p")).toHaveLength(3); // um parágrafo por assunto…
    expect(corpo.querySelector("p strong")).toHaveTextContent("Para quem é."); // …com o título a negrito
    expect(corpo).toHaveTextContent("Gerador de Rifas é para escolas"); // {app} preenchido
  });

  it("o «Acerca de» só diz quem o faz com RESPONSAVEL configurado no servidor", async () => {
    servidor.responsavel = "Nome de Teste";
    window.history.pushState(null, "", "/sobre");
    abrir();
    const corpo = await screen.findByTestId("sobre-corpo");
    await waitFor(() => expect(corpo).toHaveTextContent("Nome de Teste"));
    expect(corpo.querySelectorAll("p")).toHaveLength(4); // os 3 de sempre + «quem o faz»
  });

  it("o «Acerca de» só fala de donativos e de publicidade quando estão ligados (#349)", async () => {
    window.history.pushState(null, "", "/sobre");
    abrir();
    expect(await screen.findByTestId("sobre-corpo")).not.toHaveTextContent(/donativos|publicidade/);
    cleanup();
    servidor.donativoUrl = "https://exemplo.pt/doar";
    abrir();
    await waitFor(() => expect(t("sobre-corpo")).toHaveTextContent("O serviço vive de donativos."));
    expect(t("sobre-corpo")).not.toHaveTextContent("publicidade");
  });

  it("a página «API» explica a API pública v1 e liga ao Swagger real (issue #242)", async () => {
    window.history.pushState(null, "", "/api-publica");
    abrir();
    expect(await screen.findByRole("heading", { name: "API" })).toBeInTheDocument();
    expect(screen.getByText(/API pública v1/)).toBeInTheDocument();
    const docs = screen.getByRole("link", { name: "/api/v1/docs" });
    expect(docs).toHaveAttribute("href", "/api/v1/docs");
    expect(screen.getByRole("link", { name: "Para gráficas" })).toHaveAttribute(
      "href",
      "/rifas-para-graficas",
    );
  });

  it("uma rota desconhecida mostra um 404 a sério, nunca o gerador escondido", async () => {
    window.history.pushState(null, "", "/isto-nao-existe");
    abrir();
    await screen.findByTestId("pagina-404");
    expect(screen.queryByTestId("nome")).not.toBeInTheDocument(); // o campo do gerador nao esta la
    const pagina = screen.getByTestId("pagina-404"); // #312: a inicial e os guias, não só o «Voltar»
    expect(pagina.querySelector('a[href="/"]')).toHaveTextContent("Gerador de Rifas");
    expect(pagina.querySelector('a[href="/como-fazer"]')).toHaveTextContent("Como fazer uma rifa");
    expect(document.title).toBe("Página não encontrada | Gerador de Rifas");
    await userEvent.click(within(document.body).getByRole("link", { name: /Voltar/ }));
    await waitFor(() => expect(window.location.pathname).toBe("/criar")); // o «Voltar» leva à ferramenta, nunca à landing
  });

  it("navega entre o ecrã principal e as outras páginas sem perder o que está escrito", async () => {
    abrir();
    await screen.findByRole("heading", { name: "Gerador de Rifas" });
    await waitFor(() => expect(t("nome")).toBeInTheDocument());
    await userEvent.type(t("nome"), "Rifa");
    await userEvent.click(t("nav-sobre"));
    expect(await screen.findByTestId("sobre-texto")).toBeInTheDocument();
    expect(window.location.pathname).toBe("/sobre");
    await userEvent.click(within(document.body).getByRole("link", { name: /Voltar/ }));
    await waitFor(() => expect(t("nome")).toHaveValue("Rifa"));
    expect(window.location.pathname).toBe("/criar");
  });
});

describe("sessão devolvida pelo servidor", () => {
  it("o tipo Sessao tem o que o ecrã usa (guarda contra mudanças na API)", () => {
    const s: Sessao = new ServidorFalso().nova();
    expect(Object.keys(s).sort()).toEqual(
      [
        "algarismos",
        "avisos",
        "expira_em",
        "info",
        "logotipo",
        "modelo_url",
        "previa",
        "pronto",
        "sessao",
        "template",
        "tem_modelo",
        "trabalho",
      ].sort(),
    );
  });
});
