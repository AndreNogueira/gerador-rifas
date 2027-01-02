import { mkdir, readFile } from "node:fs/promises";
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
// o nome do ficheiro que se vê no passo 3, na língua de cada um (como o utilizador o escreveria)
const NOME: Record<string, string> = {
  en: "raffle",
  fr: "tombola",
  de: "tombola",
  it: "lotteria",
  nl: "loterij",
  pl: "loteria",
  ru: "лотерея",
  tr: "çekiliş",
  ja: "くじ券",
  ko: "추첨권",
  zh: "抽奖券",
  hi: "रैफ़ल",
  cs: "tombola",
  ro: "tombola",
  sv: "lotteri",
  el: "λαχειοφόρος",
  uk: "лотерея",
  id: "undian",
  vi: "vé số",
};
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
      await page.getByTestId("nome").fill(NOME[lg] ?? "rifa");
      // o recorte não mostra o n.º do cartão (na ferramenta «Números» é o 3, na landing é o passo 2) nem os cantos e entalhes
      await page.addStyleTag({
        content:
          ".cartao { mask: none !important; border-radius: 0 !important } .cartao h2 .numero, .botao-topo { visibility: hidden !important }",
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

    // a imagem das redes sociais (`og:image`), com a letra e as cores do site
    test(`partilha (${lg})`, async ({ page, request, baseURL }) => {
      await mkdir(SAIDA, { recursive: true });
      const { textos } = (await (await request.get(`/api/textos/${lg}`)).json()) as {
        textos: Record<string, string>;
      };
      const nLinguas = ((await (await request.get("/api/linguas")).json()) as { linguas: unknown[] }).linguas
        .length;
      const icone = (await readFile(join(import.meta.dirname, "..", "public", "icone.svg"))).toString(
        "base64",
      );
      await page.setViewportSize({ width: 1200, height: 630 });
      const url = baseURL ?? "http://127.0.0.1:8123";
      await page.context().addCookies([
        { name: "rifas_tema", value: "claro", url },
        { name: "rifas_visual", value: "premiado", url }, // senão sai o tema da época (Natal, Halloween…)
      ]);
      await page.goto(lg === "pt" ? "/" : `/${lg}`);
      await expect(page.getByTestId("landing")).toBeVisible();
      await page.evaluate(
        ({ textos, icone, nLinguas }) => {
          const el = (etiqueta: string, estilo: string, texto = "") => {
            const e = document.createElement(etiqueta);
            e.style.cssText = estilo;
            e.textContent = texto;
            return e;
          };
          const letra = getComputedStyle(document.querySelector("h1") as Element).fontFamily;
          const fundo = el(
            "div",
            `position:fixed;inset:0;z-index:99999;display:flex;align-items:center;gap:60px;padding:0 64px;color:#fff;font-family:${letra};` +
              "background:radial-gradient(circle,#ffffff30 7px,transparent 8px) 20px 20px/64px 64px,linear-gradient(120deg,#5b2be0,#8a2be2 50%,#d92b8a)",
          );
          const img = el("img", "width:400px;height:400px;flex:none") as HTMLImageElement;
          img.src = `data:image/svg+xml;base64,${icone}`;
          const lado = el("div", "flex:1;min-width:0");
          lado.append(
            el("div", "font-size:76px;font-weight:800;line-height:1.08", textos.app_nome),
            el(
              "div",
              "font-size:38px;font-weight:500;line-height:1.25;margin:22px 0 30px",
              textos.web_lp_nome,
            ),
          );
          const pilulas = el("div", "display:flex;flex-wrap:wrap;gap:12px;font-size:26px;font-weight:700");
          pilulas.append(
            el(
              "span",
              "background:#ffd84d;color:#2a1065;border-radius:99px;padding:10px 24px",
              (textos.web_lp_vant_linguas ?? "").replace("{n_linguas}", String(nLinguas)),
            ),
            el(
              "span",
              "background:#4a1470;border-radius:99px;padding:10px 24px",
              `${textos.web_lp_vant_registo} · ${textos.web_lp_vant_marca}`,
            ),
          );
          lado.append(pilulas);
          fundo.append(img, lado);
          document.body.append(fundo);
          // uma palavra comprida («Lotterigenerator») encolhe em vez de se partir
          const titulo = lado.firstElementChild as HTMLElement;
          for (let t = 76; titulo.scrollWidth > titulo.clientWidth && t > 40; t -= 2)
            titulo.style.fontSize = `${t}px`;
          return img.decode();
        },
        { textos, icone, nLinguas },
      );
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: join(SAIDA, `partilha-${lg}.png`) });
    });
  }
});
