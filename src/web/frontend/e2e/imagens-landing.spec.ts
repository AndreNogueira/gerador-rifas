import { mkdir } from "node:fs/promises";
import { join } from "node:path";
import { expect, type Page, test } from "@playwright/test";
import { fixture } from "./ajuda";

// Tira os recortes da ferramenta que ilustram os 3 passos da página inicial («/»), um conjunto por língua.
// NÃO corre nos testes normais: `pnpm imagens-landing [lg ...]`. Escreve PNG em `test-results-landing/`, que
// `scripts/gerar_imagens_landing.py` converte para `public/landing/passo-<n>-<lg>.webp`. O aspeto do site mudou → volta a correr.
const GRAVAR = process.env.GRAVAR_LANDING;
const SAIDA = join(import.meta.dirname, "..", "test-results-landing");
const LINGUAS = (
  GRAVAR && GRAVAR !== "1"
    ? GRAVAR
    : "pt,pt-br,en,es,fr,de,it,nl,pl,ru,tr,ja,ko,zh,hi,cs,ro,sv,el,ca,uk,id,vi"
).split(",");
// um ecrã de telemóvel: o cartão da landing tem mais ou menos esta largura, por isso o texto do recorte lê-se
const VISTA = { width: 390, height: 900 };
const RECORTE = { width: 344, height: 206 };

async function recortar(page: Page, seletor: string, nome: string) {
  const alvo = page.locator(seletor).first();
  await alvo.scrollIntoViewIfNeeded();
  const caixa = await alvo.boundingBox();
  if (!caixa) throw new Error(`sem caixa para ${seletor}`);
  const y = caixa.y + (await page.evaluate(() => window.scrollY));
  const x = Math.max(0, caixa.x + (caixa.width - RECORTE.width) / 2);
  // o que ficava cortado a meio no fundo do recorte esconde-se: a imagem acaba em espaço livre, não em meia linha de texto
  await page.evaluate((fundo) => {
    for (const el of document.querySelectorAll<HTMLElement>(
      ".cartao :is(p, label, button, a, li, details)",
    )) {
      const r = el.getBoundingClientRect();
      if (r.top + window.scrollY < fundo && r.bottom + window.scrollY > fundo - 4)
        el.style.visibility = "hidden";
    }
  }, y + RECORTE.height);
  await page.screenshot({ path: join(SAIDA, nome), fullPage: true, clip: { x, y, ...RECORTE } });
}

test.describe("imagens da página inicial", () => {
  test.skip(!GRAVAR, "só com GRAVAR_LANDING=1 (pnpm imagens-landing)");
  test.setTimeout(120_000);
  for (const lg of LINGUAS) {
    test(`passos (${lg})`, async ({ browser, baseURL }) => {
      await mkdir(SAIDA, { recursive: true });
      const url = baseURL ?? "http://127.0.0.1:8123";
      const contexto = await browser.newContext({
        baseURL: url,
        viewport: VISTA,
        colorScheme: "light",
        deviceScaleFactor: 2,
      });
      await contexto.addCookies([
        { name: "rifas_tema", value: "claro", url },
        { name: "rifas_visual", value: "premiado", url },
        { name: "rifas_aviso", value: "1", url },
      ]);
      const page = await contexto.newPage();
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await page.waitForLoadState("networkidle");
      await page.getByTestId("upload-template").setInputFiles(fixture("template_exemplo.pdf"));
      await expect(page.getByTestId("estado-template")).toContainText("✔");
      await page.getByTestId("upload-algarismos").setInputFiles(fixture("digitos_exemplo.pdf"));
      await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
      await page.getByTestId("ate").fill("300");
      await page.getByTestId("nome").fill("rifa");
      // o recorte não mostra o n.º do cartão (na ferramenta «Números» é o 3, na landing é o passo 2) nem os cantos e entalhes
      await page.addStyleTag({
        content:
          ".cartao { mask: none !important; border-radius: 0 !important } .cartao h2 .numero { visibility: hidden }",
      });
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(500);
      await recortar(page, ".passo-1", `passo-1-${lg}.png`);
      await recortar(page, ".passo-3", `passo-2-${lg}.png`);
      await page.getByTestId("gerar").click();
      await expect(page.getByTestId("descarregar")).toBeVisible({ timeout: 90_000 });
      await page.waitForTimeout(500);
      await recortar(page, ".entrega", `passo-3-${lg}.png`);
      await contexto.close();
    });
  }
});
