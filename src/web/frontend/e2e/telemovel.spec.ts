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
  "/quadro-de-numeros",
  "/mapa-de-mesas",
  "/crachas-e-certificados",
  "/folhas-de-organizacao",
  "/cartoes-de-bingo",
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

// #433: sem JavaScript o aviso tem de se ler (ficava texto escuro sobre a faixa escura do topo). Sem scripts não dá para usar o `medirContraste`,
// por isso o aviso tem de ter fundo opaco e comparam-se as duas cores.
for (const modo of ["light", "dark"] as const)
  test(`sem JavaScript o aviso lê-se (${modo})`, async ({ browser }) => {
    const contexto = await browser.newContext({ javaScriptEnabled: false, colorScheme: modo });
    const page = await contexto.newPage();
    await page.goto("/criar");
    const [texto, fundo] = await page.locator("noscript p").evaluate((e) => {
      const rgb = (c: string) => (c.match(/[\d.]+/g) ?? []).map(Number);
      const s = getComputedStyle(e);
      return [rgb(s.color), rgb(s.backgroundColor)];
    });
    expect(fundo?.[3] ?? 1, "o aviso tem fundo próprio").toBe(1);
    const luz = (c: number[] = []) =>
      c.slice(0, 3).reduce((soma, v, i) => {
        const x = v / 255;
        const linear = x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4;
        return soma + linear * ([0.2126, 0.7152, 0.0722][i] as number);
      }, 0.05);
    const [a, b] = [luz(texto), luz(fundo)];
    expect(Math.max(a, b) / Math.min(a, b)).toBeGreaterThanOrEqual(4.5);
    await contexto.close();
  });

// #433: o «€» não passa sozinho para a linha seguinte
test.describe("calculadora a 390 px", () => {
  test.use({ viewport: { width: 390, height: 844 } });

  test("um valor grande da calculadora fica numa linha", async ({ page }) => {
    await abrir(page, "/calculadora-de-rifa");
    await page.getByTestId("calc-preco-bilhete").fill("9999999");
    await page.getByTestId("calc-n-bilhetes").fill("100");
    const valor = page.getByTestId("calc-receita-total");
    await expect(valor).toContainText("00,00");
    const linhas = await valor.evaluate(
      (e) => e.getBoundingClientRect().height / Number.parseFloat(getComputedStyle(e).lineHeight),
    );
    expect(Math.round(linhas)).toBe(1);
  });
});
