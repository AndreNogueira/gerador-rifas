import { createServer } from "node:http";
import type { AddressInfo } from "node:net";
import { expect, test } from "@playwright/test";
import { abrirOpcoes } from "./ajuda";
import { medirContraste } from "./ajuda-contraste";

test.describe("páginas, sorteio e PWA", () => {
  test("o português do Brasil abre em /pt-br, com o vocabulário de lá, lang pt-BR e o seletor nesse valor", async ({
    page,
  }) => {
    await page.goto("/pt-br/tutorial");
    await expect(page.locator("html")).toHaveAttribute("lang", "pt-BR");
    await expect(page.getByTestId("lingua")).toHaveValue("pt-br");
    await expect(page.locator("body")).toContainText(/arquivo|tela|baixar/i); // o vocabulário do Brasil (espera pelo tutorial)
    await expect(page.locator("body")).not.toContainText(/ficheiro|ecrã|descarregar/i); // e nada de Portugal
  });

  test("o comprovativo do bilhete (#508): a imagem faz-se no browser, descarrega-se e cabe a 320 px em alemão", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 320, height: 700 });
    await page.goto("/de/criar");
    await abrirOpcoes(page);
    await page.getByTestId("abrir-mensagem-comprador").click();
    await expect(page.getByTestId("comprovativo-fazer")).toBeDisabled();
    await page.getByTestId("msg-comprador-numero").fill("0047");
    await page.getByTestId("msg-comprador-nome").fill("Maria");
    const pedidos: string[] = [];
    page.on("request", (r) => {
      if (/^https?:/.test(r.url())) pedidos.push(r.url());
    });
    await page.getByTestId("comprovativo-fazer").click();
    const img = page.getByTestId("comprovativo-previa");
    await expect(img).toHaveJSProperty("naturalWidth", 1080);
    await expect(img).not.toHaveAttribute("alt", /Maria/);
    expect(pedidos.filter((u) => /0047|Maria/.test(u))).toEqual([]); // nada vai ao servidor
    const [png] = await Promise.all([
      page.waitForEvent("download"),
      page.getByTestId("comprovativo-descarregar").click(),
    ]);
    expect(png.suggestedFilename()).toBe("comprovativo-do-bilhete.png");
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320);
  });

  test("o preçário: escolher a ocasião, escrever preços, ver a pré-visualização e descarregar o PDF e a imagem", async ({
    page,
  }) => {
    await page.goto("/precario");
    await page.getByTestId("precario-ocasiao").selectOption("festa_popular");
    await page.getByTestId("precario-preco-agua").fill("1,5");
    await page.getByTestId("precario-pais").selectOption("BR");
    await expect(page.getByTestId("precario-moeda")).toHaveValue("BRL");
    await expect(page.getByTestId("precario-previa-img")).toBeVisible(); // desenhada pelo servidor (PNG a sério)
    const [pdf] = await Promise.all([
      page.waitForEvent("download"),
      page.getByTestId("precario-pdf").click(),
    ]);
    expect(pdf.suggestedFilename()).toBe("precario.pdf");
    const [img] = await Promise.all([
      page.waitForEvent("download"),
      page.getByTestId("precario-imagem").click(),
    ]);
    expect(img.suggestedFilename()).toBe("precario.png");
    await page.getByTestId("precario-formato").selectOption("A6x4"); // cartões de mesa: 4 por folha A4
    await expect(page.getByTestId("precario-orientacao")).toBeDisabled();
    await expect(page.getByTestId("precario-previa-img")).toBeVisible();
    await expect(page.getByTestId("precario-erro")).toHaveCount(0);
    await page.getByTestId("precario-formato").selectOption("A4");
    await page.getByTestId("precario-tamanhos").check(); // dois tamanhos: o segundo preço e os rótulos
    await page.getByTestId("precario-preco2-agua").fill("2,5");
    await page.getByTestId("precario-rotulo-1").fill("Média");
    await expect(page.getByTestId("precario-previa-img")).toBeVisible();
    await expect(page.getByTestId("precario-erro")).toHaveCount(0);
    await page.getByTestId("precario-tamanhos").uncheck();
    await page.getByTestId("precario-icone-agua").click(); // as imagens à escolha do artigo: troca-se a imagem e o PDF continua a desenhar-se
    await page.getByTestId("precario-icone-agua-4").click();
    await expect(page.getByTestId("precario-icone-agua-4")).toHaveAttribute("aria-pressed", "true");
    await expect(page.getByTestId("precario-previa-img")).toBeVisible();
    await expect(page.getByTestId("precario-erro")).toHaveCount(0);
    // um combo de dois artigos de secções diferentes: entra em «Menus e combos» e a pré-visualização continua a desenhar-se
    await page.getByTestId("precario-combo-artigo-1").selectOption("agua");
    await page.getByTestId("precario-combo-artigo-2").selectOption("bolo");
    await page.getByTestId("precario-combo-juntar").click();
    await expect(page.getByTestId("precario-previa-img")).toBeVisible();
    await expect(page.getByTestId("precario-erro")).toHaveCount(0);
    // etiquetas de levantamento: a zona de cada secção, as cópias e a 1.ª folha desenhada pelo servidor
    await page.getByTestId("etiquetas-zona-bebidas").fill("Bar");
    await page.getByTestId("etiquetas-copias").fill("3");
    await page.getByTestId("etiquetas-ver").click();
    await expect(page.getByTestId("etiquetas-previa")).toBeVisible();
    const [etiquetas] = await Promise.all([
      page.waitForEvent("download"),
      page.getByTestId("etiquetas-pdf").click(),
    ]);
    expect(etiquetas.suggestedFilename()).toBe("etiquetas.pdf");
    // cores à escolha e logótipo (um PNG de 8 x 8 px): vão no pedido e a pré-visualização continua a desenhar-se
    await page.getByTestId("precario-cor-0").fill("#0a3d62");
    await page.getByTestId("precario-logo").setInputFiles({
      name: "logo.png",
      mimeType: "image/png",
      buffer: Buffer.from(
        "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAIAAABLbSncAAAAFElEQVR4nGM8YWPDgA0wYRUdtBIA/xQBUEfB7b0AAAAASUVORK5CYII=",
        "base64",
      ),
    });
    await page.getByTestId("precario-logo-lugar").selectOption("rodape");
    await expect(page.getByTestId("precario-logo-mini")).toBeVisible();
    await expect(page.getByTestId("precario-previa-img")).toBeVisible();
    await expect(page.getByTestId("precario-erro")).toHaveCount(0);
    await page.getByTestId("precario-logo-tirar").click();
    await page.getByTestId("precario-cores-repor").click();
    // uma foto própria (um PNG de 8 x 8 px): reduz-se no browser, vai no pedido e a pré-visualização continua a desenhar-se
    const png = Buffer.from(
      "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAIAAABLbSncAAAAFElEQVR4nGM8YWPDgA0wYRUdtBIA/xQBUEfB7b0AAAAASUVORK5CYII=",
      "base64",
    );
    await page
      .getByTestId("precario-foto-agua")
      .setInputFiles({ name: "agua.png", mimeType: "image/png", buffer: png });
    await expect(page.getByTestId("precario-foto-tirar-agua")).toBeVisible();
    await expect(page.getByTestId("precario-previa-img")).toBeVisible();
    await expect(page.getByTestId("precario-erro")).toHaveCount(0);
    await page.getByTestId("precario-meu-nome").fill("Bolo da avó");
    await page.getByTestId("precario-meu-juntar").click();
    await expect(page.getByTestId("precario-erro")).toHaveCount(0);
  });

  test("os vales de fichas: com uma moeda inventada, criar os vales leva ao gerador com o template do vale", async ({
    page,
  }) => {
    await page.goto("/precario");
    await expect(page.getByTestId("vales")).toHaveCount(0); // sem moeda inventada não há vales
    await page.getByTestId("precario-inventada").check();
    await page.getByTestId("precario-inv-nome").fill("fichas");
    await expect(page.getByTestId("vales-previa")).toBeVisible(); // o vale desenhado pelo servidor (PNG a sério)
    await page.getByTestId("vales-quantidade").fill("2");
    await page.getByTestId("vales-nota").fill("Só na festa");
    await expect(page.getByTestId("vales-erro")).toHaveCount(0);
    await page.getByTestId("vales-criar").click();
    await expect(page).toHaveURL(/\/criar$/); // a ferramenta (desde o B5b; "/" passou a ser a landing)
    await expect(page.getByTestId("estado-template")).toContainText("✔"); // o template do vale ficou na sessão, com 1 rifa (o vale)
    await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
    await expect(page.getByTestId("papel")).toBeVisible(); // um só vale: aparece o painel da folha (o QR e as séries são os de sempre)
  });

  test("o sorteio dá os números de referência e a ligação repete-o", async ({ page }) => {
    await page.goto("/sorteio");
    await page.getByTestId("sorteio-n").fill("3");
    await page.getByTestId("sorteio-semente").fill("semente-um");
    await page.getByTestId("sorteio-sortear").click();
    await expect(page.getByTestId("sorteio-resultado").locator("li")).toHaveText(["29", "38", "74"]); // os vetores de tests/test_sorteio.py
    const ligacao = page.url();
    expect(ligacao).toContain("s=semente-um");
    await page.goto(ligacao);
    await expect(page.getByTestId("sorteio-resultado").locator("li")).toHaveText(["29", "38", "74"]);
  });

  test("a imagem do sorteio sai em PNG do tamanho certo, sem pedidos ao servidor, e a lista fica no aparelho (#511)", async ({
    page,
  }) => {
    await page.goto("/sorteio");
    await page.getByTestId("sorteio-n").fill("3");
    await page.getByTestId("sorteio-semente").fill("semente-um");
    const pedidos: string[] = [];
    page.on("request", (r) => {
      // as miniaturas do cartão do vencedor são ficheiros do site; o que não pode haver é um pedido à API nem um envio
      if (r.method() !== "GET" || new URL(r.url()).pathname.startsWith("/api/")) pedidos.push(r.url());
    });
    await page.getByTestId("sorteio-sortear").click();
    for (const [formato, altura] of [
      ["quadrado", 1080],
      ["vertical", 1920],
    ] as const) {
      await page.getByTestId(`sorteio-imagem-${formato}`).check();
      await page.getByTestId("sorteio-imagem-fazer").click();
      const tamanho = await page
        .getByTestId("sorteio-imagem-previa")
        .evaluate((e: HTMLImageElement) => e.decode().then(() => [e.naturalWidth, e.naturalHeight]));
      expect(tamanho).toEqual([1080, altura]);
      const descarga = page.waitForEvent("download");
      await page.getByTestId("sorteio-imagem-descarregar").click();
      expect((await descarga).suggestedFilename()).toBe(`sorteio-${formato}.png`);
    }
    expect(pedidos).toEqual([]);
    await page.goto("/sorteio");
    await expect(page.getByTestId("sorteio-feito-0")).toContainText("29, 38, 74");
    await page.getByTestId("sorteio-feito-0-abrir").click();
    await expect(page.getByTestId("sorteio-resultado").locator("li")).toHaveText(["29", "38", "74"]);
  });

  test("o sorteio em ecrã inteiro faz-se só com o teclado, cabe em 1280×720 e sai com Esc", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 1280, height: 720 });
    await page.goto("/sorteio");
    await page.getByTestId("sorteio-n").fill("2");
    await page.getByTestId("sorteio-semente").fill("semente-um");
    await page.getByTestId("sorteio-palco").press("Enter");
    await expect(page.getByTestId("palco-vencedor")).toHaveText("29", { timeout: 10_000 }); // contagem e números a rodar
    await expect(page.getByTestId("palco-avancar")).toBeFocused();
    await expect(page.getByTestId("sorteio-resultado")).toHaveCount(0);
    const cheio = () => page.evaluate(() => !!document.fullscreenElement);
    expect(await cheio()).toBe(true);
    await expect(page.getByTestId("palco-vencedor")).toBeInViewport({ ratio: 1 });
    await page.keyboard.press("Escape");
    await expect(page.getByTestId("palco")).toHaveCount(0);
    await expect(page.getByTestId("sorteio-palco")).toBeFocused();
    expect(await cheio()).toBe(false);
    await expect(page.getByTestId("sorteio-resultado")).toHaveCount(0); // ficou a meio: a página não o mostra
    await page.keyboard.press("Enter");
    await expect(page.getByTestId("palco")).toBeVisible();
    for (const _ of [1, 2, 3, 4]) await page.keyboard.press("Space"); // salta, próximo, salta, ver todos
    await expect(page.getByTestId("palco-todos").locator("strong")).toHaveText(["29", "38"]);
    await page.keyboard.press("Enter");
    await expect(page.getByTestId("palco")).toHaveCount(0);
    expect(await cheio()).toBe(false);
    await expect(page.getByTestId("sorteio-resultado").locator("li")).toHaveText(["29", "38"]);
  });

  test("sortear nomes: a roleta para no nome já calculado, nada sai do browser e a ligação só leva os nomes a pedido (#510)", async ({
    page,
  }) => {
    const nomes = ["Ana", "Bruno", "Carla", "Diogo", "Eva", "Filipe", "Gabriela", "Hugo"];
    const pedidos: string[] = [];
    let ligacao = "";
    // ler a área de transferência a sério pede uma janela com foco
    await page.exposeFunction("guardarLigacao", (t: string) => {
      ligacao = t;
    });
    await page.addInitScript(
      "Object.defineProperty(navigator, 'clipboard', { value: { writeText: (t) => window.guardarLigacao(t) } })",
    );
    await page.setViewportSize({ width: 1280, height: 720 });
    await page.goto("/sorteio");
    await page.getByTestId("sorteio-de-nomes").check();
    page.on("request", (r) => pedidos.push(`${r.method()} ${r.url()} ${r.postData() ?? ""}`));
    await page.getByTestId("nomes-lista").fill(nomes.join("\n"));
    await page.getByTestId("nomes-n").fill("3");
    await page.getByTestId("nomes-codigo").fill("semente-um");
    await page.getByTestId("nomes-palco").press("Enter");
    for (const [i, nome] of ["Eva", "Bruno", "Filipe"].entries()) {
      await expect(page.getByTestId("palco-vencedor")).toHaveText(nome, { timeout: 10_000 });
      await expect(page.getByTestId("palco-vencedor")).toBeInViewport({ ratio: 1 });
      // o nome debaixo do ponteiro, medido no ecrã: o centro do texto cuja fatia está em cima
      const emCima = await page.getByTestId("roleta").evaluate((r) => {
        const c = r.getBoundingClientRect();
        const alto = (t: Element) => {
          const b = t.getBoundingClientRect();
          return Math.hypot(b.x + b.width / 2 - (c.x + c.width / 2), b.y + b.height / 2 - c.y);
        };
        return [...r.querySelectorAll("text")].sort((a, b) => alto(a) - alto(b))[0]?.textContent;
      });
      expect(emCima).toBe(nome);
      await page.keyboard.press("Enter");
      if (i < 2) await expect(page.getByTestId("roleta")).toHaveAttribute("data-gira", "true");
    }
    await page.keyboard.press("Enter"); // fecha a lista do fim
    await expect(page.getByTestId("nomes-resultado").locator("li")).toHaveText(["Eva", "Bruno", "Filipe"]);
    const copiada = async () => {
      ligacao = "";
      await page.getByTestId("nomes-copiar").click();
      await expect.poll(() => ligacao).toContain("#nomes=");
      await page.getByRole("dialog").getByRole("button").click(); // «Ligação copiada»
      return ligacao;
    };
    const semNomes = await copiada();
    await page.getByTestId("nomes-na-ligacao").check();
    const comNomes = await copiada();
    expect(pedidos.filter((p) => !p.startsWith("GET") || nomes.some((n) => p.includes(n)))).toEqual([]);
    await page.goto("/");
    await page.goto(semNomes);
    await expect(page.getByTestId("nomes-posicoes")).toContainText("5, 2, 6");
    await expect(page.getByTestId("nomes-resultado")).toHaveCount(0);
    await page.goto("/");
    await page.goto(comNomes);
    await expect(page.getByTestId("nomes-resultado").locator("li")).toHaveText(["Eva", "Bruno", "Filipe"]);
  });

  test("amigo secreto: cada pessoa vê o seu par pela ligação, quem organiza não vê nenhum e nada sai do browser (#519)", async ({
    page,
  }) => {
    const nomes = ["Ana", "Bruno", "Carla", "Diogo", "Eva"];
    const pedidos: string[] = [];
    const ligacoes: string[] = [];
    await page.exposeFunction("guardarLigacao", (t: string) => {
      ligacoes.push(t);
    });
    await page.addInitScript(() => {
      const guardar = (window as unknown as { guardarLigacao: (t: string) => Promise<void> }).guardarLigacao;
      Object.defineProperty(navigator, "clipboard", { value: { writeText: guardar } });
    });
    await page.goto("/sorteio?grupos");
    page.on("request", (r) => pedidos.push(`${r.method()} ${r.url()} ${r.postData() ?? ""}`));
    await page.getByTestId("grupos-lista").fill(nomes.join("\n"));
    await page.getByTestId("grupos-amigo").check();
    await page.getByTestId("regra-quem").selectOption("Ana");
    await page.getByTestId("regra-nao").selectOption("Bruno");
    await page.getByTestId("regra-juntar").click();
    await page.getByTestId("grupos-sortear").click();
    const botoes = page.getByTestId("amigo-copiar");
    await expect(botoes).toHaveCount(5);
    await expect(page.getByTestId("grupos-saida")).toHaveCount(0);
    for (let i = 0; i < 5; i++) {
      await botoes.nth(i).click();
      await expect.poll(() => ligacoes.length).toBe(i + 1);
      await page.getByRole("dialog").getByRole("button").click();
    }
    // só o tamanho do ecrã (`/api/ecra`, em todas as páginas) sai por POST
    const indevidos = () =>
      pedidos.filter(
        (p) => nomes.some((n) => p.includes(n)) || (!p.startsWith("GET") && !p.includes("/api/ecra ")),
      );
    expect(indevidos()).toEqual([]);
    const calhou: string[] = [];
    for (const [i, ligacao] of ligacoes.entries()) {
      await page.goto("/");
      await page.goto(ligacao);
      await expect(page.getByTestId("amigo-para")).toContainText(nomes[i] as string);
      await expect(page.getByTestId("amigo-resultado")).toBeEmpty();
      await page.getByTestId("amigo-ver").click();
      calhou.push((await page.locator(".amigo-calhou").textContent()) as string);
    }
    expect([...calhou].sort()).toEqual(nomes);
    expect(calhou.every((a, i) => a !== nomes[i])).toBe(true);
    expect(calhou[0]).not.toBe("Bruno");
    expect(calhou[1]).not.toBe("Ana");
    expect(indevidos()).toEqual([]);
  });

  test("a calculadora de rentabilidade: lucro, ponto de equilíbrio e aviso de prejuízo, tudo ao vivo", async ({
    page,
  }) => {
    await page.goto("/calculadora-de-rifa");
    await page.getByTestId("calc-custo-premios").fill("150");
    await page.getByTestId("calc-outros-custos").fill("50");
    await page.getByTestId("calc-preco-bilhete").fill("2");
    await page.getByTestId("calc-n-bilhetes").fill("200");
    await expect(page.getByTestId("calc-receita-total")).toHaveAttribute("data-valor", "40000"); // 2€ × 200 = 400,00€
    await expect(page.getByTestId("calc-lucro-total")).toHaveAttribute("data-valor", "20000");
    await expect(page.getByTestId("calc-equilibrio")).toHaveAttribute("data-valor", "100"); // 200€ / 2€
    await expect(page.getByTestId("calc-aviso")).toHaveCount(0);
    await page.getByTestId("calc-n-bilhetes").fill("50"); // só 50 bilhetes a 2€ não cobre os 200€ de custos
    await expect(page.getByTestId("calc-lucro-total")).toHaveAttribute("data-valor", "-10000");
    await expect(page.getByTestId("calc-aviso")).toBeVisible();
    await page.getByTestId("calc-preco-bilhete").fill("0");
    await expect(page.getByTestId("calc-equilibrio")).toHaveText("—");
  });

  test("os comentários: deixar um (anónimo) e vê-lo na lista, sem IP nem país; os botões estão à vista", async ({
    page,
    request,
  }) => {
    await page.goto("/");
    await page.getByTestId("nav-burger").click();
    await expect(page.getByTestId("burger-reportar")).toBeVisible();
    await page.getByTestId("burger-comentarios").click();
    await page.getByTestId("comentarios-escrever").click();
    await page.getByTestId("opiniao-texto").fill("Comentário do teste e2e, muito útil.");
    await page.getByTestId("opiniao-enviar").click();
    await expect(page.getByTestId("comentario-enviado")).toBeVisible();
    await page.getByTestId("comentario-ver").click();
    const c = page.getByTestId("comentario").first();
    await expect(c).toContainText("Comentário do teste e2e");
    await expect(c).toContainText("Anónimo(a)");
    const api = await (await request.get("/api/comentarios")).text();
    expect(api).not.toMatch(/127\.0\.0\.1|"ip"/); // a página pública nunca devolve o IP
  });

  test("reportar problema sem o GitHub ligado avisa e não deixa abrir; o painel dos comentários não existe sem sessão", async ({
    page,
    request,
  }) => {
    await page.goto("/reportar-problema");
    await expect(page.getByTestId("problema-inativo")).toBeVisible();
    await expect(page.getByTestId("problema-abrir")).toBeDisabled();
    expect(
      (
        await request.post("/api/problemas", { data: { resumo: "x".repeat(20), descricao: "y".repeat(20) } })
      ).status(),
    ).toBe(503);
    expect((await request.get("/api/admin/comentarios")).status()).toBe(404);
  });

  test("changelog, termos e privacidade abrem; o rodapé liga-os", async ({ page }) => {
    await page.goto("/");
    await page.getByRole("link", { name: "Changelog" }).click();
    await expect(page.getByRole("heading", { level: 1 })).toHaveText("Changelog");
    await expect(page.getByTestId(/^versao-/).first()).toBeVisible();
    await page.getByRole("link", { name: "Termos" }).click();
    await expect(page.getByTestId("pagina-termos")).toContainText("Versão provisória");
    await page.getByRole("link", { name: "Privacidade" }).click();
    await expect(page.getByTestId("pagina-privacidade")).toContainText("RGPD");
  });

  test("o changelog, os termos e a privacidade aparecem na língua escolhida (resumo traduzido e aviso do português)", async ({
    page,
  }) => {
    await page.goto("/changelog");
    await expect(page.getByTestId("changelog-resumo")).toHaveCount(0); // em português é o completo
    await page.getByTestId("lingua").selectOption("ja");
    await expect(page.getByTestId("changelog-resumo")).toContainText("ポルトガル語");
    await expect(page.getByTestId(/^versao-/).first()).toContainText("バージョン");
    await page.getByRole("link", { name: "利用規約" }).click();
    await expect(page.getByTestId("pagina-termos")).toContainText("ポルトガル語版が優先");
    await expect(page).toHaveTitle(/利用規約 \| /);
    await page.getByTestId("lingua").selectOption("en");
    await expect(page.getByTestId("pagina-termos")).toContainText("the Portuguese one prevails");
  });

  test("cada língua tem o seu URL: o HTML já vem na língua, a interface segue o URL e o seletor muda-o", async ({
    page,
    request,
  }) => {
    // para quem não corre JavaScript (robôs): título, canónico e hreflang na língua do URL
    const html = await (await request.get("/ja/tutorial")).text();
    expect(html).toContain('<html lang="ja"');
    expect(html).toContain('<link rel="canonical" href="http://127.0.0.1:8123/ja/tutorial" />');
    expect(html).toContain('hreflang="x-default" href="http://127.0.0.1:8123/tutorial"');
    // no browser: a língua do URL ganha à do browser (pt-PT) e as ligações levam o prefixo
    await page.goto("/ja/tutorial");
    await expect(page.getByTestId("lingua")).toHaveValue("ja");
    await expect(page).toHaveTitle(/チュートリアル/);
    // o sorteio vive dentro do grupo «Ferramentas» (desde o B5c), visível ou já dentro do hambúrguer
    const botaoFerramentas = page.getByTestId("nav-ferramentas");
    if (await botaoFerramentas.isVisible()) {
      await botaoFerramentas.click();
    } else {
      await page.getByTestId("nav-burger").click();
    }
    await expect(page.getByRole("link", { name: "抽選" })).toHaveAttribute("href", "/ja/sorteio");
    await page.getByRole("link", { name: "抽選" }).click();
    await expect(page).toHaveURL(/\/ja\/sorteio$/);
    // mudar de língua muda o prefixo; o português fica sem ele
    await page.getByTestId("lingua").selectOption("en");
    await expect(page).toHaveURL(/\/en\/sorteio$/);
    await page.getByTestId("lingua").selectOption("pt");
    await expect(page).toHaveURL(/127\.0\.0\.1:8123\/sorteio$/);
    // um URL com prefixo desconhecido é 404 a sério
    expect((await request.get("/xx/tutorial")).status()).toBe(404);
  });

  test("o tutorial tem um tópico com vídeo por funcionalidade e o vídeo carrega a sério", async ({
    page,
  }) => {
    await page.goto("/tutorial?p=11");
    await expect(page.getByTestId("topico")).toContainText("Galeria de desenhos");
    const video = page.getByTestId("video-topico");
    await expect(video).toBeVisible();
    await expect
      .poll(() => video.evaluate((v: HTMLVideoElement) => v.videoWidth), { timeout: 20_000 })
      .toBe(1280);
    expect(await video.evaluate((v: HTMLVideoElement) => v.duration)).toBeGreaterThan(8);
    await page.goto("/tutorial?p=3");
    await expect(page.getByTestId("video-topico")).toHaveCount(0); // os tópicos de base não têm vídeo próprio
  });

  test("uma página que não existe é um 404 a sério e o painel sem token não revela nada", async ({
    request,
    page,
  }) => {
    expect((await request.get("/nao-existe")).status()).toBe(404);
    expect((await request.get("/api/admin/estado")).status()).toBe(404);
    expect((await request.get("/api/sessoes/xxx")).status()).toBe(404);
    const resposta = await page.goto("/isto-nao-existe");
    expect(resposta?.status()).toBe(404); // o próprio pedido da página, não só a API
    await expect(page.getByTestId("pagina-404")).toBeVisible();
    await expect(page.getByTestId("nome")).toHaveCount(0); // o gerador não aparece escondido por baixo
    await page.getByRole("link", { name: /Voltar/ }).click();
    await expect(page).toHaveURL("/criar"); // o «Voltar» leva à ferramenta, nunca à landing
  });

  test("o service worker instala-se e guarda só a casca da versão atual", async ({ page }) => {
    const versao = ((await (await page.request.get("/health")).json()) as { versao: string }).versao;
    await page.goto("/");
    await page.evaluate(() => navigator.serviceWorker.ready);
    const nomes = await page.evaluate(() => caches.keys());
    expect(nomes).toContain(`rifas-casca-${versao}`);
    const guardados = await page.evaluate(
      async (v) => (await (await caches.open(`rifas-casca-${v}`)).keys()).map((r) => new URL(r.url).pathname),
      versao,
    );
    expect(guardados).toContain("/");
    expect(guardados.some((p) => p.startsWith("/api/sessoes") || p === "/health")).toBe(false); // nunca a geração nem a API
  });

  test("a página de verificação do QR recusa um código inventado", async ({ page }) => {
    const r = await page.goto("/V/AAAA.BBBB");
    expect(r?.status()).toBe(404);
    await expect(page.locator("main")).toContainText("inválido");
  });
});

