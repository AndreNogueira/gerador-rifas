import { type Browser, expect, type Page, test } from "@playwright/test";

// O que se vê enquanto a página carrega e quando a rede falha (sem o motor). `pnpm e2e -g carregamento`.

/** Abre uma página nova com rede e CPU lentas (telemóvel médio em 4G lento), sem *service worker* nem cache. */
async function abrirLento(browser: Browser, largura: number, altura: number): Promise<Page> {
  const contexto = await browser.newContext({
    viewport: { width: largura, height: altura },
    serviceWorkers: "block",
    locale: "pt-PT",
  });
  const page = await contexto.newPage();
  const cdp = await contexto.newCDPSession(page);
  await cdp.send("Network.enable");
  await cdp.send("Network.emulateNetworkConditions", {
    offline: false,
    latency: 150,
    downloadThroughput: 1_600_000 / 8,
    uploadThroughput: 750_000 / 8,
  });
  await cdp.send("Emulation.setCPUThrottlingRate", { rate: 4 });
  await page.addInitScript(() => {
    const w = window as unknown as { saltos: number };
    w.saltos = 0;
    new PerformanceObserver((lista) => {
      for (const e of lista.getEntries() as (PerformanceEntry & { value: number; hadRecentInput: boolean })[])
        if (!e.hadRecentInput) w.saltos += e.value;
    }).observe({ type: "layout-shift", buffered: true });
  });
  return page;
}

for (const [largura, altura] of [
  [390, 844],
  [1366, 768],
] as const)
  for (const caminho of ["/", "/criar", "/precario", "/editor", "/calculadora-de-rifa", "/changelog"])
    test(`carregamento: ${caminho} não salta com a rede lenta (${largura} px)`, async ({ browser }) => {
      const page = await abrirLento(browser, largura, altura);
      await page.goto(caminho, { waitUntil: "networkidle" });
      await expect(page.locator("footer.rodape")).toBeAttached();
      await expect(page.locator("main.conteudo > p[aria-busy], .pagina > p[aria-busy]")).toHaveCount(0);
      await page.waitForTimeout(500); // as letras e o último salto, se houver
      const saltos = await page.evaluate(() => (window as unknown as { saltos: number }).saltos);
      expect(saltos).toBeLessThan(0.05);
      await page.context().close();
    });

/** Onde ficam o cabeçalho, o ícone e o nome (só o que é igual na casca e no cabeçalho a sério). */
const geometria = (page: Page) =>
  page.evaluate(() => {
    const caixa = (s: string) => {
      const r = (document.querySelector(s) as Element).getBoundingClientRect();
      return { x: r.x, y: r.y, l: r.width, a: r.height };
    };
    const topo = caixa(".topo");
    return { alturaDoTopo: topo.a, icone: caixa(".topo .marca img"), nome: caixa(".topo .marca .nome") };
  });

for (const [largura, tatil, caminho, nome] of [
  [390, true, "/", "Gerador de Rifas"],
  [390, true, "/en/precario", "Raffle Generator"],
  [1366, false, "/de/criar", "Tombola-Generator"],
] as const)
  test(`carregamento: a casca de ${caminho} tem a geometria do cabeçalho a sério (${largura} px)`, async ({
    browser,
  }) => {
    const contexto = await browser.newContext({
      viewport: { width: largura, height: 800 },
      hasTouch: tatil,
      isMobile: tatil,
      serviceWorkers: "block",
    });
    const page = await contexto.newPage();
    let soltar = () => {};
    const espera = new Promise<void>((r) => {
      soltar = r;
    });
    await page.route(/\/assets\/index-.*\.js/, async (rota) => {
      await espera; // o JavaScript ainda não chegou: só o HTML e o CSS
      await rota.continue();
    });
    await page.goto(caminho, { waitUntil: "commit" });
    await expect(page.locator(".casca .nome")).toBeVisible();
    await expect(page.locator(".casca .nome")).toHaveText(nome);
    await page.evaluate(() => document.fonts.ready);
    const casca = await geometria(page);
    soltar();
    await expect(page.locator("header.topo .cluster")).toBeVisible();
    await page.evaluate(() => document.fonts.ready);
    await expect.poll(() => geometria(page)).toEqual(casca);
    await contexto.close();
  });

