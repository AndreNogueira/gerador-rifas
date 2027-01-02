import { expect, test } from "@playwright/test";

// O site fica leve para quem só gera rifas: o painel do dono, o editor, o preçário, o sorteio e a própria ferramenta ("/criar", desde a issue #225) são ficheiros à parte (`src/preguicoso.ts`) que só se pedem quando se abre a página.
const PARTES =
  /\/assets\/(Admin|Editor|Precario|Sorteio|SorteioIncorporado|Calculadora|CalendarioAtividades|Cartela|Quadro|Mesas|Crachas|FolhasOrganizacao|Bingo|Modelos|Gerador)-[^/]+\.js/;

function partesPedidas(page: import("@playwright/test").Page): string[] {
  const nomes: string[] = [];
  page.on("request", (r) => {
    const m = PARTES.exec(new URL(r.url()).pathname);
    if (m) nomes.push(m[1] as string);
  });
  return nomes;
}

test("a página inicial não descarrega o painel, o editor, o preçário, o sorteio nem o gerador", async ({
  page,
}) => {
  const pedidas = partesPedidas(page);
  await page.goto("/");
  await expect(page.getByTestId("landing")).toBeVisible();
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual([]);
});

test('"/criar" descarrega só o ficheiro do gerador e funciona', async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/criar");
  await expect(page.getByTestId("inicio-modelo")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Gerador"]);
});

test("o sorteio descarrega só o seu ficheiro e funciona", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/sorteio");
  await expect(page.getByTestId("sorteio-n")).toBeVisible(); // só existe na página desenhada (o <h1> do HTML estático de SEO aparece antes de o React montar)
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Sorteio"]);
});

test("o sorteio para pôr noutros sites descarrega só o seu ficheiro, sem o da página do sorteio (#512)", async ({
  page,
}) => {
  const pedidas = partesPedidas(page);
  await page.goto("/sorteio-incorporado");
  await expect(page.getByTestId("incorporado-sortear")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["SorteioIncorporado"]);
});

test("o preçário descarrega só o seu ficheiro e funciona", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/precario");
  await expect(page.getByTestId("precario-ocasiao")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Precario"]);
});

test("o editor descarrega só o seu ficheiro e funciona", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/editor");
  await expect(page.getByTestId("editor-modelo")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Editor"]);
});

test("a calculadora descarrega só o seu ficheiro e funciona", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/calculadora-de-rifa");
  await expect(page.getByTestId("calc-custo-premios")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Calculadora"]);
});

test("o calendário de atividades descarrega só o seu ficheiro", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/calendario-de-atividades");
  await expect(page.getByTestId("calendario-mais-atividade")).toBeVisible(); // só existe na página desenhada (sem esperar pelo motor: projeto «visual»)
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["CalendarioAtividades"]);
});

test("a cartela de 100 números descarrega só o seu ficheiro", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/cartela-de-rifa");
  await expect(page.getByTestId("cartela-titulo")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Cartela"]);
});

test("o quadro de números descarrega só o seu ficheiro", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/quadro-de-numeros");
  await expect(page.getByTestId("quadro-grelha")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Quadro"]);
});

test("o mapa de mesas descarrega só o seu ficheiro", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/mapa-de-mesas");
  await expect(page.getByTestId("mesas-nomes")).toBeVisible(); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Mesas"]);
});

test("os modelos de rifa descarregam só o seu ficheiro (e o da galeria, que partilham com o gerador)", async ({
  page,
}) => {
  const pedidas = partesPedidas(page);
  await page.goto("/modelos-de-rifa");
  await expect(page.locator(".lista-modelos img")).toHaveCount(25); // só existe na página desenhada
  await page.waitForLoadState("networkidle");
  expect(pedidas).toContain("Modelos");
  expect(pedidas.filter((p) => p !== "Modelos" && p !== "Galeria")).toEqual([]);
});

