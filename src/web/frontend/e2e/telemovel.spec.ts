import { expect, type Page, test } from "@playwright/test";

// Telemóvel: o que se mede no browser a sério a 390 px (e a 320 px) em todas as rotas. Nenhum destes testes gera ficheiros.
const ROTAS = [
  "/",
  "/criar",
  "/tutorial",
  "/video",
  "/sobre",
  "/api-publica",
  "/sorteio",
  "/precario",
  "/editor",
  "/calculadora-de-rifa",
  "/calendario-de-atividades",
  "/cartaz",
  "/cartela-de-rifa",
  "/como-fazer",
  "/glossario-de-rifas",
  "/perguntas-frequentes",
  "/blog",
  "/comentarios",
  "/opiniao",
  "/reportar-problema",
  "/changelog",
  "/termos",
  "/privacidade",
  "/contacto",
  "/rifas-para-escolas",
  "/como-numerar-bilhetes-de-rifa",
  "/como-fazer-o-precario-de-uma-festa",
];

async function abrir(page: Page, caminho: string) {
  await page.goto(caminho);
  await page.waitForLoadState("networkidle");
  await expect(page.locator(".topo")).toBeVisible();
}

/** Os controlos visíveis com letra abaixo de 16 px (o iOS Safari amplia o ecrã ao focá-los). */
const pequenos = (page: Page) =>
  page.evaluate(() =>
    [...document.querySelectorAll<HTMLElement>("input, select, textarea")]
      .filter((e) => e.checkVisibility() && !e.closest("[aria-hidden='true']"))
      .filter((e) => Number.parseFloat(getComputedStyle(e).fontSize) < 16)
      .map(
        (e) =>
          `${e.tagName.toLowerCase()}[${e.dataset.testid ?? e.getAttribute("type") ?? e.className}] ${getComputedStyle(e).fontSize}`,
      ),
  );

test.describe("telemóvel", () => {
  test.use({ viewport: { width: 390, height: 844 } });

  test("nenhum campo tem letra abaixo de 16 px (#284)", async ({ page }) => {
    const falhas: string[] = [];
    let medidos = 0;
    for (const rota of ROTAS) {
      await abrir(page, rota);
      if (rota === "/precario") {
        await page.getByTestId("precario-inventada").check(); // abre os campos da moeda inventada e os vales
        await page.getByTestId("precario-inv-nome").fill("fichas");
        await expect(page.getByTestId("vales-previa")).toBeVisible();
      }
      await page.evaluate(() => {
        for (const d of document.querySelectorAll("details")) d.open = true;
      });
      medidos += await page.locator("input:visible, select:visible, textarea:visible").count();
      for (const f of await pequenos(page)) falhas.push(`${rota}  ${f}`);
    }
    await page.getByTestId("nav-burger").click();
    for (const f of await pequenos(page)) falhas.push(`menu  ${f}`);
    expect(medidos).toBeGreaterThan(60);
    expect(falhas, falhas.join("\n")).toEqual([]);
  });

  /** Quanto a página passa da largura do ecrã (0 = não há de arrastar para os lados) e o que sai fora. */
  const transbordo = (page: Page) =>
    page.evaluate(() => {
      const largura = document.documentElement.clientWidth;
      const passa = document.documentElement.scrollWidth - largura;
      const culpados =
        passa > 0
          ? [...document.querySelectorAll<HTMLElement>(".conteudo *, .rodape *")]
              .filter((e) => e.getBoundingClientRect().right > largura + 0.5)
              .map(
                (e) =>
                  `${e.tagName.toLowerCase()}.${e.className} ${Math.round(e.getBoundingClientRect().right)}`,
              )
              .slice(0, 8)
          : [];
      return { passa, culpados };
    });

  for (const rota of ["/criar", "/precario"]) {
    test(`com a letra a 200 % ${rota} não transborda a 390 px (#288)`, async ({ page }) => {
      await abrir(page, rota);
      await page.addStyleTag({ content: "html { font-size: 200% !important; }" });
      await page.evaluate(() => document.fonts.ready);
      const t = await transbordo(page);
      expect(t.passa, t.culpados.join("\n")).toBeLessThanOrEqual(0);
    });
  }

  for (const rota of ["/privacidade", "/el/precario"]) {
    test(`${rota} não transborda a 320 px (#288)`, async ({ page }) => {
      await page.setViewportSize({ width: 320, height: 700 });
      await abrir(page, rota);
      const t = await transbordo(page);
      expect(t.passa, t.culpados.join("\n")).toBeLessThanOrEqual(0);
    });
  }
});
