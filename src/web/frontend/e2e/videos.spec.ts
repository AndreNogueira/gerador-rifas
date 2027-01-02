import { mkdir, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { type Browser, expect, type Locator, type Page, test } from "@playwright/test";
import { abrirOpcoes, fixture } from "./ajuda";

// Grava os vídeos das funcionalidades (um por funcionalidade e por língua, em português e inglês) a partir da própria interface do site.
// NÃO corre nos testes normais: `pnpm videos` (GRAVAR_VIDEOS=1). Escreve `videos-gravados/web_<id>_<lg>.webm` e `.json` (o instante em que
// a preparação acaba: o começo, em que se carregam os ficheiros, corta-se depois). `scripts/videos_para_mp4.py` (na raiz do repositório)
// converte-os para `app/assets/video/web_<id>_<lg>.mp4`. Regra do projeto: uma funcionalidade nova leva a sua cena aqui (CLAUDE.md).
const GRAVAR = !!process.env.GRAVAR_VIDEOS;
const DESTINO = join(import.meta.dirname, "..", "videos-gravados"); // fora de test-results: o Playwright apaga essa pasta a cada execução
const LOGOTIPO = join(import.meta.dirname, "ficheiros", "logotipo.png");
const TAMANHO = { width: 1280, height: 720 };
// o endereço que as caixas «copiar ligação» mostram no vídeo, em vez do servidor onde se grava (#362)
const ENDERECO_PUBLICO = "https://gerador-rifas.onrender.com";
type Lg = "pt" | "en";
type Texto = (pt: string, en: string) => string;

const PALCO = `
(() => {
  const css = document.createElement("style");
  css.textContent = \`
    #__legenda { position: fixed; left: 50%; bottom: 22px; transform: translateX(-50%); max-width: 82%; z-index: 2147483646; pointer-events: none;
      background: rgba(20, 16, 40, .93); color: #fff; font: 600 26px/1.35 system-ui, sans-serif; padding: 14px 26px; border-radius: 14px;
      text-align: center; box-shadow: 0 6px 24px rgba(0,0,0,.35); transition: opacity .25s; }
    #__legenda:empty { opacity: 0; }
    #__cursor { position: fixed; top: 0; left: 0; width: 30px; height: 30px; z-index: 2147483647; pointer-events: none; transition: transform .05s linear;
      filter: drop-shadow(1px 2px 2px rgba(0,0,0,.5)); }
    #__barra { position: fixed; left: 50%; top: 10px; transform: translateX(-50%); z-index: 2147483645; pointer-events: none; width: 620px; height: 44px;
      border-radius: 22px; background: #fff; border: 2px solid #6a35f5; display: none; align-items: center; justify-content: space-between;
      padding: 0 16px; font: 500 18px system-ui; color: #333; box-shadow: 0 6px 24px rgba(0,0,0,.3); }
    #__barra b { display: inline-block; width: 30px; height: 30px; border-radius: 50%; background: #6a35f5; color: #fff; text-align: center; line-height: 30px;
      animation: __pulsa 1s ease-in-out infinite; }
    @keyframes __pulsa { 50% { transform: scale(1.35); } }
  \`;
  const montar = () => {
    document.head.appendChild(css);
    const l = document.createElement("div"); l.id = "__legenda"; document.body.appendChild(l);
    const b = document.createElement("div"); b.id = "__barra"; b.innerHTML = "<span>https://</span><b>⊕</b>"; document.body.appendChild(b);
    const c = document.createElement("div"); c.id = "__cursor";
    c.innerHTML = '<svg viewBox="0 0 24 24" width="30" height="30"><path d="M3 2l7 19 3-8 8-3z" fill="#fff" stroke="#111" stroke-width="1.5" stroke-linejoin="round"/></svg>';
    document.body.appendChild(c);
    addEventListener("mousemove", (e) => { c.style.transform = "translate(" + e.clientX + "px," + e.clientY + "px)"; }, true);
  };
  if (document.body) montar(); else addEventListener("DOMContentLoaded", montar);
  setInterval(() => {
    for (const c of document.querySelectorAll("input, textarea"))
      if (c.value.includes(location.origin)) c.value = c.value.split(location.origin).join("${ENDERECO_PUBLICO}");
  }, 100);
})();`;

const pausa = (page: Page, ms = 1800) => page.waitForTimeout(ms);

async function legenda(page: Page, texto: string, ms = 2200) {
  await page.evaluate((t) => {
    const l = document.getElementById("__legenda");
    if (l) l.textContent = t;
  }, texto);
  if (ms) await pausa(page, ms);
}

async function ir(page: Page, alvo: Locator) {
  await alvo.scrollIntoViewIfNeeded();
  const b = await alvo.boundingBox();
  if (b) await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 28 });
}

async function clicar(page: Page, alvo: Locator) {
  await ir(page, alvo);
  await pausa(page, 350);
  await alvo.click();
}

/** Clicar numa opção de um painel flutuante: sem `scrollIntoView` (rolar a página fecha o painel), só o cursor a ir até lá. */
async function clicarNoPainel(page: Page, alvo: Locator) {
  const b = await alvo.boundingBox();
  if (b) await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 28 });
  await pausa(page, 350);
  await alvo.click();
}

async function escrever(page: Page, alvo: Locator, texto: string) {
  await ir(page, alvo);
  await alvo.click();
  await alvo.fill("");
  await alvo.pressSequentially(texto, { delay: 95 });
}

async function carregar(page: Page, input: Locator, ficheiro: string) {
  await ir(page, input.locator("xpath=.."));
  await pausa(page, 400);
  await input.setInputFiles(ficheiro);
}

/** Abre a página e carrega o template e os algarismos (a parte que se corta do vídeo). */
async function preparar(page: Page, template: string, algarismos: string, lg: Lg) {
  // a língua vem do URL, não do browser (sem prefixo é sempre português: ver `src/web/frontend/src/rota.tsx`)
  await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
  await abrirOpcoes(page);
  await expect(page.getByTestId("upload-template")).toBeAttached();
  await page.getByTestId("upload-template").setInputFiles(fixture(template));
  await expect(page.getByTestId("estado-template")).toContainText("✔");
  await page.getByTestId("upload-algarismos").setInputFiles(fixture(algarismos));
  await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
  await page.waitForTimeout(500);
}

const UMA_RIFA = ["template_exemplo_1_rifa.pdf", "digitos_exemplo.png"] as const;
const VARIAS = ["template_exemplo.pdf", "digitos_exemplo.pdf"] as const;

interface Cena {
  id: string;
  prefixo?: string;
  template?: readonly [string, string];
  rodar: (page: Page, T: Texto, lg: Lg) => Promise<void>;
}

