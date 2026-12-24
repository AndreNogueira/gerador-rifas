import { expect, type Page, test } from "@playwright/test";
import { medirContraste } from "./ajuda-contraste";

// B6: a língua, o tema e o modo em cookies, num browser a sério (sem o motor). A língua de cada página é a do URL; o cookie da língua só
// leva quem abre `/` para a sua (redirecionamento do servidor). `pnpm e2e -g preferencias`.

/** Um seletor do cabeçalho, esteja à vista ou dentro do menu «hambúrguer». */
async function escolher(page: Page, id: "lingua" | "tema" | "visual", valor: string) {
  const direto = page.getByTestId(id);
  await expect(page.locator(".topo .cluster")).toBeVisible(); // a app já arrancou (antes disso só há a casca)
  if (await direto.isVisible()) return direto.selectOption(valor);
  const noMenu = page.getByTestId(`burger-${id}`);
  if (!(await noMenu.isVisible())) await page.getByTestId("nav-burger").click(); // o menu pode já estar aberto
  await noMenu.selectOption(valor);
}

async function cookie(page: Page, nome: string): Promise<string | undefined> {
  return (await page.context().cookies()).find((c) => c.name === nome)?.value;
}

test("preferencias: a língua escolhida leva `/` para a sua; um URL com prefixo nunca muda", async ({
  page,
}) => {
  await page.goto("/");
  await expect(page.locator("html")).toHaveAttribute("lang", "pt");
  await escolher(page, "lingua", "en");
  await expect(page).toHaveURL(/\/en$/);
  expect(await cookie(page, "rifas_lingua")).toBe("en");
  await expect(page.getByTestId("aviso-cookies")).toBeVisible();

  await page.goto("/"); // o servidor redireciona `/` para a língua escolhida
  await expect(page).toHaveURL(/\/en$/);
  await page.goto("/ja/tutorial"); // o URL manda: japonês, mesmo com o cookie em inglês
  await expect(page.locator("html")).toHaveAttribute("lang", "ja");
  await page.goto("/tutorial"); // só `/` se redireciona: as outras páginas sem prefixo são portuguesas
  await expect(page).toHaveURL(/\/tutorial$/);

  await escolher(page, "lingua", "pt"); // voltar ao português apaga o cookie
  await expect(page).toHaveURL(/\/tutorial$/);
  await expect.poll(() => cookie(page, "rifas_lingua")).toBeUndefined(); // grava-se quando os textos da língua chegam
  await page.goto("/");
  await expect(page).toHaveURL(/127\.0\.0\.1:\d+\/$/);
});

test("preferencias: o modo e o tema ficam em cookies e aplicam-se antes de pintar", async ({ page }) => {
  await page.goto("/criar");
  await escolher(page, "tema", "escuro");
  await expect(page.locator("html")).toHaveAttribute("data-tema", "dark");
  expect(await cookie(page, "rifas_tema")).toBe("escuro");
  await page.getByTestId("aviso-cookies-ok").click();
  await expect(page.getByTestId("aviso-cookies")).toBeHidden();
  expect(await cookie(page, "rifas_aviso")).toBe("1");

  await page.reload();
  await expect(page.locator("html")).toHaveAttribute("data-tema", "dark");
  await expect(page.getByRole("navigation").first()).toBeVisible(); // a app já arrancou
  await expect(page.getByTestId("aviso-cookies")).toHaveCount(0); // já visto: não volta
});

test("preferencias: o tema da 3.x (armazenamento local) passa para cookie", async ({ page }) => {
  await page.goto("/criar");
  await page.evaluate(() => {
    localStorage.setItem("rifas.visual", "gala");
    localStorage.setItem("rifas.tema", "escuro");
  });
  await page.reload();
  await expect(page.locator("html")).toHaveAttribute("data-visual", "gala");
  await expect.poll(() => cookie(page, "rifas_visual")).toBe("gala");
  expect(await page.evaluate(() => localStorage.getItem("rifas.visual"))).toBeNull();
});

test("preferencias: «Esquecer as minhas escolhas» apaga os cookies; o aviso tem contraste AA", async ({
  page,
}) => {
  await page.goto("/criar");
  await escolher(page, "tema", "claro");
  await expect(page.getByTestId("aviso-cookies")).toBeVisible();
  const m = await medirContraste(page, "[data-testid=aviso-cookies]");
  expect(m.medidos).toBeGreaterThan(0);
  expect(m.falhas, JSON.stringify(m.falhas)).toEqual([]);
  await page.getByTestId("aviso-cookies-esquecer").click();
  await expect(page.getByTestId("aviso-cookies")).toBeHidden();
  expect(await cookie(page, "rifas_tema")).toBeUndefined();
});

test("preferencias: a barra do browser (theme-color) tem a cor do topo do tema e do modo (#289)", async ({
  page,
}) => {
  await page.emulateMedia({ colorScheme: "light" });
  await page.goto("/criar");
  const barra = () => page.locator('meta[name="theme-color"]').getAttribute("content");
  await escolher(page, "visual", "premiado");
  await expect.poll(barra).toBe("rgb(74, 31, 214)");
  await escolher(page, "visual", "natal");
  await expect.poll(barra).toBe("rgb(10, 74, 43)");
  await escolher(page, "tema", "escuro");
  await expect.poll(barra).toBe("rgb(6, 40, 26)");
  await escolher(page, "tema", "auto");
  await expect.poll(barra).toBe("rgb(10, 74, 43)");
  await page.emulateMedia({ colorScheme: "dark" }); // o sistema muda com a página aberta
  await expect.poll(barra).toBe("rgb(6, 40, 26)");
});
