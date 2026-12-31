import { AxeBuilder } from "@axe-core/playwright";
import { expect, type Page, test } from "@playwright/test";

// O quadro de números (#502) num browser a sério: os nomes não saem dele, a imagem lê-se no WhatsApp e 1000 números respondem num telemóvel.
const NOME = "Zulmira Xavante";
const numero = (page: Page, n: number) => page.locator(`.quadro-grelha [data-n="${n}"]`);

/** Um quadro já preenchido, como ficou guardado neste browser. */
async function abrir(page: Page, ate: number, ocupados: [number, string][] = [], lingua = "") {
  await page.addInitScript(
    (texto) => {
      if (!localStorage.getItem("rifas.quadro")) localStorage.setItem("rifas.quadro", texto);
    },
    JSON.stringify({
      formato: "gerador-rifas-quadro",
      versao: 1,
      titulo: "Rifa da Turma",
      de: 1,
      ate,
      ocupados,
    }),
  );
  await page.goto(`${lingua}/quadro-de-numeros`);
  await expect(numero(page, 1)).toBeVisible();
}
const umEmCada = (passo: number, ate: number): [number, string][] =>
  Array.from({ length: Math.floor(ate / passo) }, (_, i) => [
    (i + 1) * passo,
    i % 2 ? "Maria Fernandes da Costa" : "",
  ]);

/** As imagens feitas, como o browser as mostra. */
async function fazerImagens(page: Page) {
  await page.getByTestId("quadro-fazer-imagem").click();
  const imagens = page.getByTestId("quadro-imagens").locator("img");
  await expect(imagens.first()).toBeVisible();
  return imagens.evaluateAll((todas) =>
    Promise.all(
      (todas as HTMLImageElement[]).map(async (i) => {
        await i.decode();
        return [i.naturalWidth, i.naturalHeight];
      }),
    ),
  );
}

test("nenhum nome chega ao servidor, nem no endereço, nem num aviso de erro", async ({ page }) => {
  const enviado: string[] = [];
  page.on("request", (r) => {
    enviado.push(r.url(), r.postData() ?? "", JSON.stringify(r.headers()));
  });
  await page.goto("/quadro-de-numeros");
  await numero(page, 3).click();
  await page.getByTestId("quadro-nome").fill(NOME);
  await page.getByTestId("quadro-titulo").fill(`Rifa ${NOME}`);
  await page.getByTestId("quadro-com-nomes").check();
  await fazerImagens(page);
  for (const id of ["quadro-guardar", "quadro-csv", "quadro-descarregar"]) {
    const descarga = page.waitForEvent("download");
    await page.getByTestId(id).click();
    await descarga;
  }
  // um erro no código do site com o nome na mensagem: só pode ir a classe
  await page.evaluate((nome) => {
    const e = new TypeError(`falhou em ${nome}`);
    window.dispatchEvent(
      new ErrorEvent("error", { error: e, message: e.message, filename: `${location.origin}/assets/x.js` }),
    );
  }, NOME);
  await page.getByTestId("quadro-sortear").click();
  await expect(page.getByTestId("sorteio-lista-prova")).toContainText("1");
  await page.reload(); // o endereço vai outra vez ao servidor
  await expect(page.getByTestId("sorteio-lista-prova")).toContainText("1");
  await expect(page.getByTestId("sorteio-resultado")).toHaveCount(0);
  const endereco = page.url();
  await page.goto("/sobre"); // as medições de desempenho saem ao deixar a página
  await page.waitForLoadState("networkidle");
  const tudo = decodeURIComponent([...enviado, endereco].join("\n").replace(/%(?![0-9a-f]{2})/gi, "%25"));
  expect(tudo).toContain("/api/erro-cliente");
  expect(tudo).not.toMatch(/zulmira|xavante/i);
  expect(await page.evaluate(() => localStorage.getItem("rifas.quadro"))).toContain(NOME);
});

test("a imagem sai em pedaços que o WhatsApp não encolhe (100, 500 e 1000 números)", async ({ page }) => {
  await abrir(page, 1000, umEmCada(3, 1000));
  const mudarAte = async (ate: number) => {
    await page.getByTestId("quadro-ate").fill(String(ate));
    await page.getByTestId("quadro-aplicar").click();
    if (ate < 1000) await page.getByTestId("dialogo-ok").click(); // há ocupados que ficam de fora
  };
  for (const [ate, imagens] of [
    [1000, 5],
    [500, 3],
    [100, 1],
  ] as const) {
    if (ate < 1000) await mudarAte(ate);
    const medidas = await fazerImagens(page);
    expect(medidas).toHaveLength(imagens);
    for (const [largura, altura] of medidas) {
      expect(largura).toBe(1080);
      expect(altura).toBeLessThanOrEqual(1600);
    }
  }
});

