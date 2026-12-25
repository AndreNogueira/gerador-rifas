import { expect, type Page, test } from "@playwright/test";

// O contorno de seleção do editor num browser a sério: o jsdom não tem `getBBox`, por isso o Vitest não o consegue medir. Não chama o motor.

/** Quanto o contorno sai de cada lado do texto selecionado, em pt do desenho (são 2 de folga à volta toda). */
const folgas = (page: Page) =>
  page.evaluate(() => {
    const svg = document.querySelector<SVGSVGElement>("[data-testid=editor-tela]");
    const texto = svg?.querySelector(".editor-el.sel text")?.getBoundingClientRect();
    const contorno = svg?.querySelector<SVGRectElement>(".editor-selecao");
    const ecra = contorno?.getScreenCTM();
    if (!texto || !contorno || !ecra) return null;
    const b = contorno.getBBox();
    const canto = (x: number, y: number) => new DOMPoint(x, y).matrixTransform(ecra);
    const [p, q] = [canto(b.x, b.y), canto(b.x + b.width, b.y + b.height)];
    const k = Math.hypot(ecra.a, ecra.b);
    return [
      texto.left - Math.min(p.x, q.x),
      texto.top - Math.min(p.y, q.y),
      Math.max(p.x, q.x) - texto.right,
      Math.max(p.y, q.y) - texto.bottom,
    ].map((v) => Math.round(v / k));
  });

for (const tipo of ["texto", "numero"])
  test(`o contorno de um ${tipo} rodado fica à volta dele (#445)`, async ({ page }, info) => {
    await page.goto("/editor");
    await expect(page.getByTestId("editor-tela")).toBeVisible();
    await page.evaluate(() => document.fonts.ready); // a caixa mede-se ao selecionar: com a letra já carregada
    await page.getByTestId(`add-${tipo}`).click();
    await expect.poll(() => folgas(page)).toEqual([2, 2, 2, 2]);
    await page.getByTestId("editor-rodar").check();
    await expect.poll(() => folgas(page), { timeout: 5000 }).toEqual([2, 2, 2, 2]);
    await page.getByTestId("editor-tela").screenshot({ path: info.outputPath(`contorno-${tipo}.png`) });
  });