test("o calendário de atividades a 1440 px: um dia por linha, campos da mesma altura e rádios do tema (#273)", async ({
  page,
}) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto("/calendario-de-atividades");
  await page.getByTestId("calendario-mais-dia").click();
  await page.getByTestId("calendario-mais-dia").click();
  const caixa = async (testid: string) => {
    const r = await page.getByTestId(testid).boundingBox();
    if (!r) throw new Error(testid);
    return r;
  };
  for (const i of [0, 1, 2]) {
    const campos = [
      await caixa(`calendario-dia-${i}-semana`),
      await caixa(`calendario-dia-${i}-titulo`),
      await caixa(`calendario-dia-${i}-remover`),
    ];
    for (const c of campos) {
      expect(Math.abs(c.y - (campos[0]?.y ?? 0))).toBeLessThan(2);
      expect(Math.abs(c.height - (campos[0]?.height ?? 0))).toBeLessThan(2);
    }
    const marca = await caixa(`calendario-dia-${i}-nao-conta`);
    const meio = marca.y + marca.height / 2;
    expect(meio).toBeGreaterThan(campos[0]?.y ?? 0);
    expect(meio).toBeLessThan((campos[0]?.y ?? 0) + (campos[0]?.height ?? 0));
  }
  const alturas = await Promise.all(
    ["inicio", "fim", "local"].map(async (c) => (await caixa(`calendario-atividade-0-${c}`)).height),
  );
  const nome = (await caixa("calendario-atividade-0-nome")).height;
  for (const a of alturas) expect(Math.abs(a - nome)).toBeLessThan(2);
  const cor = await page
    .getByTestId("calendario-atividade-0-manha")
    .evaluate((e) => getComputedStyle(e).accentColor);
  expect(cor).not.toBe("auto");
});