const CENAS: Cena[] = [
  {
    id: "series",
    template: VARIAS,
    rodar: async (page, T) => {
      await legenda(page, T("Séries, prefixos e números a saltar", "Series, prefixes and skipped numbers"));
      await escrever(page, page.getByTestId("ate"), "30");
      await legenda(
        page,
        T(
          "Escreva os prefixos separados por vírgulas: cada um é uma série",
          "Type the prefixes separated by commas: each one is a series",
        ),
        1200,
      );
      await escrever(page, page.getByTestId("prefixos"), "A-, B-");
      await pausa(page, 1500);
      await legenda(
        page,
        T("Números que não se imprimem: 13 e de 20 a 22", "Numbers that are not printed: 13 and 20 to 22"),
        1200,
      );
      await escrever(page, page.getByTestId("saltar"), "13, 20-22");
      await legenda(
        page,
        T(
          "O resumo conta só o que se imprime, série a série",
          "The summary counts only what gets printed, series by series",
        ),
        2600,
      );
      await legenda(page, T("Cada série pode ter a sua cor", "Each series can have its own color"), 800);
      await clicar(page, page.getByTestId("cor-serie"));
      await pausa(page, 800);
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("visor")).toBeVisible();
      await legenda(
        page,
        T(
          "A pré-visualização mostra o prefixo A- e a cor da série",
          "The preview shows the A- prefix and the series color",
        ),
        3600,
      );
      await legenda(
        page,
        T("Cada série sai nos seus próprios PDFs", "Each series comes out in its own PDFs"),
        2600,
      );
    },
  },
  {
    id: "lista",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await abrirOpcoes(page);
      await legenda(page, T("Lista de bilhetes e folha de controlo", "Ticket list and control sheet"), 2000);
      await escrever(page, page.getByTestId("ate"), "120");
      await escrever(page, page.getByTestId("nome"), T("Rifa de Natal", "Christmas raffle"));
      await legenda(
        page,
        T(
          "Não precisa de modelo: usa só o intervalo e o nome",
          "No template needed: it only uses the range and the name",
        ),
        2600,
      );
      await legenda(
        page,
        T("«Exportar lista» dá um CSV que abre no Excel", "“Export list” gives a CSV that opens in Excel"),
        800,
      );
      const [csv] = await Promise.all([
        page.waitForEvent("download"),
        clicar(page, page.getByTestId("exportar-csv")),
      ]);
      await csv.path();
      await legenda(
        page,
        T(
          "Um bilhete por linha, com Nome, Contacto e Pago para preencher",
          "One ticket per row, with Name, Contact and Paid to fill in",
        ),
        3200,
      );
      await legenda(
        page,
        T(
          "A folha de controlo é um PDF para imprimir e ir marcando quem pagou",
          "The control sheet is a PDF to print and tick off who paid",
        ),
        800,
      );
      const [pdf] = await Promise.all([
        page.waitForEvent("download"),
        clicar(page, page.getByTestId("exportar-controlo")),
      ]);
      await pdf.path();
      await legenda(
        page,
        T("36 bilhetes por página, com uma caixa de «pago»", "36 tickets per page, with a “paid” box"),
        3200,
      );
    },
  },
  {
    id: "marcas",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("Marcas de corte", "Crop marks"), 1800);
      await legenda(
        page,
        T(
          "Com uma só rifa repetida na folha, a margem deve ter 3 mm ou mais",
          "With a single ticket repeated on the sheet, the margin must be 3 mm or more",
        ),
        3000,
      );
      await clicar(page, page.getByTestId("marcas"));
      await legenda(page, T("Ligue «Marcas de corte»", "Turn on “Crop marks”"), 1600);
      await escrever(page, page.getByTestId("ate"), "20");
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("visor")).toBeVisible();
      await legenda(
        page,
        T(
          "Os traços nas margens prolongam as linhas de corte",
          "The marks in the margins extend the cutting lines",
        ),
        4200,
      );
    },
  },
  {
    id: "galeria",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await abrirOpcoes(page);
      await legenda(
        page,
        T("Sem modelo do Canva? Use a galeria", "No Canva template? Use the gallery"),
        2200,
      );
      await clicar(page, page.getByTestId("galeria").locator("summary"));
      await clicar(page, page.getByTestId("galeria-desenho"));
      await legenda(page, T("Escolha um dos 25 desenhos", "Pick one of the 25 designs"), 2200);
      await clicarNoPainel(
        page,
        page.getByRole("listbox").getByRole("option", { name: "Natal", exact: true }),
      );
      await escrever(page, page.getByTestId("galeria-titulo"), T("Rifa de Natal", "Christmas raffle"));
      await expect(page.getByTestId("galeria-previa")).toBeVisible();
      await escrever(page, page.getByTestId("galeria-premio-1"), T("Cabaz de Natal", "Christmas hamper"));
      await escrever(page, page.getByTestId("galeria-premio-2"), T("Vale de compras", "Shopping voucher"));
      await legenda(
        page,
        T(
          "Os prémios vêm numerados e cada campo mostra o limite de letras",
          "The prizes are numbered and every field shows its character limit",
        ),
        2800,
      );
      await clicar(page, page.getByTestId("galeria-data"));
      await legenda(
        page,
        T(
          "A data escolhe-se num calendário na língua do site",
          "The date is picked in a calendar in the site's language",
        ),
        2600,
      );
      await clicarNoPainel(page, page.getByTestId("galeria-data-seguinte"));
      await clicarNoPainel(
        page,
        page.locator('[data-testid="galeria-data-calendario"] .calendario-dia:not(.fora)[data-iso$="-24"]'),
      );
      await pausa(page, 1200);
      await escrever(page, page.getByTestId("galeria-preco"), "2 €");
      await legenda(
        page,
        T("O preço e o n.º da autorização são opcionais", "The price and the licence number are optional"),
        2400,
      );
      await page.getByTestId("galeria-tamanho").selectOption("medio");
      await legenda(
        page,
        T("Escolha 5, 8 ou 10 bilhetes por folha A4", "Choose 5, 8 or 10 tickets per A4 sheet"),
        2600,
      );
      await legenda(
        page,
        T(
          "Escreva o título, a organização, os prémios e a data",
          "Write the title, the organization, the prizes and the date",
        ),
        3000,
      );
      await clicar(page, page.getByTestId("galeria-usar"));
      await expect(page.getByTestId("estado-template")).toContainText("galeria-natal.pdf");
      await legenda(
        page,
        T(
          "«Usar este desenho»: o modelo e os algarismos ficam prontos",
          "“Use this template”: the template and the digits are ready",
        ),
        3200,
      );
      await legenda(
        page,
        T("Só falta escolher os números e gerar", "All that is left is choosing the numbers and generating"),
        2400,
      );
    },
  },
  {
    id: "numeradas",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await abrirOpcoes(page);
      await legenda(
        page,
        T("Precisa de etiquetas com um número em cada uma?", "Need labels with a number on each one?"),
        2400,
      );
      await clicar(page, page.getByTestId("numeradas").locator("summary"));
      await expect(page.getByTestId("numeradas-previa")).toBeVisible();
      await legenda(page, T("Escolha um tamanho sugerido…", "Pick a suggested size…"), 1800);
      await ir(page, page.getByTestId("numeradas-formato"));
      await page.getByTestId("numeradas-formato").selectOption("48x25");
      await expect(page.getByTestId("numeradas-por-folha")).toContainText("44");
      await legenda(
        page,
        T("…e veja logo quantas cabem numa folha A4", "…and see right away how many fit on an A4 sheet"),
        2600,
      );
      await page.getByTestId("numeradas-formato").selectOption("livre");
      await escrever(page, page.getByTestId("numeradas-largura"), "60");
      await escrever(page, page.getByTestId("numeradas-altura"), "30");
      await legenda(
        page,
        T("Ou escreva o seu tamanho, em milímetros", "Or type your own size, in millimetres"),
        2400,
      );
      await ir(page, page.getByTestId("numeradas-estilo"));
      await page.getByTestId("numeradas-estilo").selectOption("faixa");
      await escrever(page, page.getByTestId("numeradas-titulo"), T("Bengaleiro", "Cloakroom"));
      await escrever(page, page.getByTestId("numeradas-texto"), T("Guarde esta senha", "Keep this ticket"));
      await expect(page.getByTestId("numeradas-previa")).toBeVisible();
      await legenda(
        page,
        T(
          "Estilo, título e linha de baixo: o número fica ao meio, o maior que couber",
          "Style, title and bottom line: the number sits in the middle, as big as it fits",
        ),
        3000,
      );
      await clicar(page, page.getByTestId("numeradas-usar"));
      await expect(page.getByTestId("estado-template")).toContainText("etiquetas-livre.pdf");
      await legenda(
        page,
        T(
          "O gerador numera-as e enche cada folha com o máximo que couber",
          "The generator numbers them and fills each sheet with as many as fit",
        ),
        3200,
      );
    },
  },
  {
    id: "editor",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await abrirOpcoes(page);
      await legenda(
        page,
        T("Sem Canva? Desenhe a sua rifa no editor", "No Canva? Design your ticket in the editor"),
        2200,
      );
      await clicar(page, page.getByTestId("ligacao-editor"));
      await expect(page.getByTestId("editor-tela")).toBeVisible();
      await legenda(
        page,
        T("Começa com um modelo de rifa com talão", "It starts with a sample ticket with a stub"),
        2400,
      );
      await clicar(page, page.getByTestId("el-texto").first());
      await escrever(page, page.getByTestId("editor-texto"), T("RIFA DE NATAL", "CHRISTMAS RAFFLE"));
      await legenda(
        page,
        T(
          "Escolha um elemento e mude o texto, a cor e o tamanho",
          "Pick an element and change its text, color and size",
        ),
        3000,
      );
      const alvo = page.getByTestId("el-texto").nth(1);
      const caixa = await alvo.boundingBox();
      if (caixa) {
        await page.mouse.move(caixa.x + caixa.width / 2, caixa.y + caixa.height / 2);
        await page.mouse.down();
        await page.mouse.move(caixa.x + caixa.width / 2 + 90, caixa.y + caixa.height / 2 + 6, { steps: 14 });
        await page.mouse.up();
      }
      await legenda(
        page,
        T(
          "Arraste os elementos para o sítio (ou use as setas)",
          "Drag the elements into place (or use the arrow keys)",
        ),
        2800,
      );
      await clicar(page, page.getByTestId("editor-duplicar"));
      await legenda(
        page,
        T(
          "Duplicar, desfazer e refazer (Ctrl+D, Ctrl+Z, Ctrl+Y)",
          "Duplicate, undo and redo (Ctrl+D, Ctrl+Z, Ctrl+Y)",
        ),
        2200,
      );
      await clicar(page, page.getByTestId("editor-desfazer"));
      await pausa(page, 900);
      await page.getByTestId("editor-ficheiro").setInputFiles(LOGOTIPO);
      await legenda(page, T("Junte o logótipo da associação", "Add your association's logo"), 2600);
      await clicar(page, page.getByTestId("editor-tras"));
      await pausa(page, 900);
      await clicar(page, page.getByTestId("add-retangulo"));
      await legenda(
        page,
        T(
          "Junte textos, retângulos, linhas e o número 0001 (uma ou duas vezes)",
          "Add texts, rectangles, lines and the number 0001 (once or twice)",
        ),
        3200,
      );
      await clicar(page, page.getByTestId("editor-apagar"));
      await clicar(page, page.getByTestId("editor-usar"));
      await expect(page.getByTestId("estado-template")).toContainText("editor");
      await legenda(
        page,
        T(
          "«Usar este desenho»: o modelo e os algarismos ficam prontos",
          "“Use this template”: the template and the digits are ready",
        ),
        3200,
      );
      await legenda(
        page,
        T("Só falta escolher os números e gerar", "All that is left is choosing the numbers and generating"),
        2400,
      );
    },
  },
  {
    id: "marca",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("Marca própria: cor e logótipo", "Your brand: color and logo"), 1800);
      await legenda(page, T("Escolha a cor dos números", "Choose the color of the numbers"), 800);
      await ir(page, page.getByTestId("cor-numeros"));
      await page.getByTestId("cor-numeros").fill("#c1121f");
      await pausa(page, 1500);
      await legenda(
        page,
        T("Carregue o logótipo da associação (PNG ou JPG)", "Upload the association's logo (PNG or JPG)"),
        800,
      );
      await carregar(page, page.getByTestId("upload-logotipo"), LOGOTIPO);
      await expect(page.getByTestId("logotipo-nome")).toBeVisible();
      await pausa(page, 1500);
      await legenda(page, T("Escolha o canto e o tamanho", "Choose the corner and the size"), 800);
      await page.getByTestId("logo-posicao").selectOption({ index: 0 });
      await page.getByTestId("logo-tamanho").fill("30");
      await pausa(page, 1200);
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("visor")).toBeVisible();
      await legenda(
        page,
        T("O logótipo e a cor aparecem em cada rifa", "The logo and the color appear on every ticket"),
        4000,
      );
    },
  },
  {
    id: "assinatura",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("Assinatura no bilhete", "Signature on the ticket"), 1800);
      await clicar(page, page.getByTestId("assinatura"));
      await legenda(
        page,
        T(
          "Ligue esta caixa para mostrar o endereço do site no rodapé",
          "Turn on this box to show the site's address in the footer",
        ),
        2200,
      );
      await escrever(page, page.getByTestId("ate"), "10");
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("visor")).toBeVisible();
      await legenda(
        page,
        T(
          "Fica desligada por omissão; só aparece se a ligar",
          "It is off by default and only appears if you turn it on",
        ),
        3600,
      );
    },
  },
  {
    id: "qr",
    template: UMA_RIFA,
    rodar: async (page, T) => {
      await legenda(page, T("QR em cada bilhete", "A QR code on every ticket"), 1800);
      await clicar(page, page.getByTestId("qr"));
      await legenda(page, T("Ligue «QR de verificação»", "Turn on “Verification QR”"), 1800);
      await legenda(
        page,
        T("Escolha o canto e o tamanho do código", "Choose the corner and the size of the code"),
        1800,
      );
      await escrever(page, page.getByTestId("ate"), "10");
      await clicar(page, page.getByTestId("previa"));
      await expect(page.getByTestId("visor")).toBeVisible();
      await legenda(
        page,
        T("Cada bilhete leva o seu código QR", "Each ticket carries its own QR code"),
        3600,
      );
      await legenda(
        page,
        T(
          "Ler o QR confirma que o código foi emitido por este serviço para aquele bilhete",
          "Scanning it confirms the code was issued by this service for that ticket",
        ),
        4200,
      );
      await legenda(
        page,
        T("Não prova que foi pago nem que ganhou", "It does not prove it was paid or has won"),
        3000,
      );
    },
  },
  {
    id: "precario",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/precario" : `/${lg}/precario`);
      await expect(page.getByTestId("precario-previa-img")).toBeVisible();
      await legenda(
        page,
        T("Um preçário pronto a imprimir para a sua festa", "A price list ready to print for your event"),
        2400,
      );
      await page.getByTestId("precario-ocasiao").selectOption("festa_popular");
      await expect(page.getByTestId("precario-previa-img")).toBeVisible();
      await legenda(
        page,
        T(
          "A ocasião traz o desenho e os artigos sugeridos",
          "The occasion brings the design and the suggested items",
        ),
        2600,
      );
      await clicar(page, page.getByTestId("precario-artigo-pizza"));
      await legenda(
        page,
        T("Marque ou desmarque artigos do catálogo", "Tick or untick items from the catalogue"),
        2400,
      );
      await escrever(page, page.getByTestId("precario-preco-agua"), "1,5");
      await escrever(page, page.getByTestId("precario-preco-cerveja"), "2");
      await escrever(page, page.getByTestId("precario-preco-pizza"), "4,5");
      await legenda(
        page,
        T("Escreva os preços: sem preço fica um traço", "Type the prices: with no price a line is left"),
        2600,
      );
      await page.getByTestId("precario-pais").selectOption("BR");
      await legenda(
        page,
        T(
          "O país escolhe a moeda e o formato dos números",
          "The country picks the currency and the number format",
        ),
        2800,
      );
      await clicar(page, page.getByTestId("precario-inventada"));
      await escrever(page, page.getByTestId("precario-inv-nome"), T("fichas", "tokens"));
      await legenda(
        page,
        T("Ou uma moeda inventada, como fichas", "Or a made-up currency, like tokens"),
        2800,
      );
      await escrever(page, page.getByTestId("precario-titulo"), T("Festa da escola", "School party"));
      await clicar(page, page.getByTestId("precario-pdf"));
      await legenda(page, T("Descarregue o PDF e imprima", "Download the PDF and print it"), 2800);
    },
  },
  {
    id: "vales",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/precario" : `/${lg}/precario`);
      await expect(page.getByTestId("precario-previa-img")).toBeVisible();
      await legenda(
        page,
        T("Com uma moeda inventada, faça também os vales", "With a made-up currency, make the vouchers too"),
        2600,
      );
      await clicar(page, page.getByTestId("precario-inventada"));
      await escrever(page, page.getByTestId("precario-inv-nome"), T("fichas", "tokens"));
      await expect(page.getByTestId("vales-previa")).toBeVisible();
      await page.getByTestId("vales").scrollIntoViewIfNeeded();
      await legenda(
        page,
        T("O vale sai com o desenho do preçário", "The voucher comes out in the price list's design"),
        2800,
      );
      await escrever(page, page.getByTestId("vales-quantidade"), "2");
      await escrever(
        page,
        page.getByTestId("vales-nota"),
        T("Válido só na festa", "Valid only at the party"),
      );
      await legenda(
        page,
        T("Escolha quantas fichas vale cada vale", "Choose how many tokens each voucher is worth"),
        2800,
      );
      await clicar(page, page.getByTestId("vales-criar"));
      await expect(page.getByTestId("estado-template")).toContainText("✔");
      await legenda(
        page,
        T(
          "O gerador numera os vales: séries, QR de verificação e folhas",
          "The generator numbers the vouchers: series, verification QR and sheets",
        ),
        3200,
      );
    },
  },
  {
    id: "etiquetas",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/precario" : `/${lg}/precario`);
      await expect(page.getByTestId("precario-previa-img")).toBeVisible();
      await legenda(
        page,
        T(
          "Paga-se num sítio e levanta-se noutro? Faça etiquetas por artigo",
          "Pay in one place and pick up in another? Make a ticket per item",
        ),
        2800,
      );
      await page.getByTestId("precario-combo").scrollIntoViewIfNeeded();
      await page.getByTestId("precario-combo-artigo-1").selectOption("agua");
      await page.getByTestId("precario-combo-artigo-2").selectOption("bolo");
      await legenda(
        page,
        T("Um combo junta artigos de secções diferentes", "A combo joins items from different sections"),
        2600,
      );
      await clicar(page, page.getByTestId("precario-combo-juntar"));
      await page.getByTestId("precario-etiquetas").scrollIntoViewIfNeeded();
      await legenda(
        page,
        T(
          "Diga onde se levanta cada secção: o bar, a cozinha…",
          "Say where each section is picked up: the bar, the kitchen…",
        ),
        2800,
      );
      const zonas = page.locator('[data-testid^="etiquetas-zona-"]');
      const nomes = [T("Bar", "Bar"), T("Cozinha", "Kitchen"), T("Doces", "Sweets"), T("Jogos", "Games")];
      for (let i = 0; i < Math.min(await zonas.count(), nomes.length); i++) {
        await escrever(page, zonas.nth(i), nomes[i] ?? "");
      }
      await escrever(page, page.getByTestId("etiquetas-copias"), "10");
      await legenda(
        page,
        T(
          "Escolha quantas etiquetas de cada artigo imprimir",
          "Choose how many tickets of each item to print",
        ),
        2800,
      );
      await clicar(page, page.getByTestId("etiquetas-ver"));
      await expect(page.getByTestId("etiquetas-previa")).toBeVisible();
      await page.getByTestId("etiquetas-previa").scrollIntoViewIfNeeded();
      await legenda(
        page,
        T(
          "24 por folha A4, com guias de corte e uma cor por zona",
          "24 per A4 sheet, with cutting guides and one color per zone",
        ),
        3200,
      );
    },
  },
  {
    id: "sorteio",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await expect(page.getByTestId("sorteio-sortear")).toBeVisible();
      await legenda(page, T("Sorteio verificável", "Verifiable draw"), 1800);
      await escrever(page, page.getByTestId("sorteio-de"), "1");
      await escrever(page, page.getByTestId("sorteio-ate"), "500");
      await escrever(page, page.getByTestId("sorteio-n"), "3");
      await legenda(
        page,
        T("O intervalo de números e quantos sortear", "The range of numbers and how many to draw"),
        2200,
      );
      await legenda(
        page,
        T(
          "O código público do sorteio: algo que ninguém controla, como a aleatoriedade do drand",
          "The public draw code: something nobody controls, like drand's randomness",
        ),
        1200,
      );
      await escrever(
        page,
        page.getByTestId("sorteio-semente"),
        T("drand:5678901:9f2c4b7ae1d3", "drand:5678901:9f2c4b7ae1d3"),
      );
      await pausa(page, 800);
      await clicar(page, page.getByTestId("sorteio-sortear"));
      await expect(page.getByTestId("sorteio-resultado")).toBeVisible();
      await legenda(
        page,
        T("Os números saem pela ordem do sorteio", "The numbers come out in draw order"),
        3200,
      );
      await legenda(
        page,
        T(
          "Quem repetir com os mesmos dados obtém sempre o mesmo resultado",
          "Anyone repeating it with the same data always gets the same result",
        ),
        3600,
      );
      await clicar(page, page.getByTestId("sorteio-copiar"));
      await legenda(
        page,
        T(
          "«Copiar ligação» partilha o sorteio para os outros o confirmarem",
          "“Copy link” shares the draw so others can confirm it",
        ),
        3200,
      );
    },
  },
  {
    id: "vencedor",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await escrever(page, page.getByTestId("sorteio-de"), "1");
      await escrever(page, page.getByTestId("sorteio-ate"), "100");
      await escrever(
        page,
        page.getByTestId("sorteio-semente"),
        T("festa-da-escola-2026", "school-party-2026"),
      );
      await clicar(page, page.getByTestId("sorteio-sortear"));
      await expect(page.getByTestId("sorteio-resultado")).toBeVisible();
      await legenda(page, T("Cartão do vencedor", "Winner's card"), 1800);
      await escrever(page, page.getByTestId("cartao-premio"), T("Cabaz de Natal", "Christmas hamper"));
      await legenda(
        page,
        T(
          "Escreva o prémio: o número sorteado já está escolhido",
          "Enter the prize: the drawn number is already selected",
        ),
        2600,
      );
      await clicar(page, page.getByTestId("sorteio-cartao-descarregar"));
      await legenda(
        page,
        T(
          "Um PDF pronto a mostrar no palco ou na cerimónia",
          "A PDF ready to show on stage or at the ceremony",
        ),
        2800,
      );
    },
  },
  {
    id: "premios",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/sorteio" : `/${lg}/sorteio`);
      await escrever(page, page.getByTestId("sorteio-de"), "1");
      await escrever(page, page.getByTestId("sorteio-ate"), "100");
      await clicar(page, page.getByTestId("sorteio-modo-premios"));
      await legenda(
        page,
        T("Vários prémios, cada um com o seu código", "Multiple prizes, each with its own code"),
        2400,
      );
      await escrever(page, page.getByTestId("sorteio-premio-0-semente"), T("1-premio-2026", "1-prize-2026"));
      await clicar(page, page.getByTestId("sorteio-premio-mais"));
      await escrever(page, page.getByTestId("sorteio-premio-1-semente"), T("2-premio-2026", "2-prize-2026"));
      await legenda(
        page,
        T(
          "O 1.º e o 2.º prémio, cada um com o seu próprio código",
          "The 1st and 2nd prize, each with its own code",
        ),
        2600,
      );
      await clicar(page, page.getByTestId("sorteio-sortear"));
      await expect(page.getByTestId("sorteio-resultado")).toBeVisible();
      await legenda(
        page,
        T(
          "O número do 1.º prémio nunca pode sair ao 2.º",
          "The 1st prize's number can never come out for the 2nd",
        ),
        2800,
      );
    },
  },
  {
    id: "whatsapp",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
      await abrirOpcoes(page);
      await legenda(page, T("Mensagem para o comprador", "Message for the buyer"), 1800);
      await clicar(page, page.getByTestId("abrir-mensagem-comprador"));
      await expect(page.getByTestId("mensagem-comprador")).toBeVisible();
      await legenda(
        page,
        T(
          "O número do bilhete (da folha de controlo em papel)",
          "The ticket number (from the paper control sheet)",
        ),
        2200,
      );
      await escrever(page, page.getByTestId("msg-comprador-numero"), "0047");
      await escrever(page, page.getByTestId("msg-comprador-nome"), T("Maria", "Maria"));
      await legenda(page, T("O nome é opcional", "The name is optional"), 1400);
      await escrever(page, page.getByTestId("msg-comprador-quando"), T("sábado às 20h", "Saturday at 8pm"));
      await legenda(
        page,
        T(
          "A mensagem já escrita, nada se envia nem se guarda",
          "The message already written, nothing is sent or saved",
        ),
        2600,
      );
      await ir(page, page.getByTestId("msg-comprador-whatsapp"));
      await legenda(
        page,
        T(
          "Abre o WhatsApp já com o texto, para escolher o contacto",
          "Opens WhatsApp with the text ready, to pick the contact",
        ),
        2800,
      );
    },
  },
  {
    id: "calculadora",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/calculadora-de-rifa" : `/${lg}/calculadora-de-rifa`);
      await legenda(page, T("Calculadora de rentabilidade da rifa", "Raffle profitability calculator"), 2000);
      await escrever(page, page.getByTestId("calc-custo-premios"), "150");
      await escrever(page, page.getByTestId("calc-outros-custos"), "50");
      await legenda(page, T("Custo dos prémios e outros custos", "Cost of the prizes and other costs"), 2000);
      await escrever(page, page.getByTestId("calc-preco-bilhete"), "2");
      await escrever(page, page.getByTestId("calc-n-bilhetes"), "200");
      await legenda(
        page,
        T("Preço do bilhete e quantos espera vender", "Ticket price and how many you expect to sell"),
        2200,
      );
      await expect(page.getByTestId("calc-resultados")).toBeVisible();
      await legenda(
        page,
        T(
          "A receita, o lucro e os bilhetes para cobrir os custos aparecem logo",
          "The revenue, the profit and the tickets to cover costs appear right away",
        ),
        3600,
      );
      await legenda(page, T("Tudo calculado no seu browser", "Everything calculated in your browser"), 2400);
    },
  },
  {
    id: "reconciliar",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/calculadora-de-rifa" : `/${lg}/calculadora-de-rifa`);
      await page.getByTestId("reconciliar").scrollIntoViewIfNeeded();
      await legenda(
        page,
        T("Reconciliar vendas depois de vender", "Cash sales reconciliation after selling"),
        2200,
      );
      await escrever(page, page.getByTestId("reconciliar-preco-bilhete"), "2");
      await escrever(page, page.getByTestId("reconciliar-vendidos"), "180");
      await legenda(
        page,
        T("O preço do bilhete e quantos venderam", "The ticket price and how many were sold"),
        2000,
      );
      await escrever(page, page.getByTestId("reconciliar-entregue"), "350");
      await legenda(
        page,
        T(
          "Quanto dinheiro receberam da folha de controlo",
          "How much cash was handed in from the control sheet",
        ),
        2400,
      );
      await expect(page.getByTestId("reconciliar-resultados")).toBeVisible();
      await legenda(
        page,
        T(
          "O gerador diz logo quanto devia ter e se falta ou sobra dinheiro",
          "The generator shows what it should be and whether cash is missing or extra",
        ),
        3200,
      );
    },
  },
  {
    id: "calendario",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/calendario-de-atividades" : `/${lg}/calendario-de-atividades`);
      await expect(page.getByTestId("calendario-previa")).toBeVisible();
      await legenda(page, T("Calendário de atividades", "Activity calendar"), 2000);
      await escrever(page, page.getByTestId("calendario-titulo"), T("Festa de Verão", "Summer Fair"));
      await escrever(
        page,
        page.getByTestId("calendario-atividade-0-nome"),
        T("Torneio de futebol", "Football tournament"),
      );
      await escrever(page, page.getByTestId("calendario-atividade-0-local"), T("Campo", "Pitch"));
      await legenda(
        page,
        T("Cada atividade escreve-se uma só vez", "Each activity is typed only once"),
        2000,
      );
      await clicar(page, page.getByTestId("calendario-mais-atividade"));
      await escrever(
        page,
        page.getByTestId("calendario-atividade-1-nome"),
        T("Arraial com música", "Live music"),
      );
      await escrever(page, page.getByTestId("calendario-atividade-1-inicio"), "21:30");
      await escrever(page, page.getByTestId("calendario-atividade-1-fim"), "01:00");
      await clicar(page, page.getByTestId("calendario-atividade-1-dia-1"));
      await clicar(page, page.getByTestId("calendario-atividade-1-destaque"));
      await legenda(page, T("E marcam-se os dias em que acontece", "Then tick the days it happens on"), 2400);
      await ir(page, page.getByTestId("calendario-previa"));
      await legenda(page, T("A pré-visualização acompanha", "The preview follows along"), 2400);
      await clicar(page, page.getByTestId("calendario-disposicao"));
      await page.getByTestId("calendario-disposicao").selectOption("grelha");
      await ir(page, page.getByTestId("calendario-previa"));
      await legenda(page, T("Ou como grelha horária", "Or as a timetable grid"), 2800);
      await ir(page, page.getByTestId("calendario-pdf"));
      await legenda(page, T("Pronto a imprimir em PDF", "Ready to print as a PDF"), 2400);
    },
  },
  {
    id: "cartaz",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/cartaz" : `/${lg}/cartaz`);
      await expect(page.getByTestId("cartaz-previa")).toBeVisible();
      await legenda(page, T("Cartaz da festa", "Party poster"), 2000);
      await escrever(page, page.getByTestId("cartaz-titulo"), T("Festa de Verão", "Summer Fair"));
      await escrever(page, page.getByTestId("cartaz-local"), T("Largo da Igreja", "Church square"));
      await legenda(page, T("Título, data e local", "Title, date and place"), 1800);
      await clicar(page, page.getByTestId("cartaz-mais-item"));
      await escrever(page, page.getByTestId("cartaz-programa-0-hora"), "21h");
      await escrever(
        page,
        page.getByTestId("cartaz-programa-0-atividade"),
        T("Jantar e música", "Dinner and live music"),
      );
      await legenda(
        page,
        T("Um programa estruturado, hora a hora", "A structured programme, hour by hour"),
        2400,
      );
      await clicar(page, page.getByTestId("cartaz-desenho"));
      await page.getByTestId("cartaz-desenho").selectOption({ index: 1 });
      await ir(page, page.getByTestId("cartaz-previa"));
      await legenda(page, T("Com os desenhos do preçário", "With the price list's designs"), 2400);
      await ir(page, page.getByTestId("cartaz-pdf"));
      await legenda(page, T("Pronto a imprimir em PDF", "Ready to print as a PDF"), 2400);
    },
  },
  {
    id: "guardar",
    template: VARIAS,
    rodar: async (page, T) => {
      await legenda(page, T("Guardar e partilhar o pedido", "Save and share your request"), 1800);
      await escrever(page, page.getByTestId("ate"), "250");
      await legenda(
        page,
        T(
          "O site lembra-se do pedido e dos algarismos, só no seu browser",
          "The site remembers your request and the digits, only in your browser",
        ),
        2800,
      );
      await page.evaluate(() => {
        localStorage.removeItem("rifas.sessao");
        sessionStorage.clear();
      }); // «um ano depois»: sessão nova, mas a memória do browser (IndexedDB) fica
      await page.reload();
      await legenda(
        page,
        T("Um ano depois: basta carregar o modelo", "A year later: just load the template"),
        1000,
      );
      await carregar(page, page.getByTestId("upload-template"), fixture(VARIAS[0]));
      await expect(page.getByTestId("algarismos-lembrados")).toBeVisible();
      await legenda(
        page,
        T("Os algarismos da última vez já lá estão", "Last time's digits are already there"),
        3400,
      );
      await clicar(page, page.getByTestId("copiar-ligacao"));
      await legenda(
        page,
        T(
          "«Copiar ligação» cria um endereço com toda a configuração",
          "“Copy link” creates an address with the whole setup",
        ),
        3200,
      );
      await legenda(
        page,
        T(
          "Envie-o à equipa e todos veem o mesmo pedido",
          "Send it to your team and everyone sees the same request",
        ),
        2600,
      );
    },
  },
  {
    id: "guardados",
    template: VARIAS,
    rodar: async (page, T) => {
      await legenda(
        page,
        T(
          "Os meus guardados: o modelo, os algarismos e as opções, com um nome",
          "My saves: the template, digits file and options, under a name",
        ),
        2600,
      );
      await clicar(page, page.getByTestId("guardados-guardar"));
      await expect(page.getByTestId("dialogo-entrada")).toBeVisible();
      await page.getByTestId("dialogo-entrada").fill(T("Rifa de Natal", "Christmas raffle"));
      await legenda(page, T("Dê-lhe um nome", "Give it a name"), 1600);
      await clicar(page, page.getByTestId("dialogo-ok"));
      await expect(page.getByTestId("dialogo-texto")).toBeVisible();
      await legenda(
        page,
        T(
          "Fica só no seu navegador, nunca no servidor",
          "It stays only in your browser, never on the server",
        ),
        2400,
      );
      await clicar(page, page.getByTestId("dialogo-ok"));
      await clicar(page, page.getByTestId("guardados-abrir"));
      await expect(
        page.getByTestId(`guardados-usar-${T("Rifa de Natal", "Christmas raffle")}`),
      ).toBeVisible();
      await legenda(
        page,
        T(
          "Use-o quando quiser, ou peça um código para outro aparelho",
          "Use it whenever you like, or get a code for another device",
        ),
        3000,
      );
      await clicar(page, page.getByTestId("guardados-fechar"));
    },
  },
  {
    id: "partilhar",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/" : `/${lg}`);
      await legenda(page, T("Partilhar o gerador", "Share the generator"), 1800);
      const abrir = page.getByTestId("partilhar-abrir-topo");
      const lista = page.locator("#partilhar-lista-topo"); // a página inicial tem outra, sempre aberta
      await abrir.scrollIntoViewIfNeeded();
      await legenda(
        page,
        T(
          "No cabeçalho (e depois de gerar) está o botão «Partilhar»",
          "In the header (and after generating) there is a “Share” button",
        ),
        2600,
      );
      await clicar(page, abrir);
      await expect(lista.getByTestId("partilhar-whatsapp")).toBeVisible();
      await legenda(
        page,
        T(
          "WhatsApp, Telegram, Facebook, e-mail, ou a partilha do telemóvel",
          "WhatsApp, Telegram, Facebook, e-mail, or your phone's share sheet",
        ),
        1200,
      );
      for (const id of [
        "partilhar-whatsapp",
        "partilhar-telegram",
        "partilhar-facebook",
        "partilhar-email",
      ]) {
        await ir(page, lista.getByTestId(id));
        await pausa(page, 700);
      }
      await legenda(
        page,
        T(
          "As ligações só levam o endereço do site: não há rastreio",
          "The links carry only the site address: there is no tracking",
        ),
        2800,
      );
      await clicar(page, lista.getByTestId("partilhar-copiar"));
      await legenda(
        page,
        T(
          "«Copiar ligação» põe o endereço na área de transferência",
          "“Copy link” puts the address on the clipboard",
        ),
        2600,
      );
    },
  },
  {
    id: "comentarios",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/" : `/${lg}`);
      await legenda(page, T("Diga o que acha do gerador", "Tell us what you think of the generator"), 2200);
      await clicar(page, page.getByTestId("nav-burger"));
      await clicar(page, page.getByTestId("burger-comentarios"));
      await expect(page.getByTestId("pagina-comentarios")).toBeVisible();
      await legenda(
        page,
        T(
          "Em «Comentários» estão as opiniões das outras pessoas",
          "“Comments” shows what other people think",
        ),
        2600,
      );
      await clicar(page, page.getByTestId("comentarios-escrever"));
      await escrever(
        page,
        page.getByTestId("opiniao-texto"),
        T("Muito útil para a rifa da nossa escola!", "Very useful for our school raffle!"),
      );
      await legenda(
        page,
        T("Pode ficar anónimo(a) ou mostrar um nome", "You can stay anonymous or show a name"),
        2600,
      );
      await clicar(page, page.getByTestId("opiniao-com-nome"));
      await escrever(page, page.getByTestId("opiniao-nome"), "Ana");
      await legenda(
        page,
        T(
          "Só se guarda o país de onde vem (nunca o IP) e só o responsável o vê",
          "Only the country is stored (never the IP) and only the site owner sees it",
        ),
        3000,
      );
      await clicar(page, page.getByTestId("opiniao-enviar"));
      await expect(page.getByTestId("comentario-enviado")).toBeVisible();
      await legenda(page, T("Obrigado!", "Thank you!"), 1600);
      await clicar(page, page.getByTestId("comentario-ver"));
      await expect(page.getByTestId("comentario").first()).toBeVisible();
      await legenda(
        page,
        T(
          "O comentário já aparece, sem IP nem país",
          "Your comment already appears, without any IP or country",
        ),
        3200,
      );
    },
  },
  {
    id: "problema",
    rodar: async (page, T, lg) => {
      // no servidor de teste não há token do GitHub: finge-se que está ligado e que o GitHub criou o problema n.º 42 (nada vai a sério para o GitHub)
      await page.route("**/api/publico", async (route) => {
        const resposta = await route.fetch();
        await route.fulfill({ response: resposta, json: { ...(await resposta.json()), problemas: true } });
      });
      await page.route("**/api/problemas", (route) =>
        route.fulfill({ status: 201, contentType: "application/json", body: JSON.stringify({ numero: 42 }) }),
      );
      await page.goto(lg === "pt" ? "/" : `/${lg}`);
      await legenda(page, T("Encontrou um erro?", "Found a bug?"), 2000);
      await clicar(page, page.getByTestId("nav-burger"));
      await clicar(page, page.getByTestId("burger-reportar"));
      await expect(page.getByTestId("pagina-problema")).toBeVisible();
      await escrever(
        page,
        page.getByTestId("problema-resumo"),
        T("O botão Gerar não faz nada", "The Generate button does nothing"),
      );
      await escrever(
        page,
        page.getByTestId("problema-descricao"),
        T("Carrego em Gerar e nada acontece.", "I press Generate and nothing happens."),
      );
      await legenda(
        page,
        T(
          "Se quiser, junte como repetir e a informação técnica",
          "If you like, add how to repeat it and the technical information",
        ),
        2800,
      );
      await clicar(page, page.getByTestId("problema-tecnica"));
      await legenda(
        page,
        T(
          "«Abrir» cria o problema no GitHub do projeto, sem conta",
          "“Open” creates the issue on the project's GitHub, no account needed",
        ),
        2800,
      );
      await clicar(page, page.getByTestId("problema-abrir"));
      await expect(page.getByTestId("problema-registado")).toBeVisible();
      await legenda(
        page,
        T("Fica registado e vamos analisá-lo", "It is recorded and we will look into it"),
        3000,
      );
    },
  },
  {
    id: "instalar",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/" : `/${lg}`);
      await legenda(page, T("Instalar como app", "Install as an app"), 1800);
      await page.evaluate(() => {
        const b = document.getElementById("__barra");
        if (b) b.style.display = "flex";
      });
      await legenda(
        page,
        T(
          "No Chrome ou no Edge: clique no botão de instalar da barra de endereços",
          "In Chrome or Edge: click the install button in the address bar",
        ),
        4200,
      );
      await page.evaluate(() => {
        const b = document.getElementById("__barra");
        if (b) b.style.display = "none";
      });
      await legenda(
        page,
        T(
          "No iPhone (Safari): «Partilhar» e «Adicionar ao ecrã principal»",
          "On iPhone (Safari): “Share” then “Add to Home Screen”",
        ),
        4200,
      );
      await legenda(
        page,
        T("Abre numa janela própria e arranca depressa", "It opens in its own window and starts fast"),
        3000,
      );
    },
  },
  {
    id: "visual",
    rodar: async (page, T, lg) => {
      await page.goto(lg === "pt" ? "/" : `/${lg}`);
      await legenda(
        page,
        T("Temas visuais e Natal automático", "Visual themes and automatic Christmas"),
        2000,
      );
      await legenda(
        page,
        T("Escolha o tema no seletor do cabeçalho", "Pick the theme in the header selector"),
        1000,
      );
      for (const v of ["halloween", "praia", "jornal", "terminal", "circo", "natal", "premiado"]) {
        await ir(page, page.getByTestId("visual"));
        await page.getByTestId("visual").selectOption(v);
        await pausa(page, 1700);
      }
      await legenda(
        page,
        T(
          "A estrutura é a mesma: só mudam as cores e o aspeto",
          "The layout is the same: only colors and look change",
        ),
        3000,
      );
      await legenda(
        page,
        T("O claro e o escuro são independentes do tema", "Light and dark are independent of the theme"),
        800,
      );
      await page.getByTestId("tema").selectOption("escuro");
      await pausa(page, 2000);
      await page.getByTestId("tema").selectOption("claro");
      await legenda(
        page,
        T("Em dezembro o Natal é o tema automático", "In December, Christmas is the automatic theme"),
        3000,
      );
    },
  },
];