test("o outro separador atualiza-se sozinho e nenhum dos dois perde números", async ({ page, context }) => {
  await page.goto("/quadro-de-numeros");
  await numero(page, 1).click();
  const outra = await context.newPage();
  await outra.goto("/quadro-de-numeros");
  await expect(numero(outra, 1)).toHaveClass(/ocupado/);
  await numero(outra, 2).click();
  await expect(numero(page, 2)).toHaveClass(/ocupado/);
  await numero(page, 3).click();
  await expect(numero(outra, 3)).toHaveClass(/ocupado/);
  await expect(outra.locator(".quadro-grelha .ocupado")).toHaveCount(3);
});

test.describe("telemóvel", () => {
  test.use({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });

  test("com 1000 números e o processador 4 vezes mais lento, o toque vê-se em menos de 100 ms", async ({
    page,
  }) => {
    await abrir(page, 1000, umEmCada(4, 1000));
    const cdp = await page.context().newCDPSession(page);
    await cdp.send("Emulation.setCPUThrottlingRate", { rate: 4 });
    const tempos: number[] = [];
    for (const n of [1, 2, 3, 5, 6, 7, 9]) {
      tempos.push(
        await numero(page, n).evaluate(
          (el: HTMLElement) =>
            new Promise<number>((resolver) => {
              const inicio = performance.now();
              el.click();
              // a seguir ao 1.º fotograma já com a classe nova
              const ver = () =>
                requestAnimationFrame(() => {
                  if (!el.classList.contains("ocupado")) return ver();
                  const canal = new MessageChannel();
                  canal.port1.onmessage = () => resolver(performance.now() - inicio);
                  canal.port2.postMessage(0);
                });
              ver();
            }),
        ),
      );
    }
    const mediana = tempos.sort((a, b) => a - b)[3] as number;
    test.info().annotations.push({ type: "toque (ms)", description: tempos.map(Math.round).join(", ") });
    console.log(`toque com 1000 números, CPU 4x: ${tempos.map(Math.round).join(", ")} ms`);
    expect(mediana).toBeLessThan(100);
  });

  test("escolher um número não empurra os quadrados", async ({ page }) => {
    await abrir(page, 100);
    const topo = () =>
      page.getByTestId("quadro-grelha").evaluate((e) => Math.round(e.getBoundingClientRect().top + scrollY));
    const antes = await topo();
    await numero(page, 1).tap();
    expect(await topo()).toBe(antes);
    await page.getByTestId("quadro-libertar").tap();
    expect(await topo()).toBe(antes);
  });
});

for (const lingua of ["/de", "/ru", "/el", "/vi", "/uk", ""])
  test(`a 320 px nada transborda e os alvos têm 44 px (${lingua || "/pt"})`, async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 700 });
    await abrir(page, 1000, umEmCada(2, 1000), lingua);
    await numero(page, 2).click();
    await page.getByTestId("quadro-com-nomes").check();
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320);
    const pequenos = await page.locator(".quadro").evaluate((q) =>
      [...q.querySelectorAll<HTMLElement>("button, a.botao, .quadro-filtros label, .quadro-painel input")]
        .map((e) => ({ e, r: e.getBoundingClientRect() }))
        .filter(({ r }) => r.width > 0 && (r.height < 44 || r.width < 44))
        .map(({ e, r }) => `${e.dataset.testid ?? e.dataset.n ?? e.textContent} ${r.width}x${r.height}`),
    );
    expect(pequenos).toEqual([]);
    const cortados = await page
      .locator(".quadro button")
      .evaluateAll((todos) => todos.filter((b) => b.scrollWidth > b.clientWidth).map((b) => b.textContent));
    expect(cortados).toEqual([]);
  });

test("sem falhas de acessibilidade na grelha e no painel", async ({ page }) => {
  await abrir(page, 100, umEmCada(7, 100));
  await numero(page, 7).click();
  const { violations } = await new AxeBuilder({ page })
    .include(".quadro")
    .disableRules("color-contrast")
    .analyze(); // o contraste mede-se em contraste.spec.ts
  expect(violations.map((v) => `${v.id}: ${v.nodes[0]?.html}`)).toEqual([]);
});
