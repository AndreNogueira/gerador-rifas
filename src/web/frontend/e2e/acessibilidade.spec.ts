import { AxeBuilder } from "@axe-core/playwright";
import { expect, type Page, test } from "@playwright/test";
import { abrirOpcoes, fixture } from "./ajuda";

// Estados que o percurso das outras provas não abre: nomes de controlos (#528), o foco depois de remover uma linha (#528) ou de
// pedir a geração (#543), alvos de toque (#564) e larguras (#540).

const falhasDoAxe = async (page: Page) =>
  (await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag22aa"]).analyze()).violations.map(
    (v) => `${v.id}: ${v.nodes.map((n) => n.target.join(" ")).join(", ")}`,
  );

for (const largura of [320, 390]) {
  test(`um nome comprido sem espaços nos comentários cabe a ${largura} px (#540)`, async ({ page }) => {
    await page.route("**/api/comentarios**", (r) =>
      r.fulfill({
        json: {
          total: 1,
          seguinte: "",
          itens: [
            {
              id: "1",
              criado: 1_790_000_000,
              anonimo: false,
              nome: "W".repeat(40),
              visitante: 0,
              texto: "Olá",
            },
          ],
        },
      }),
    );
    await page.setViewportSize({ width: largura, height: 700 });
    await page.goto("/comentarios");
    await expect(page.getByText("W".repeat(40))).toBeVisible();
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(largura);
  });
}

test("o seletor de desenhos, o sorteio e as linhas do cartaz passam no axe e o foco não se perde (#528)", async ({
  page,
}) => {
  await page.goto("/criar");
  await abrirOpcoes(page);
  await page.getByTestId("galeria").locator("summary").click();
  await expect(page.getByTestId("galeria-previa")).toBeVisible();
  expect(await falhasDoAxe(page)).toEqual([]);

  await page.goto("/sorteio");
  await page.getByTestId("sorteio-semente").fill("semente-um");
  await page.getByTestId("sorteio-sortear").click();
  expect(await falhasDoAxe(page)).toEqual([]);
  await page.getByTestId("sorteio-modo-premios").check();
  await page.getByTestId("sorteio-premio-mais").click();
  await page.getByTestId("sorteio-premio-1-remover").press("Enter");
  await expect(page.getByTestId("sorteio-premio-mais")).toBeFocused();

  await page.goto("/cartaz");
  await page.getByTestId("cartaz-mais-linha").click();
  await page.getByTestId("cartaz-mais-linha").click();
  await page.getByTestId("cartaz-mais-item").click();
  expect(await falhasDoAxe(page)).toEqual([]);
  await page.getByTestId("cartaz-linha-0-remover").press("Enter");
  await expect(page.getByTestId("cartaz-linha-0-remover")).toBeFocused();
  await page.getByTestId("cartaz-linha-0-remover").press("Enter");
  await expect(page.getByTestId("cartaz-mais-linha")).toBeFocused();
});

for (const pagina of ["/cartela-de-rifa", "/calendario-de-atividades"]) {
  test(`as opções de ${pagina} têm 44 px de alvo no telemóvel (#564)`, async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(pagina);
    await expect(page.locator(".calendario-tipo label").first()).toBeVisible();
    const alturas = await page
      .locator(".calendario-tipo label")
      .evaluateAll((l) => l.map((e) => e.getBoundingClientRect().height));
    expect(alturas.length).toBeGreaterThan(1);
    for (const a of alturas) expect(a).toBeGreaterThanOrEqual(43.5);
  });
}

test("os ficheiros aceites são anunciados e gerar com o teclado não perde o foco (#543)", async ({
  page,
}) => {
  await page.goto("/criar");
  await abrirOpcoes(page);
  await page.getByTestId("upload-template").setInputFiles(fixture("template_exemplo.pdf"));
  await expect(page.getByTestId("estado-template")).toContainText("5 bilhetes");
  await expect(page.getByTestId("estado-template")).toHaveRole("status");
  await page.getByTestId("upload-algarismos").setInputFiles(fixture("digitos_exemplo.pdf"));
  await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
  await expect(page.getByTestId("estado-algarismos")).toHaveRole("status");
  await page.getByTestId("ate").fill("12");
  await page.locator('input[name="modo"][value="unico"]').check();
  await page.getByTestId("nome").fill("Foco");
  await page.getByTestId("gerar").press("Enter");
  await expect(page.getByTestId("descarregar")).toBeVisible();
  await expect(page.getByTestId("gerar")).toBeFocused();
});