test("o sorteio noutro site: só a página reduzida abre lá dentro, e não guarda nada (#512)", async ({
  page,
  context,
  baseURL,
}) => {
  await context.grantPermissions(["clipboard-read", "clipboard-write"], { origin: baseURL });
  await page.goto("/sorteio");
  await page.getByTestId("sorteio-n").fill("3");
  await page.getByTestId("sorteio-semente").fill("semente-um");
  await page.getByTestId("sorteio-sortear").click();
  await page.getByTestId("sorteio-site").click();
  await page.getByTestId("sorteio-site-copiar").click();
  await expect(page.getByTestId("sorteio-site-copiado")).toHaveText("Código HTML copiado.");
  const codigo = await page.getByTestId("sorteio-site-codigo").inputValue();
  await context.clearCookies();

  // o site da associação: outro servidor, noutro domínio («localhost» e não «127.0.0.1»), com o código colado e três páginas que não pode mostrar
  const proibidas = ["/sorteio", "/en/sorteio-incorporado", "/sorteio-incorporado/"];
  const outro = createServer((_, r) => {
    r.setHeader("Content-Type", "text/html; charset=utf-8");
    const outras = proibidas.map((c, i) => `<iframe name="nao${i}" src="${baseURL}${c}"></iframe>`).join("");
    r.end(`<!doctype html><h1>A minha associação</h1>${codigo}${outras}`);
  });
  await new Promise<void>((pronto) => outro.listen(0, "localhost", pronto));
  try {
    const visitante = await context.newPage();
    // qualquer leitura ou escrita no aparelho, em qualquer das molduras, fica anotada
    await visitante.addInitScript(() => {
      const w = window as unknown as { usos: string[] };
      w.usos = [];
      const vigiar = (alvo: object, nome: string) => {
        const d = Object.getOwnPropertyDescriptor(alvo, nome);
        Object.defineProperty(alvo, nome, {
          configurable: true,
          get() {
            w.usos.push(nome);
            return d?.get?.call(this);
          },
          set(v) {
            w.usos.push(`${nome}=`);
            d?.set?.call(this, v);
          },
        });
      };
      for (const n of ["localStorage", "sessionStorage", "indexedDB", "caches"]) vigiar(window, n);
      vigiar(Document.prototype, "cookie");
      vigiar(Navigator.prototype, "serviceWorker");
    });
    const pedidos: string[] = [];
    visitante.on("request", (r) => {
      if (r.frame().url().includes("/sorteio-incorporado?")) pedidos.push(`${r.method()} ${r.url()}`);
    });
    await visitante.goto(`http://localhost:${(outro.address() as AddressInfo).port}/`);
    const dentro = visitante.frameLocator('iframe[title="Sorteio"]');
    await expect(dentro.getByTestId("incorporado-resultado").locator("li")).toHaveText(["29", "38", "74"]);
    await visitante.waitForLoadState("networkidle");
    const moldura = visitante.frames().find((f) => f.url().includes("/sorteio-incorporado?"));
    expect(await moldura?.evaluate(() => (window as unknown as { usos: string[] }).usos)).toEqual([]);
    expect(await context.cookies()).toEqual([]);
    expect(pedidos.filter((p) => !p.startsWith(`GET ${baseURL}/`))).toEqual([]);
    expect(
      pedidos.filter((p) => p.includes("/api/")).every((p) => /\/api\/(linguas|textos\/pt)$/.test(p)),
    ).toBe(true);
    for (const i of proibidas.keys()) {
      await expect.poll(() => visitante.frame(`nao${i}`)?.url()).toMatch(/^chrome-error:/); // o browser recusou-a
      await expect(visitante.frameLocator(`[name=nao${i}]`).locator("#raiz")).toHaveCount(0);
    }
    // confirmar abre a página completa, noutro separador
    const [nova] = await Promise.all([
      context.waitForEvent("page"),
      dentro.getByTestId("incorporado-conferir").click(),
    ]);
    await expect(nova.getByTestId("sorteio-resultado").locator("li")).toHaveText(["29", "38", "74"]);
  } finally {
    outro.close();
    outro.closeAllConnections();
  }
});