// O tutorial principal do site (`/video`), gravado do próprio site: o `tutorial_<lg>.mp4` é o da app Windows (#362). Não é uma
// funcionalidade do registo, por isso fica fora de `CENAS` e o ficheiro chama-se `site_tutorial_<lg>.mp4`.
const TUTORIAL_ID = "tutorial";
const TUTORIAL: Cena = {
  id: TUTORIAL_ID,
  prefixo: "site",
  rodar: async (page, T, lg) => {
    await page.goto(lg === "pt" ? "/criar" : `/${lg}/criar`);
    await abrirOpcoes(page);
    await expect(page.getByTestId("upload-template")).toBeAttached();
    await legenda(page, T("Criar rifas numeradas, passo a passo", "Numbered raffle tickets, step by step"));
    await legenda(page, T("1. Carregue o seu modelo em PDF", "1. Load your PDF template"), 800);
    await carregar(page, page.getByTestId("upload-template"), fixture(VARIAS[0]));
    await expect(page.getByTestId("estado-template")).toContainText("✔");
    await pausa(page);
    await legenda(page, T("2. Carregue os algarismos de 0 a 9", "2. Load the digits 0 to 9"), 800);
    await carregar(page, page.getByTestId("upload-algarismos"), fixture(VARIAS[1]));
    await expect(page.getByTestId("estado-algarismos")).toContainText("✔");
    await pausa(page);
    await legenda(page, T("3. Escreva até que número quer", "3. Type the last number you want"), 800);
    await escrever(page, page.getByTestId("ate"), "250");
    await expect(page.getByTestId("visor")).toBeVisible({ timeout: 30_000 });
    await legenda(
      page,
      T("A pré-visualização mostra os números reais", "The preview shows the real numbers"),
      3000,
    );
    await legenda(page, T("4. Dê um nome aos ficheiros", "4. Name your files"), 800);
    await escrever(page, page.getByTestId("nome"), T("Rifa da escola", "School raffle"));
    await legenda(page, T("5. Gere e descarregue", "5. Generate and download"), 800);
    await clicar(page, page.getByTestId("gerar"));
    await expect(page.getByTestId("descarregar")).toBeVisible({ timeout: 60_000 });
    await clicar(page, page.getByTestId("descarregar"));
    await legenda(page, T("Pronto a imprimir", "Ready to print"), 3000);
  },
};

