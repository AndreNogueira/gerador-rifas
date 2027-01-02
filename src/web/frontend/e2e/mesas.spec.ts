import { AxeBuilder } from "@axe-core/playwright";
import { expect, type Page, test } from "@playwright/test";

// O mapa de mesas (#518) num browser a sério: os nomes não saem dele, faz-se tudo só com o teclado, arrasta-se com o rato e sai no papel.
const NOME = "Zulmira Xavante";
const linha = (page: Page, nome: string) => page.getByRole("combobox", { name: new RegExp(nome) });

async function abrir(page: Page, nomes: string[] = [], mesas = 3, lugares = 2, lingua = "") {
  await page.addInitScript(
    (texto) => {
      if (!localStorage.getItem("rifas.mesas")) localStorage.setItem("rifas.mesas", texto);
    },
    JSON.stringify({
      formato: "gerador-rifas-mesas",
      versao: 1,
      titulo: "Jantar da Turma",
      mesas,
      lugares,
      pessoas: nomes.map((n) => [n, 0]),
    }),
  );
  await page.goto(`${lingua}/mapa-de-mesas`);
  await expect(page.getByTestId("mesas-nomes")).toBeVisible();
}

test("nenhum nome chega ao servidor, nem no endereço, nem num aviso de erro", async ({ page }) => {
  const enviado: string[] = [];
  page.on("request", (r) => {
    enviado.push(r.url(), r.postData() ?? "", JSON.stringify(r.headers()));
  });
  await page.goto("/mapa-de-mesas");
  await page.getByTestId("mesas-titulo").fill(`Jantar ${NOME}`);
  await page.getByTestId("mesas-nomes").fill(`${NOME}\nRui`);
  await page.getByTestId("mesas-juntar").click();
  await page.getByTestId("mesas-sentar").click();
  await linha(page, NOME).selectOption("2");
  await page.pdf();
  // um erro no código do site com o nome na mensagem: só pode ir a classe
  await page.evaluate((nome) => {
    const e = new TypeError(`falhou em ${nome}`);
    window.dispatchEvent(
      new ErrorEvent("error", { error: e, message: e.message, filename: `${location.origin}/assets/x.js` }),
    );
  }, NOME);
  await page.reload();
  await expect(linha(page, NOME)).toHaveValue("2");
  const endereco = page.url();
  await page.goto("/sobre"); // as medições de desempenho saem ao deixar a página
  await page.waitForLoadState("networkidle");
  const tudo = decodeURIComponent([...enviado, endereco].join("\n").replace(/%(?![0-9a-f]{2})/gi, "%25"));
  expect(tudo).toContain("/api/erro-cliente");
  expect(tudo).not.toMatch(/zulmira|xavante/i);
  expect(await page.evaluate(() => localStorage.getItem("rifas.mesas"))).toContain(NOME);
});

test("só com o teclado: colar, sentar, mudar de mesa e tirar", async ({ page }) => {
  await abrir(page);
  await page.getByTestId("mesas-nomes").focus();
  await page.keyboard.type("Ana\nRui\nEva");
  await page.keyboard.press("Tab");
  await page.keyboard.press("Enter"); // «Juntar à lista»
  await page.getByTestId("mesas-sentar").focus();
  await page.keyboard.press("Enter");
  await expect(linha(page, "Eva")).toHaveValue("2");
  await linha(page, "Ana").focus();
  await page.keyboard.press("ArrowDown"); // mesa 2
  await page.keyboard.press("ArrowDown"); // mesa 3
  await expect(linha(page, "Ana")).toHaveValue("3");
  await expect(linha(page, "Ana")).toBeFocused();
  await page.keyboard.press("Tab"); // o tirar, mesmo ao lado
  await expect(page.getByRole("button", { name: /Ana/ })).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(linha(page, "Ana")).toHaveCount(0);
  await expect(page.locator("[data-pessoa] select:focus")).toHaveCount(1);
});

test("arrastar um nome com o rato muda-o de mesa", async ({ page }) => {
  await abrir(page, ["Ana", "Rui"]);
  await page
    .getByTestId("mesas-zona-0")
    .getByText("Ana", { exact: true })
    .dragTo(page.getByTestId("mesas-zona-2"));
  await expect(linha(page, "Ana")).toHaveValue("2");
  await expect(page.getByTestId("mesas-zona-2")).toContainText("1/2");
});

test("no papel saem só o mapa e a lista, em duas folhas, com o tema escuro em claro", async ({ page }) => {
  await page.emulateMedia({ colorScheme: "dark" });
  await abrir(page, ["Rui", "Ana", "Eva"]);
  await page.getByTestId("mesas-sentar").click();
  await expect(page.getByTestId("mesas-impressao")).toBeHidden();
  await page.emulateMedia({ media: "print" });
  await expect(page.getByTestId("mesas-impressao")).toBeVisible();
  await expect(page.getByTestId("mesas-zonas")).toBeHidden();
  await expect(page.locator(".topo")).toBeHidden();
  const pdf = (await page.pdf({ format: "A4" })).toString("latin1");
  expect(pdf.match(/\/Type\s*\/Page\b/g)).toHaveLength(2);
});

for (const [lingua, largura] of [
  ["", 390],
  ["/de", 320],
  ["/ru", 320],
] as const) {
  test(`a ${largura} px (${lingua || "pt"}) nada transborda, os alvos têm 44 px e o axe não se queixa`, async ({
    page,
  }) => {
    await page.setViewportSize({ width: largura, height: 800 });
    await abrir(page, ["Maria Fernandes da Costa", "Wolfgangamadeusvonundzuhohenstein", "Ana"], 2, 1, lingua);
    await page.getByTestId("mesas-sentar").click();
    await linha(page, "Ana").selectOption("1"); // uma mesa com gente a mais
    const sobra = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    expect(sobra).toBeLessThanOrEqual(0);
    for (const alvo of await page.locator(".mesas :is(button, select, input)").all()) {
      // arredondado: o browser mede 43,99998 num alvo de 44 px (frações do desenho)
      if (await alvo.isVisible())
        expect(Math.round((await alvo.boundingBox())?.height ?? 0)).toBeGreaterThanOrEqual(44);
    }
    const axe = await new AxeBuilder({ page }).include(".mesas").analyze();
    expect(axe.violations).toEqual([]);
  });
}