test("a página reduzida do sorteio a 320 px, em alemão, russo e grego, cabe e lê-se em claro e em escuro (#512)", async ({
  page,
}) => {
  await page.setViewportSize({ width: 320, height: 640 });
  for (const modo of ["light", "dark"] as const) {
    await page.emulateMedia({ colorScheme: modo, reducedMotion: "reduce" });
    for (const lingua of ["de", "ru", "el"])
      for (const resto of ["", `&de=1&ate=100&n=3&s=drand%3A5000000%3A${"ab".repeat(32)}`]) {
        await page.goto(`/sorteio-incorporado?lingua=${lingua}${resto}`);
        await expect(page.getByTestId(resto ? "incorporado-resultado" : "incorporado-sortear")).toBeVisible();
        const caso = `${lingua} ${modo} ${resto}`;
        const medidas = await page.evaluate(() => ({
          sobra: document.documentElement.scrollWidth - window.innerWidth,
          baixos: [...document.querySelectorAll("a, button, input")]
            .filter((e) => e.getBoundingClientRect().height < 44)
            .map((e) => e.outerHTML),
        }));
        expect(medidas.sobra, caso).toBeLessThanOrEqual(0);
        expect(medidas.baixos, caso).toEqual([]);
        expect((await medirContraste(page)).falhas, caso).toEqual([]);
      }
  }
});
