import { expect, test } from "@playwright/test";

// Issue #317: quem desenha a página a respeitar o `robots.txt` tem de ficar com o `h1` e o título que o servidor entregou.
// Aqui bloqueiam-se no browser os pedidos que o `robots.txt` servido proíbe e abrem-se todas as páginas `pt` do sitemap.

/** RFC 9309: de entre as regras cujo prefixo casa, ganha a mais comprida; em empate, `Allow`. */
function permitido(robots: string, caminho: string): boolean {
  let melhor = { comprimento: -1, permite: true };
  for (const linha of robots.split("\n")) {
    const [, tipo, prefixo] = /^(Allow|Disallow): (\S+)$/.exec(linha) ?? [];
    if (!tipo || !prefixo || !caminho.startsWith(prefixo)) continue;
    const permite = tipo === "Allow";
    if (prefixo.length > melhor.comprimento || (prefixo.length === melhor.comprimento && permite))
      melhor = { comprimento: prefixo.length, permite };
  }
  return melhor.permite;
}

test("com o robots.txt respeitado cada página mantém o h1 e o título servidos, sem abrir janelas", async ({
  page,
  request,
}) => {
  test.setTimeout(240_000);
  const robots = await (await request.get("/robots.txt")).text();
  const mapa = await (await request.get("/sitemap.xml")).text();
  // as páginas em português são as alternativas `hreflang="pt"` do sitemap (sem repetições)
  const paginas = [...new Set([...mapa.matchAll(/hreflang="pt" href="([^"]+)"/g)].map((m) => m[1] ?? ""))];
  expect(paginas.length).toBeGreaterThan(30);
  await page.route("**/*", (rota) => {
    const url = new URL(rota.request().url());
    return permitido(robots, url.pathname + url.search) ? rota.continue() : rota.abort();
  });
  for (const endereco of paginas) {
    const caminho = new URL(endereco).pathname;
    const html = await (await request.get(caminho)).text();
    const semEntidades = (s: string) =>
      s
        .replace(/&#x27;/g, "'")
        .replace(/&quot;/g, '"')
        .replace(/&amp;/g, "&");
    const h1 = semEntidades(/<h1>([^<]+)<\/h1>/.exec(html)?.[1] ?? "");
    const titulo = semEntidades(/<title>([^<]+)<\/title>/.exec(html)?.[1] ?? "");
    await page.goto(caminho, { waitUntil: "networkidle" });
    await expect.soft(page.locator(".seo-estatico"), caminho).toHaveCount(0); // o React já desenhou
    await expect.soft(page.locator("h1").first(), caminho).toHaveText(h1);
    await expect.soft(page, caminho).toHaveTitle(titulo);
    await expect.soft(page.getByTestId("dialogo-texto"), `${caminho}: abriu uma janela`).toHaveCount(0);
  }
});

// Issue #318: o React escrevia por cima o título servido (em `pt-br`, o de Portugal). A fonte é agora uma só (`/api/titulos`).
test("depois do JavaScript o título é o servido (pt, pt-br e en) e muda ao navegar", async ({
  page,
  request,
}) => {
  test.setTimeout(400_000);
  const mapa = await (await request.get("/sitemap.xml")).text();
  const paginas = [
    ...new Set(
      [...mapa.matchAll(/hreflang="(?:pt-PT|pt|pt-BR|en)" href="([^"]+)"/g)].map(
        (m) => new URL(m[1] ?? "").pathname,
      ),
    ),
  ];
  expect(paginas.length).toBe(32 * 3);
  const decodificar = (s: string) =>
    s
      .replace(/&#x27;/g, "'")
      .replace(/&quot;/g, '"')
      .replace(/&amp;/g, "&");
  const diferentes: string[] = [];
  for (const caminho of paginas) {
    const html = await (await request.get(caminho)).text();
    const servido = decodificar(/<title>([^<]*)<\/title>/.exec(html)?.[1] ?? "");
    const titulos = page.waitForResponse((r) => r.url().endsWith("/api/titulos"));
    await page.goto(caminho);
    await titulos;
    await page.waitForLoadState("networkidle");
    const final = await page.title();
    if (final !== servido) diferentes.push(`${caminho}: «${servido}» ≠ «${final}»`);
  }
  expect(diferentes).toEqual([]);

  // ao navegar dentro do site o título passa a ser o da página nova (o mesmo que o servidor lhe daria)
  await page.goto("/pt-br/como-fazer");
  await page.waitForLoadState("networkidle");
  const destino = await (await request.get("/pt-br/rifas-para-escolas")).text();
  await page.getByTestId("indice-escolas").click();
  await expect(page).toHaveTitle(decodificar(/<title>([^<]*)<\/title>/.exec(destino)?.[1] ?? ""));
});