test("ir da página inicial ao sorteio, dentro da app, carrega-o nessa altura", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/");
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual([]);
  // navegação dentro da app (sem recarregar a página): o endereço muda e o router mostra o sorteio
  await page.evaluate(() => {
    window.history.pushState({}, "", "/sorteio");
    window.dispatchEvent(new PopStateEvent("popstate"));
  });
  await expect(page).toHaveURL(/\/sorteio$/);
  await expect(page.getByTestId("sorteio-n")).toBeVisible();
  await page.waitForLoadState("networkidle");
  expect(pedidas).toEqual(["Sorteio"]);
});

test("um separador com o site antigo aberto recarrega-se sozinho quando o ficheiro da página já não existe", async ({
  page,
}) => {
  // o 1.º pedido da parte falha (como depois de um deploy, em que o nome antigo deixou de existir); depois da recarga corre bem. (Não se conta o 2.º pedido: o service worker, que já
  // está ativo na recarga, faz-o por fora do `page.route`; conta-se antes que a página carregou duas vezes e que acabou desenhada.)
  let falhou = false;
  await page.route(PARTES, (rota) => {
    if (falhou) return rota.continue();
    falhou = true;
    return rota.fulfill({ status: 404, body: "não existe" });
  });
  let cargas = 0;
  page.on("load", () => {
    cargas += 1;
  });
  await page.goto("/sorteio");
  await expect(page.getByTestId("sorteio-n")).toBeVisible({ timeout: 15000 });
  expect(falhou).toBe(true);
  expect(cargas).toBeGreaterThanOrEqual(2); // carregou, falhou a parte, recarregou UMA vez e desenhou
  await page.waitForLoadState("networkidle");
  expect(cargas).toBe(2); // e não entrou em ciclo
});

test("os crachás descarregam só o seu ficheiro e a lista dá um PDF", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/crachas-e-certificados");
  await page.getByTestId("crachas-nomes").fill("Ana Sá\nRui Gomes"); // só existe na página desenhada
  await expect(page.getByTestId("crachas-previa")).toBeVisible();
  const [ficheiro] = await Promise.all([
    page.waitForEvent("download"),
    page.getByTestId("crachas-pdf").click(),
  ]);
  expect(ficheiro.suggestedFilename()).toBe("crachas.pdf");
  expect(pedidas).toEqual(["Crachas"]);
});

test("o bingo descarrega só o seu ficheiro, dá um PDF e não perde o jogo ao recarregar", async ({ page }) => {
  const pedidas = partesPedidas(page);
  await page.goto("/cartoes-de-bingo");
  await expect(page.getByTestId("bingo-previa")).toBeVisible(); // só existe na página desenhada
  const [ficheiro] = await Promise.all([
    page.waitForEvent("download"),
    page.getByTestId("bingo-pdf").click(),
  ]);
  expect(ficheiro.suggestedFilename()).toBe("bingo.pdf");
  expect(pedidas).toEqual(["Bingo"]);

  for (let i = 0; i < 3; i++) await page.getByTestId("bingo-tirar").click();
  await page.getByTestId("bingo-abrir-palco").click();
  await page.getByTestId("bingo-palco-tirar").click();
  const antes = await page.getByTestId("bingo-saidos").locator("li").allTextContents();
  expect(antes).toHaveLength(4);
  await page.reload();
  await expect(page.getByTestId("bingo-saidos").locator("li")).toHaveText(antes);
});

test("as folhas de organização descarregam só o seu ficheiro e dão um PDF, cheio ou em branco", async ({
  page,
}) => {
  const pedidas = partesPedidas(page);
  await page.goto("/folhas-de-organizacao");
  await expect(page.getByTestId("org-previa")).toBeVisible();
  for (const botao of ["org-pdf", "org-branco"]) {
    const [ficheiro] = await Promise.all([page.waitForEvent("download"), page.getByTestId(botao).click()]);
    expect(ficheiro.suggestedFilename()).toBe("presencas.pdf");
  }
  expect(pedidas).toEqual(["FolhasOrganizacao"]);
});