async function gravar(browser: Browser, baseURL: string, cena: Cena, lg: Lg) {
  const dir = join(DESTINO, `.tmp-${cena.id}-${lg}`);
  const contexto = await browser.newContext({
    baseURL,
    locale: lg === "pt" ? "pt-PT" : "en-US",
    viewport: TAMANHO,
    recordVideo: { dir, size: TAMANHO },
    acceptDownloads: true,
  });
  await contexto.addInitScript(PALCO);
  const page = await contexto.newPage();
  const t0 = Date.now();
  // a língua vem do URL, não do browser (sem prefixo é sempre português: ver `src/web/frontend/src/rota.tsx`)
  const base = lg === "pt" ? "/" : `/${lg}`;
  if (cena.template) await preparar(page, cena.template[0], cena.template[1], lg);
  else await page.goto(base);
  await page.evaluate(() => document.fonts.ready);
  const corte = (Date.now() - t0) / 1000; // o vídeo começa aqui: tudo o que está antes era preparação
  await cena.rodar(page, (pt, en) => (lg === "pt" ? pt : en), lg);
  await legenda(page, "", 700);
  const video = page.video();
  await contexto.close();
  const nome = `${cena.prefixo ?? "web"}_${cena.id}_${lg}`;
  await video?.saveAs(join(DESTINO, `${nome}.webm`));
  await writeFile(join(DESTINO, `${nome}.json`), JSON.stringify({ corte: Math.max(0, corte - 0.2) }));
}

test.describe("vídeos das funcionalidades", () => {
  test.skip(!GRAVAR, "só com GRAVAR_VIDEOS=1 (pnpm videos)");
  test.describe.configure({ mode: "serial" });
  test.setTimeout(240_000);
  const so = process.env.GRAVAR_VIDEOS === "1" ? null : process.env.GRAVAR_VIDEOS?.split(","); // GRAVAR_VIDEOS=series,qr grava só essas
  for (const cena of [TUTORIAL, ...CENAS]) {
    if (so && !so.includes(cena.id)) continue;
    for (const lg of ["pt", "en"] as const) {
      test(`${cena.id} (${lg})`, async ({ browser, baseURL }) => {
        await mkdir(DESTINO, { recursive: true });
        await gravar(browser, baseURL ?? "http://127.0.0.1:8123", cena, lg);
      });
    }
  }
});
