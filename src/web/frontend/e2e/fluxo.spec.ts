import { readFile } from "node:fs/promises";
import { expect, type Page, test } from "@playwright/test";
import { abrirOpcoes, fixture } from "./ajuda";

/** Carrega o template e os algarismos de exemplo e espera que a app os aceite. */
async function prepararFicheiros(page: Page) {
  await page.goto("/criar");
  await abrirOpcoes(page);
  await expect(page.getByTestId("upload-template")).toBeAttached();
  await page.getByTestId("upload-template").setInputFiles(fixture("template_exemplo.pdf"));
  await expect(page.getByTestId("estado-template")).toContainText("5 bilhetes");
  await page.getByTestId("upload-algarismos").setInputFiles(fixture("digitos_exemplo.pdf"));
  await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
}

/** Gera (um só PDF) e descarrega: devolve o nome e os bytes do ficheiro. */
async function gerarEDescarregar(page: Page, nome: string, ate = "12") {
  await page.getByTestId("ate").fill(ate);
  await page.locator('input[name="modo"][value="unico"]').check();
  await page.getByTestId("nome").fill(nome);
  await page.getByTestId("gerar").click();
  const descarregar = page.getByTestId("descarregar");
  await expect(descarregar).toBeVisible();
  const [download] = await Promise.all([page.waitForEvent("download"), descarregar.click()]);
  return { nome: download.suggestedFilename(), bytes: await readFile(await download.path()) };
}