for (const [visual, largura, caminho] of [
  ["premiado", 390, "/en/precario"],
  ["premiado", 1366, "/de/criar"],
  ["terminal", 1366, "/"], // aqui (e no «jornal») o cabeçalho ficava em duas linhas para sempre
  ["jornal", 390, "/"],
] as const)
  test(`carregamento: com as letras atrasadas o cabeçalho de ${caminho} nunca parte para duas linhas (${visual}, ${largura} px)`, async ({
    browser,
  }) => {
    const contexto = await browser.newContext({
      viewport: { width: largura, height: 800 },
      hasTouch: largura < 500,
      isMobile: largura < 500,
      serviceWorkers: "block",
    });
    const page = await contexto.newPage();
    await page.addInitScript((v) => {
      localStorage.setItem("rifas.visual", v);
      const w = window as unknown as { alturas: number[] };
      w.alturas = [];
      // a altura com que cada fotograma é mesmo pintado: o `IntersectionObserver` mede-a no fim do fotograma, já depois do ajuste do cabeçalho. Lida
      // numa mensagem a seguir à pintura, uma letra que chegasse nesse instante dava duas linhas que nunca estiveram no ecrã (falhava 1 em 3)
      const quadro = () => {
        const topo = document.querySelector("header.topo");
        if (topo?.querySelector(".cluster")) {
          const medida = new IntersectionObserver(([e]) => {
            if (e) w.alturas.push(e.boundingClientRect.height);
            medida.disconnect();
          });
          medida.observe(topo);
        }
        requestAnimationFrame(quadro);
      };
      requestAnimationFrame(quadro);
    }, visual);
    await page.route("**/*.woff2", async (rota) => {
      await new Promise((r) => setTimeout(r, 400));
      await rota.continue();
    });
    await page.goto(caminho, { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    // o seletor de língua usa a letra do sistema, que muda de computador para computador: o medidor tem de sair com a mesma largura
    const [real, medido] = await page.evaluate(() =>
      [".cluster", ".cluster-medidor"].map(
        (s) => document.querySelector(`${s} [data-item="lingua"]`)?.getBoundingClientRect().width ?? 0,
      ),
    );
    if (real) expect(medido).toBeCloseTo(real, 0);
    const alturas = await page.evaluate(() => (window as unknown as { alturas: number[] }).alturas);
    expect(alturas.length).toBeGreaterThan(0);
    expect(Math.max(...alturas)).toBeLessThan(100); // uma linha tem 74 a 86 px; duas passam dos 120
    await contexto.close();
  });

test("carregamento: sem o ficheiro do preçário o cabeçalho fica e o botão recupera a página", async ({
  browser,
}) => {
  const contexto = await browser.newContext({
    viewport: { width: 390, height: 844 },
    isMobile: true,
    hasTouch: true,
    serviceWorkers: "block",
  });
  const page = await contexto.newPage();
  let cortado = true;
  const cortar = (padrao: RegExp) => page.route(padrao, (rota) => (cortado ? rota.abort() : rota.continue()));
  await cortar(/\/assets\/Precario-/);
  await cortar(/\/health$/);
  await page.goto("/precario");
  await expect(page.getByTestId("falha-da-pagina")).toContainText("Não foi possível falar com o servidor");
  await expect(page.getByTestId("nav-burger")).toBeVisible();
  cortado = false;
  await page.getByTestId("tentar-de-novo").click();
  await expect(page.getByTestId("precario-ocasiao")).toBeVisible();
  await contexto.close();
});

test("carregamento: o cartaz sem rede explica-se e recupera sozinho quando ela volta", async ({
  browser,
}) => {
  const contexto = await browser.newContext({
    viewport: { width: 390, height: 844 },
    isMobile: true,
    hasTouch: true,
    serviceWorkers: "block",
  });
  const page = await contexto.newPage();
  await page.goto("/cartaz");
  await expect(page.getByTestId("cartaz-previa")).toBeVisible();
  await contexto.setOffline(true);
  await page.getByTestId("cartaz-titulo").fill("Festa");
  await expect(page.getByTestId("cartaz-erro")).toContainText("Não foi possível falar com o servidor");
  await expect(page.getByTestId("cartaz-pdf")).toBeEnabled();
  await contexto.setOffline(false);
  await expect(page.getByTestId("cartaz-erro")).toHaveCount(0);
  await contexto.close();
});

test("carregamento: o catálogo do preçário pede-se em paralelo com o ficheiro da página", async ({
  browser,
}) => {
  const contexto = await browser.newContext({ serviceWorkers: "block" });
  const page = await contexto.newPage();
  let soltar = () => {};
  const espera = new Promise<void>((r) => {
    soltar = r;
  });
  await page.route(/\/assets\/Precario-/, async (rota) => {
    await espera;
    await rota.continue();
  });
  const catalogo = page.waitForRequest(/\/api\/precario\/catalogo/);
  await page.goto("/precario", { waitUntil: "commit" });
  await catalogo; // com o ficheiro da página ainda preso
  soltar();
  await expect(page.getByTestId("precario-ocasiao")).toBeVisible();
  await contexto.close();
});

test("carregamento: a app abre sem rede logo à 1.ª visita, e depois de uma versão nova", async ({
  browser,
}) => {
  const contexto = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const page = await contexto.newPage();
  const cdp = await contexto.newCDPSession(page);
  const abreSemRede = async (caminho: string, titulo: string) => {
    await cdp.send("Network.clearBrowserCache"); // só conta o que o service worker guardou
    await contexto.setOffline(true);
    await page.goto(caminho);
    await expect(page.locator("header.topo .cluster")).toBeVisible();
    await expect(page.locator("h1").first()).toHaveText(titulo);
    await contexto.setOffline(false);
  };
  await page.goto("/");
  const inicio = (await page.getByTestId("landing").locator("h1").textContent()) ?? "";
  await page.evaluate(() => navigator.serviceWorker.ready);
  await abreSemRede("/", inicio);
  await abreSemRede("/criar", "Gerador de Rifas"); // onde a app instalada abre: nunca foi visitada
  await expect(page.getByTestId("upload-template").or(page.getByTestId("dialogo")).first()).toBeAttached();

  // uma versão nova (o número vem do `/health`), aberta uma só vez com rede
  await contexto.route("**/health", (rota) => rota.fulfill({ json: { estado: "ok", versao: "99.0.0" } }));
  await page.goto("/");
  await expect.poll(() => page.evaluate(() => caches.keys())).toEqual(["rifas-casca-99.0.0"]);
  await abreSemRede("/", inicio);
  await contexto.close();
});

test("carregamento: em português as letras pedidas são só as `latin` (#293)", async ({ page }) => {
  for (const caminho of ["/", "/criar"]) {
    const pedidas: string[] = [];
    const anotar = (r: { url: () => string }) =>
      r.url().endsWith(".woff2") && pedidas.push(r.url().split("/assets/")[1] ?? "");
    page.on("request", anotar);
    await page.goto(caminho, { waitUntil: "networkidle" });
    page.off("request", anotar);
    expect(
      pedidas.filter((f) => !/-latin-wght/.test(f)),
      caminho,
    ).toEqual([]);
  }
});

// sem service worker: se ele tomar conta da página, é ele que vai buscar o ficheiro e o `page.route` já não o apanha (404)
test.describe("avisos de erro", () => {
  test.use({ serviceWorkers: "block" });

  test("um erro e uma promessa rejeitada no site dão um aviso cada ao servidor, sem a mensagem (#346)", async ({
    page,
  }) => {
    await page.addInitScript(() =>
      Object.defineProperty(navigator, "sendBeacon", { value: undefined, configurable: true }),
    ); // sem ele usa-se o `fetch`, e o Playwright vê o corpo do pedido
    const avisos: string[] = [];
    page.on("request", (r) => {
      if (r.url().endsWith("/api/erro-cliente")) avisos.push(r.postData() ?? "");
    });
    await page.route("**/assets/avaria.js", (rota) =>
      rota.fulfill({
        contentType: "text/javascript",
        body: 'Promise.reject(new RangeError("rifa da Maria")); setTimeout(() => { throw new TypeError("rifa da Maria"); }); setTimeout(() => { throw new TypeError("outra vez"); });',
      }),
    );
    await page.goto("/sorteio");
    await expect(page.getByTestId("sorteio-drand")).toBeVisible();
    const resposta = page.waitForResponse("**/api/erro-cliente");
    await page.addScriptTag({ url: "/assets/avaria.js" });
    expect((await resposta).status()).toBe(204);
    await expect.poll(() => avisos.length).toBe(2);
    await page.waitForTimeout(300); // o segundo erro igual não dá outro aviso
    expect(avisos.map((a) => JSON.parse(a)).sort((a, b) => a.tipo.localeCompare(b.tipo))).toEqual([
      { tipo: "erro", pagina: "/sorteio", classe: "TypeError" },
      { tipo: "promessa", pagina: "/sorteio", classe: "RangeError" },
    ]);
  });
});