test.describe("o gerador, de ponta a ponta", () => {
  test("a pré-visualização aparece e refaz-se sozinha, sem carregar no botão", async ({ page }) => {
    await prepararFicheiros(page);
    await expect(page.getByTestId("titulo-visor")).toContainText("0001 a 0005", { timeout: 10_000 }); // veio sozinha
    const primeira = await page.getByTestId("visor").getAttribute("src");
    await page.getByTestId("algarismos").fill("6");
    await expect(page.getByTestId("visor")).not.toHaveAttribute("src", primeira ?? "", { timeout: 10_000 }); // outro `n`: refez-se
    await expect(page.getByTestId("previa-erro")).toHaveCount(0);
  });

  test("do template ao PDF descarregado, com pré-visualização", async ({ page }) => {
    await prepararFicheiros(page);
    await page.getByTestId("ate").fill("12");
    await page.getByTestId("nome").fill("Rifa E2E");
    await page.getByTestId("previa").click();
    await expect(page.getByTestId("titulo-visor")).toContainText("0001 a 0005");
    await expect(page.getByTestId("visor")).toBeVisible();
    const f = await gerarEDescarregar(page, "Rifa E2E");
    expect(f.nome).toBe("Rifa E2E - 0001 - 0012.pdf");
    expect(f.bytes.subarray(0, 5).toString("latin1")).toBe("%PDF-");
    expect(f.bytes.length).toBeGreaterThan(5_000);
  });

  test("por pilha, a pré-visualização mostra a 1.ª folha real e segue o máximo por ficheiro", async ({
    page,
  }) => {
    await prepararFicheiros(page);
    await page.getByTestId("ate").fill("100");
    await page.getByTestId("ordem-pilha").check();
    await expect(page.getByTestId("titulo-visor")).toContainText("0001, 0021, 0041…", { timeout: 10_000 });
    await page.getByTestId("max-ficheiro").fill("50");
    await expect(page.getByTestId("titulo-visor")).toContainText("0001, 0011, 0021…", { timeout: 10_000 });
    const f = await gerarEDescarregar(page, "Pilha", "23");
    expect(f.nome).toBe("Pilha - 0001 - 0023.pdf");
  });

  test("de 2 em 2 e com sufixo, o resumo, a pré-visualização e o ficheiro param no último que existe", async ({
    page,
  }) => {
    await prepararFicheiros(page);
    await page.getByTestId("ate").fill("100");
    await page.getByTestId("passo").fill("2");
    await page.getByTestId("sufixo").fill("-A");
    await expect(page.getByTestId("resumo")).toContainText("0001-A, 0003-A… 0099-A");
    await expect(page.getByTestId("titulo-visor")).toContainText("0001-A a 00", { timeout: 10_000 });
    const f = await gerarEDescarregar(page, "Impares", "24");
    expect(f.nome).toBe("Impares - 0001 - 0023.pdf");
  });

  test("com texto no verso, cada folha traz a sua folha do verso e diz-se como imprimir", async ({
    page,
  }) => {
    await prepararFicheiros(page);
    await page.getByTestId("ate").fill("12");
    await page.getByTestId("verso").fill("Prémios até 31 de janeiro.\nContacto: 912 345 678");
    await expect(page.getByTestId("resumo")).toContainText("frente e verso: 3 folhas de papel");
    await gerarEDescarregar(page, "Verso", "12");
    await expect(page.getByTestId("imprimir-verso")).toContainText("margem comprida");
  });

  test("um nome em cada bilhete: a lista vem de um CSV e só vai às rotas que não guardam nada", async ({
    page,
  }) => {
    const comNomes: string[] = [];
    page.on("request", (r) => {
      if (/Zulmira/.test(r.postData() ?? "") || /Zulmira/.test(r.url()))
        comNomes.push(new URL(r.url()).pathname);
    });
    await prepararFicheiros(page);
    await page.getByTestId("abrir-textos").setInputFiles({
      name: "convidados.csv",
      mimeType: "text/csv",
      buffer: Buffer.from("Mesa;Nome\n1;Zulmira Silva\n1;Jo\xe3o\n2;Rui\n", "latin1"), // como o Excel em português grava
    });
    await expect(page.getByTestId("textos-coluna")).toHaveValue("1");
    await expect(page.getByTestId("textos-contagem")).toContainText("Bilhetes que saem sem texto: 997");
    await page.getByTestId("textos-ajustar").click();
    await expect(page.getByTestId("ate")).toHaveValue("3");
    await expect(page.getByTestId("textos-contagem")).toHaveCount(0);
    await expect(page.getByTestId("visor")).toHaveAttribute("src", /^blob:/, { timeout: 10_000 });
    const f = await gerarEDescarregar(page, "Convites", "3");
    expect(f.nome).toBe("Convites - 0001 - 0003.pdf");
    expect(f.bytes.subarray(0, 5).toString()).toBe("%PDF-");
    expect(comNomes.length).toBeGreaterThan(1);
    expect(comNomes.every((c) => /^\/api\/sessoes\/[^/]+\/textos\/(previa|gerar)$/.test(c))).toBe(true);
    const noBrowser = await page.evaluate(() => JSON.stringify([{ ...localStorage }, { ...sessionStorage }]));
    expect(noBrowser).not.toContain("Zulmira");
  });

  test("várias séries com saltos dão um ZIP com um PDF por série", async ({ page }) => {
    await prepararFicheiros(page);
    await page.getByTestId("ate").fill("10");
    await page.getByTestId("prefixos").fill("A-, B-");
    await page.getByTestId("saltar").fill("3");
    await page.locator('input[name="modo"][value="unico"]').check();
    await page.getByTestId("nome").fill("Series");
    await expect(page.getByTestId("resumo")).toContainText("18 números");
    await page.getByTestId("gerar").click();
    const [download] = await Promise.all([
      page.waitForEvent("download"),
      page.getByTestId("descarregar").click(),
    ]);
    expect(download.suggestedFilename()).toMatch(/\.zip$/);
    const bytes = await readFile(await download.path());
    expect(bytes.subarray(0, 2).toString("latin1")).toBe("PK");
    expect(bytes.toString("latin1")).toContain("Series - A - 0001 - 0010.pdf");
    expect(bytes.toString("latin1")).toContain("Series - B - 0001 - 0010.pdf");
  });

  test("a galeria cria o template e os algarismos, e o QR de verificação aparece", async ({ page }) => {
    await page.goto("/criar");
    await abrirOpcoes(page);
    await expect(page.getByTestId("galeria")).toBeAttached();
    await page.getByTestId("galeria").locator("summary").click();
    await page.getByTestId("galeria-desenho").click();
    await expect(page.getByRole("listbox").getByRole("option")).toHaveCount(25);
    await page.getByRole("listbox").getByRole("option", { name: "Natal", exact: true }).click();
    await page.getByTestId("galeria-titulo").fill("Rifa de Natal");
    await expect(page.getByTestId("galeria-previa")).toBeVisible();
    await page.getByTestId("galeria-usar").click();
    await expect(page.getByTestId("estado-template")).toContainText("galeria-natal.pdf");
    await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
    await expect(page.getByTestId("papel")).toBeVisible(); // uma rifa: aparece o painel da folha
    await page.getByTestId("qr").check(); // o servidor de teste tem a chave
    await expect(page.getByTestId("qr-id")).toHaveValue(/^[A-Z2-7]{4}-[A-Z2-7]{4}$/); // cada rifa leva o seu identificador
    await page.getByTestId("marcas").check();
    const f = await gerarEDescarregar(page, "Galeria", "10");
    expect(f.bytes.subarray(0, 5).toString("latin1")).toBe("%PDF-");
    expect(f.bytes.length).toBeGreaterThan(20_000); // duas folhas com o desenho, QR e marcas de corte
  });

  test("a lista sai em CSV e a folha de controlo em PDF", async ({ page }) => {
    await page.goto("/criar");
    await abrirOpcoes(page);
    await page.getByTestId("ate").fill("40");
    await page.getByTestId("nome").fill("Lista");
    const [csv] = await Promise.all([
      page.waitForEvent("download"),
      page.getByTestId("exportar-csv").click(),
    ]);
    expect(csv.suggestedFilename()).toBe("Lista.csv");
    expect((await readFile(await csv.path(), "utf8")).split("\n").length).toBeGreaterThan(40);
    const [pdf] = await Promise.all([
      page.waitForEvent("download"),
      page.getByTestId("exportar-controlo").click(),
    ]);
    expect(pdf.suggestedFilename()).toBe("Controlo - Lista.pdf");
    expect((await readFile(await pdf.path())).subarray(0, 5).toString("latin1")).toBe("%PDF-");
  });

  test("recarregar mantém o prefixo, os números a saltar e o resumo (issue #295)", async ({ page }) => {
    await prepararFicheiros(page);
    await page.getByTestId("prefixos").fill("A-");
    await page.getByTestId("saltar").fill("13");
    await page.getByTestId("algarismos").fill("6");
    await expect(page.getByTestId("resumo")).toContainText("999 números");
    await page.reload();
    await abrirOpcoes(page);
    await expect(page.getByTestId("estado-template")).toContainText("template_exemplo");
    await expect(page.getByTestId("prefixos")).toHaveValue("A-");
    await expect(page.getByTestId("saltar")).toHaveValue("13");
    await expect(page.getByTestId("algarismos")).toHaveValue("6");
    await expect(page.getByTestId("resumo")).toContainText("999 números");
    await page.goto("/criar?de=1&ate=20&modo=varios"); // uma ligação partilhada ganha ao que lá estava
    await abrirOpcoes(page);
    await expect(page.getByTestId("resumo")).toContainText("20 números");
    await expect(page.getByTestId("saltar")).toHaveValue("");
  });

  test("dois separadores: cada um gera com o seu template (issue #326)", async ({ page, context }) => {
    await prepararFicheiros(page);
    const outro = await context.newPage();
    await outro.goto("/criar");
    await abrirOpcoes(outro);
    await expect(outro.getByTestId("estado-template")).not.toBeEmpty();
    await expect(outro.getByTestId("estado-template")).not.toContainText("5 bilhetes"); // sessão própria, vazia
    await outro.getByTestId("galeria").locator("summary").click();
    await outro.getByTestId("galeria-titulo").fill("DESENHO DO SEPARADOR B");
    await outro.getByTestId("galeria-usar").click();
    await expect(outro.getByTestId("estado-template")).toContainText("galeria-");
    await outro.getByTestId("limpar").click(); // nem isto toca no trabalho do primeiro
    await outro.getByTestId("dialogo-ok").click();
    await expect(outro.getByTestId("estado-template")).not.toContainText("galeria-");
    await expect(page.getByTestId("estado-template")).toContainText("template_exemplo");
    const f = await gerarEDescarregar(page, "Rifa do A", "10");
    expect(f.nome).toBe("Rifa do A - 0001 - 0010.pdf");
    await page.reload(); // recarregar retoma a mesma sessão
    await abrirOpcoes(page);
    await expect(page.getByTestId("estado-template")).toContainText("template_exemplo");
    await expect(page.getByTestId("descarregar")).toBeVisible();
    // fechar tudo e voltar a abrir: o último trabalho continua lá
    await outro.close();
    const reaberto = await context.newPage();
    await page.close();
    await reaberto.goto("/criar");
    await abrirOpcoes(reaberto);
    await expect(reaberto.getByTestId("estado-template")).toContainText("template_exemplo");
  });

  test("«Os meus guardados»: guardar depois de recarregar e repor dá a mesma folha (issue #328)", async ({
    page,
  }) => {
    await page.goto("/criar");
    await abrirOpcoes(page);
    await page.getByTestId("upload-template").setInputFiles(fixture("template_exemplo_1_rifa.pdf"));
    await expect(page.getByTestId("algarismos")).toHaveValue("4");
    await page.getByTestId("upload-algarismos").setInputFiles(fixture("digitos_exemplo.pdf"));
    await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
    await page.getByTestId("algarismos").fill("6");
    await page.getByTestId("porfolha").fill("2");
    await page.getByTestId("marcas").check();
    await expect(page.getByTestId("resumo")).toContainText("500");
    const folha = await page.getByTestId("resumo").innerText();

    await page.reload();
    await abrirOpcoes(page);
    await expect(page.getByTestId("estado-template")).toContainText("✔");
    await page.getByTestId("guardados-guardar").click();
    await page.getByTestId("dialogo-entrada").fill("Bloco");
    await page.getByTestId("dialogo-ok").click();
    await expect(page.getByTestId("dialogo-texto")).toContainText("Guardado.");
    await page.getByTestId("dialogo-ok").click();

    await page.getByTestId("limpar").click();
    await page.getByTestId("dialogo-ok").click();
    await expect(page.getByTestId("estado-template")).not.toContainText("✔");
    await page.getByTestId("guardados-abrir").click();
    await page.getByTestId("guardados-usar-Bloco").click();
    await expect(page.getByTestId("estado-algarismos")).toContainText("digitos_exemplo.pdf");
    await expect(page.getByTestId("algarismos")).toHaveValue("6");
    await expect(page.getByTestId("porfolha")).toHaveValue("2");
    await expect(page.getByTestId("marcas")).toBeChecked();
    await expect(page.getByTestId("resumo")).toHaveText(folha);
    await expect(page.getByTestId("titulo-visor")).toContainText("000001 a 000002", { timeout: 10_000 });
  });

  test("as ações arrumadas: distâncias entre cartões e caixas fechadas direitas (issue #274)", async ({
    page,
  }) => {
    await page.goto("/criar");
    await abrirOpcoes(page);
    await expect(page.getByTestId("inicio-modelo")).toBeVisible();
    const m = await page.evaluate(() => {
      const caixa = (s: string) => (document.querySelector(s) as Element).getBoundingClientRect();
      const folgas = (s: string) => {
        const [fora, dentro] = [caixa(s), caixa(`${s} > summary`)];
        return Math.abs(dentro.top - fora.top - (fora.bottom - dentro.bottom));
      };
      return {
        entreCartoes: caixa(".inicio-mais").top - caixa(".gerador").bottom,
        galeria: folgas('[data-testid="galeria"]'),
        numeradas: folgas('[data-testid="numeradas"]'),
      };
    });
    expect(Math.abs(m.entreCartoes - 18)).toBeLessThanOrEqual(1);
    expect(m.galeria).toBeLessThanOrEqual(1);
    expect(m.numeradas).toBeLessThanOrEqual(1);
  });

  test.describe("num telemóvel pequeno", () => {
    test.use({ viewport: { width: 360, height: 740 }, hasTouch: true });

    test("quem toca em «Pré-visualizar» ou em «Gerar PDFs» vê o resultado (issue #373)", async ({ page }) => {
      await prepararFicheiros(page);
      await expect(page.getByTestId("titulo-visor")).toContainText("0001 a 0005"); // a que veio sozinha não mexeu no ecrã
      await page.getByTestId("ate").fill("200");
      await page.getByTestId("nome").fill("Rifa");
      await page.getByTestId("previa").tap();
      await expect(page.getByTestId("titulo-visor")).toBeInViewport();
      await expect(page.locator(".visor")).toBeFocused();

      // o pior caso: o botão mesmo no fundo do ecrã, com tudo o que vem a seguir por baixo
      await page
        .getByTestId("gerar")
        .evaluate((b) => b.scrollIntoView({ block: "end", behavior: "instant" }));
      await page.getByTestId("gerar").tap();
      await expect(page.getByTestId("estado")).toBeInViewport({ ratio: 1, timeout: 1000 });
      await expect(page.getByTestId("descarregar")).toBeInViewport({ ratio: 1 });

      // a escrever noutro campo quando os ficheiros ficam prontos: o ecrã fica onde está, com um aviso à vista que leva lá
      await page.getByTestId("ate").fill("2000");
      await page.getByTestId("gerar").tap();
      await expect(page.getByTestId("gerar")).toHaveText("Cancelar");
      await page.getByTestId("de").tap();
      const antes = await page.evaluate(() => window.scrollY);
      await expect(page.getByTestId("aviso-pronto")).toBeInViewport({ ratio: 1 });
      await expect(page.getByTestId("de")).toBeFocused();
      expect(await page.evaluate(() => window.scrollY)).toBe(antes);
      await page.getByTestId("aviso-pronto").tap();
      await expect(page.getByTestId("descarregar")).toBeInViewport({ ratio: 1 });
      await expect(page.getByTestId("aviso-pronto")).toHaveCount(0);
    });
  });

  test("da página inicial aos desenhos prontos, num telemóvel (issues #278 e #374)", async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto("/");
    await page.getByTestId("landing-escolher-desenho").click();
    const galeria = page.getByTestId("galeria");
    await expect(galeria).toHaveAttribute("open", "");
    await expect(galeria.locator("summary")).toBeInViewport({ ratio: 1 });
    await expect(page.getByTestId("galeria-previa")).toBeInViewport({ ratio: 1 });
    await expect(page).toHaveURL(/\/criar$/);
    await expect(page.locator(".passo-2 h2")).toHaveText(/^Letra dos números \(0 a 9\)\s*2$/); // sem «(obrigatório)»
    await page.goBack();
    await page.getByRole("link", { name: "Natal", exact: true }).click();
    await expect(page.getByTestId("galeria-desenho")).toContainText("Natal");
    await expect(galeria.locator("summary")).toBeInViewport({ ratio: 1 });
  });

  test("«Limpar tudo» recomeça do zero", async ({ page }) => {
    await prepararFicheiros(page);
    await page.getByTestId("limpar").click();
    await page.getByTestId("dialogo-ok").click();
    await expect(page.getByTestId("estado-template")).not.toContainText("5 bilhetes");
    await expect(page.getByTestId("previa")).toBeDisabled();
  });
});
