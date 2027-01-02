import { expect, type Page, test } from "@playwright/test";
import { abrirOpcoes } from "./ajuda";
import { medirContraste } from "./ajuda-contraste";

// M10: o contraste dos 14 temas medido a sério num browser (WCAG AA), em claro e em escuro, na página inicial (com a galeria aberta), no
// sorteio e nas páginas de texto. Mede o texto contra os pixéis reais do fundo (ver ajuda-contraste.ts: o axe não mede gradientes).
// Quem muda as cores de um tema volta a correr isto: `pnpm e2e -g contraste`.
const TEMAS = [
  "premiado",
  "quermesse",
  "arcade",
  "brutalista",
  "risografia",
  "janela98",
  "gala",
  "matrix",
  "natal",
  "halloween",
  "praia",
  "jornal",
  "terminal",
  "circo",
] as const;
const MODOS = ["claro", "escuro"] as const;
const PAGINAS = [
  "/",
  "/criar",
  "/sorteio",
  "/modelos-de-rifa",
  "/tutorial",
  "/termos",
  "/editor",
  "/como-fazer",
  "/rifas-para-escolas",
  "/como-numerar-bilhetes-de-rifa",
  "/precario",
  "/comentarios",
  "/opiniao",
  "/reportar-problema",
  "/calculadora-de-rifa",
  "/quadro-de-numeros",
  "/mapa-de-mesas",
  "/cartoes-de-bingo",
  "/folhas-de-organizacao",
  "/cartaz",
  "/nao-existe", // uma página curta: o rodapé fica sobre o fundo do topo (#596)
] as const;

async function abrir(page: Page, caminho: string, tema: string, modo: string) {
  // o tema e o modo nos cookies das preferências (o aviso sobre eles já visto: o contraste dele mede-se em preferencias.spec.ts)
  const url = "http://127.0.0.1:8123";
  await page.context().addCookies([
    { name: "rifas_visual", value: tema, url },
    { name: "rifas_tema", value: modo, url },
    { name: "rifas_aviso", value: "1", url },
  ]);
  await page.emulateMedia({ colorScheme: modo === "escuro" ? "dark" : "light", reducedMotion: "reduce" });
  await page.goto(caminho);
  await page.waitForLoadState("networkidle"); // o tutorial pede o conteudo a API e desloca tudo: so se mede com a pagina assente
  await expect(page.getByRole("navigation").first()).toBeVisible();
  await expect(page.locator("html")).toHaveAttribute("data-visual", tema);
  await page.evaluate(() => document.fonts.ready);
}

for (const tema of TEMAS) {
  for (const modo of MODOS) {
    test(`contraste: ${tema} (${modo})`, async ({ page }, info) => {
      const falhas: string[] = [];
      let medidos = 0;
      for (const caminho of PAGINAS) {
        await abrir(page, caminho, tema, modo);
        if (caminho === "/criar") {
          await abrirOpcoes(page); // o que está recolhido (#571) também se mede
          await page.getByTestId("galeria").locator("summary").click();
          await expect(page.getByTestId("galeria-previa")).toBeVisible(); // a imagem desloca o resto da página: só se mede depois de chegar
        }
        if (caminho === "/precario") {
          // a moeda inventada abre o cartão dos vales: a imagem desloca o resto da página, só se mede depois de chegar
          await page.getByTestId("precario-inventada").check();
          await page.getByTestId("precario-inv-nome").fill("fichas");
          await expect(page.getByTestId("vales-previa")).toBeVisible();
          await expect(page.getByTestId("precario-previa-img")).toBeVisible(); // a do preçário também empurra os botões por baixo dela
        }
        if (caminho === "/calculadora-de-rifa") {
          // com valores escritos: as duas caixas de resultados, o aviso de prejuízo, a diferença e um campo por perceber
          await page.getByTestId("calc-custo-premios").fill("1.300");
          await page.getByTestId("calc-preco-bilhete").fill("2");
          await page.getByTestId("calc-n-bilhetes").fill("500");
          await page.getByTestId("calc-outros-custos").fill("40");
          await page.getByTestId("reconciliar-preco-bilhete").fill("2");
          await page.getByTestId("reconciliar-vendidos").fill("10");
          await page.getByTestId("reconciliar-entregue").fill("abc");
          await expect(page.getByTestId("calc-aviso")).toBeVisible();
          await expect(page.getByTestId("reconciliar-entregue-erro")).toBeVisible();
        }
        if (caminho === "/cartaz") {
          // o aviso do que falta para a agenda (#517), com a pré-visualização já no sítio
          await expect(page.getByTestId("cartaz-previa")).toBeVisible();
          await page.getByTestId("cartaz-agenda").press("Enter"); // pelo teclado: o rato parado em cima mediria a cor realçada do botão
          await expect(page.getByTestId("cartaz-agenda-falta")).toBeVisible();
        }
        if (caminho === "/folhas-de-organizacao") {
          await expect(page.getByTestId("org-previa")).toBeVisible();
        }
        if (caminho === "/cartoes-de-bingo") {
          // a pré-visualização chega da API depois da página e empurra o sorteador para baixo: só se mede depois de chegar
          await expect(page.getByTestId("bingo-previa")).toBeVisible();
          // o que já saiu e o que falta, no quadro e num cartão (pelo teclado: o rato parado em cima mediria a cor realçada do botão)
          for (let i = 0; i < 5; i++) await page.getByTestId("bingo-tirar").press("Enter");
          await page.getByTestId("bingo-conferir-n").fill("1");
          await expect(page.getByTestId("bingo-cartao")).toBeVisible();
        }
        if (caminho === "/mapa-de-mesas") {
          // uma mesa com gente a mais, alguém sem mesa e o aviso dos lugares que faltam (pelo teclado: o rato mediria a cor realçada do botão)
          await page.getByTestId("mesas-quantas").fill("1");
          await page.getByTestId("mesas-lugares").fill("1");
          await page.getByTestId("mesas-nomes").fill("Ana\nRui\nEva");
          await page.getByTestId("mesas-juntar").press("Enter");
          await page.getByTestId("mesas-sentar").press("Enter");
          await page.getByRole("combobox", { name: /Rui/ }).selectOption("1");
          await expect(page.getByTestId("mesas-faltam")).toBeVisible();
        }
        if (caminho === "/quadro-de-numeros") {
          // livres, ocupados, o escolhido e o aviso dos nomes na imagem
          for (const n of [1, 2, 13]) await page.locator(`.quadro-grelha [data-n="${n}"]`).click();
          await page.getByTestId("quadro-com-nomes").check();
          await expect(page.getByTestId("quadro-nomes-aviso")).toBeVisible();
        }
        const m = await medirContraste(page);
        medidos += m.medidos;
        for (const f of m.falhas)
          falhas.push(`${caminho}  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto}, ${f.tamanho})`);
        if (caminho === "/sorteio") {
          // o ecrã para projetar (#501): o número revelado e a lista do fim
          await page.getByTestId("sorteio-n").fill("2");
          await page.getByTestId("sorteio-semente").fill("semente-um");
          await page.getByTestId("sorteio-palco").click();
          for (const passo of ["palco-vencedor", "palco-todos"]) {
            if (passo === "palco-todos") {
              await page.keyboard.press("Enter"); // próximo prémio
              await page.keyboard.press("Enter"); // ver todos
            }
            await expect(page.getByTestId(passo)).toBeVisible();
            const palco = await medirContraste(page, ".palco");
            medidos += palco.medidos;
            for (const f of palco.falhas)
              falhas.push(
                `${caminho} (${passo})  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto}, ${f.tamanho})`,
              );
          }
          await page.keyboard.press("Escape");
          // a imagem do resultado e os sorteios feitos neste aparelho (#511): o resultado já se viu no ecrã, está à vista na página
          await page.getByTestId("sorteio-imagem-fazer").click();
          await expect(page.getByTestId("sorteio-imagem-previa")).toBeVisible();
          await expect(page.getByTestId("sorteios-feitos")).toBeVisible();
          await page.getByTestId("sorteio-site").press("Enter"); // o código para pôr noutro site (#512)
          await page.mouse.move(0, 0); // o rato tinha ficado onde a página, ao crescer, pôs este botão
          // a página inteira: estas zonas ficam abaixo da janela, e com `raiz` só se mede o que está à vista
          const comImagem = await medirContraste(page);
          medidos += comImagem.medidos;
          for (const f of comImagem.falhas)
            falhas.push(
              `${caminho} (imagem)  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto}, ${f.tamanho})`,
            );
          // sortear nomes (#510): a roleta parada, com o nome, e a página com o aviso dos repetidos e o da ligação
          await page.goto("/sorteio?nomes");
          await page.getByTestId("nomes-lista").fill("Ana\nBruno\nCarla\nDiogo\nEva\nFilipe\nana");
          await page.getByTestId("nomes-codigo").fill("semente-um");
          await page.getByTestId("nomes-palco").press("Enter"); // sem o rato por cima
          // com «reduzir movimento» o nome revela-se sozinho: um segundo Enter, se chegasse depois, fechava o ecrã (#588)
          await expect(page.getByTestId("palco-vencedor")).toBeVisible();
          const roleta = await medirContraste(page, ".palco");
          await page.keyboard.press("Enter");
          await expect(page.getByTestId("nomes-aviso")).toBeVisible();
          const deNomes = await medirContraste(page);
          medidos += roleta.medidos + deNomes.medidos;
          for (const f of [...roleta.falhas, ...deNomes.falhas])
            falhas.push(
              `${caminho} (nomes)  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto}, ${f.tamanho})`,
            );
          // equipas, pares e amigo secreto (#519): as equipas, a lista das ligações com os avisos e o que vê quem abre a sua
          await page.goto("/sorteio?grupos");
          await page.getByTestId("grupos-lista").fill("Ana\nBruno\nCarla\nDiogo\nana");
          await page.getByTestId("grupos-sortear").press("Enter"); // sem o rato por cima
          await expect(page.getByTestId("grupos-saida")).toBeVisible();
          const equipas = await medirContraste(page);
          await page.getByTestId("grupos-amigo").check();
          await page.getByTestId("regra-quem").selectOption("Ana");
          await page.getByTestId("regra-nao").selectOption("Bruno");
          await page.getByTestId("regra-juntar").press("Enter");
          await page.getByTestId("grupos-sortear").press("Enter");
          await expect(page.getByTestId("amigo-lista")).toBeVisible();
          const amigo = await medirContraste(page);
          await page.goto("/");
          await page.goto("/sorteio?amigo#amigo=QW5hCkJydW5v.00000000");
          await expect(page.getByTestId("amigo-estragada")).toBeVisible();
          const estragada = await medirContraste(page, "section.grupos"); // o rodapé de uma página curta mede-se mal na risografia
          medidos += equipas.medidos + amigo.medidos + estragada.medidos;
          for (const [onde, medida] of Object.entries({ equipas, amigo, estragada }))
            for (const f of medida.falhas)
              falhas.push(
                `${caminho} (${onde})  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto}, ${f.tamanho})`,
              );
        }
        if (caminho === "/criar") {
          // o seletor de desenhos aberto: o painel é uma superfície nova do tema (com uma opção ativa e outra escolhida)
          await page.getByTestId("galeria-desenho").click();
          await expect(page.getByRole("listbox")).toBeVisible();
          await page.keyboard.press("ArrowDown"); // uma opção ativa e outra escolhida (o hover rolaria a página e fecharia o painel)
          const aberto = await medirContraste(page, "[role=listbox]");
          medidos += aberto.medidos;
          for (const f of aberto.falhas)
            falhas.push(
              `${caminho} (seletor aberto)  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto}, ${f.tamanho})`,
            );
          await page.keyboard.press("Escape");
          // o calendário da data: dia escolhido («Hoje»), dia com o foco, dias de outros meses, «Limpar» ativo
          // o painel fecha-se ao rolar: leva-se o botão para o ecrã e espera-se que o scroll assente antes de clicar
          const abrirCalendario = async () => {
            await page.getByTestId("galeria-data").scrollIntoViewIfNeeded();
            await page.evaluate(
              () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))),
            );
            await page.getByTestId("galeria-data").click();
          };
          await abrirCalendario();
          await page.getByTestId("galeria-data-hoje").click();
          await abrirCalendario();
          await expect(page.getByRole("dialog")).toBeVisible();
          await page.keyboard.press("ArrowRight");
          const calendario = await medirContraste(page, "[role=dialog]");
          medidos += calendario.medidos;
          for (const f of calendario.falhas)
            falhas.push(
              `${caminho} (calendário)  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto}, ${f.tamanho})`,
            );
          await page.keyboard.press("Escape");
        }
      }
      info.annotations.push({ type: "medidos", description: `${medidos} elementos de texto medidos` });
      expect(medidos, "tem de medir muitos elementos (senão o teste não prova nada)").toBeGreaterThan(80);
      expect(falhas, falhas.join("\n")).toEqual([]);
    });
  }
}

/** O contraste do contorno de foco contra os píxeis à volta do elemento (WCAG 1.4.11: pelo menos 3:1). */
async function contrasteDoFoco(page: Page, seletor: string) {
  const alvo = page.locator(seletor).first();
  await alvo.focus(); // depois de um Tab, o foco dado por código também conta como `:focus-visible`
  const contorno = await alvo.evaluate((el) => {
    const comContorno = el.closest(".seletor") ?? el; // nos seletores o contorno é o da pílula (`:focus-within`)
    const s = getComputedStyle(comContorno);
    const r = comContorno.getBoundingClientRect();
    return {
      cor: s.outlineColor,
      estilo: s.outlineStyle,
      largura: Number.parseFloat(s.outlineWidth),
      distancia: Number.parseFloat(s.outlineOffset),
      caixa: { x: r.x, y: r.y, l: r.width, a: r.height },
    };
  });
  expect(contorno.estilo, `${seletor}: sem contorno`).not.toBe("none");
  // mede-se contra a faixa: o elemento esconde-se, para os seus relevos e sombras não contarem como fundo
  await alvo.evaluate((el) => {
    (el as HTMLElement).blur();
    (el.closest(".seletor") ?? el).setAttribute("style", "visibility: hidden");
  });
  const folga = Math.ceil(contorno.distancia + contorno.largura);
  const { x, y, l, a } = contorno.caixa;
  const png = await page.screenshot({
    animations: "disabled",
    clip: { x: x - folga, y: y - folga, width: l + 2 * folga, height: a + 2 * folga },
  });
  await alvo.evaluate((el) => (el.closest(".seletor") ?? el).removeAttribute("style"));
  return page.evaluate(
    async ({ dados, cor, anel }) => {
      const img = new Image();
      img.src = `data:image/png;base64,${dados}`;
      await img.decode();
      const c = document.createElement("canvas");
      c.width = img.width;
      c.height = img.height;
      const ctx = c.getContext("2d", { willReadFrequently: true }) as CanvasRenderingContext2D;
      ctx.drawImage(img, 0, 0);
      // a cor computada (rgb, color(), color-mix…) passa a RGB pintando-a num canvas
      const um = document.createElement("canvas").getContext("2d") as CanvasRenderingContext2D;
      um.fillStyle = cor;
      um.fillRect(0, 0, 1, 1);
      const lum = (p: Uint8ClampedArray) => {
        const f = (v: number) => (v / 255 <= 0.03928 ? v / 255 / 12.92 : ((v / 255 + 0.055) / 1.055) ** 2.4);
        return 0.2126 * f(p[0] ?? 0) + 0.7152 * f(p[1] ?? 0) + 0.0722 * f(p[2] ?? 0);
      };
      const doContorno = lum(um.getImageData(0, 0, 1, 1).data);
      const fundo: number[] = [];
      for (let py = 0; py < c.height; py++)
        for (let px = 0; px < c.width; px++)
          if (px < anel || py < anel || px >= c.width - anel || py >= c.height - anel)
            fundo.push(lum(ctx.getImageData(px, py, 1, 1).data));
      fundo.sort((p, q) => p - q);
      const racio = (f: number) => (Math.max(f, doContorno) + 0.05) / (Math.min(f, doContorno) + 0.05);
      // os percentis 10 e 90 ignoram os pontos soltos das texturas das faixas
      return Math.min(
        racio(fundo[Math.floor(fundo.length * 0.1)] ?? 0),
        racio(fundo[Math.floor(fundo.length * 0.9)] ?? 0),
      );
    },
    { dados: png.toString("base64"), cor: contorno.cor, anel: Math.ceil(contorno.largura) },
  );
}

// o que fica sobre a faixa atrás do cabeçalho: o nome, as pílulas, os seletores e as abas da ajuda
const SOBRE_A_FAIXA = [
  ".topo .marca",
  "[data-testid=nav-aprender]",
  "[data-testid=partilhar-abrir-topo]",
  "[data-testid=lingua]",
  "[data-testid=nav-burger]",
  ".abas-ajuda a[aria-current=page]",
  ".abas-ajuda a:not([aria-current])",
];

for (const tema of TEMAS) {
  for (const modo of MODOS) {
    test(`contraste do foco sobre a faixa: ${tema} (${modo})`, async ({ page }) => {
      await page.setViewportSize({ width: 1920, height: 900 }); // tudo à vista no cabeçalho
      await abrir(page, "/tutorial", tema, modo);
      await page.keyboard.press("Tab");
      const falhas: string[] = [];
      let medidos = 0;
      for (const seletor of SOBRE_A_FAIXA) {
        // nos temas com letras largas algum item passa para o menu «hambúrguer» (e então é este que se mede)
        if (!(await page.locator(seletor).first().isVisible())) continue;
        medidos++;
        const r = await contrasteDoFoco(page, seletor);
        if (r < 3) falhas.push(`${seletor}  ${r.toFixed(2)} < 3`);
      }
      expect(medidos).toBeGreaterThanOrEqual(6);
      expect(falhas, falhas.join("\n")).toEqual([]);
    });
  }
}

// o que o percurso de cima não apanha: os botões com o rato em cima (#583) e um texto de cada cor de estado dentro de um cartão (#565)
for (const tema of TEMAS) {
  for (const modo of MODOS) {
    test(`contraste com o rato em cima e nos avisos: ${tema} (${modo})`, async ({ page }) => {
      await abrir(page, "/sorteio", tema, modo);
      const falhas: string[] = [];
      await page.evaluate(() => {
        const zona = document.createElement("div");
        zona.className = "cartao texto-pagina"; // como os cartões das páginas
        zona.id = "prova-contraste";
        zona.style.padding = "2rem"; // longe das molduras do cartão, que passariam por cima do texto
        zona.innerHTML = `${["aviso", "erro", "ok", "suave"].map((c) => `<p class="cor-${c}">Texto de ${c}</p>`).join("")}
          <p><button type="button">Principal</button> <button type="button" class="secundario">Secundário</button>
          <button type="button" class="texto">Texto</button></p>`;
        document.querySelector("main")?.prepend(zona);
      });
      const medir = async (estado: string) => {
        const m = await medirContraste(page, "#prova-contraste");
        expect(m.medidos).toBeGreaterThanOrEqual(7);
        for (const f of m.falhas)
          falhas.push(`(${estado})  ${f.alvo}  ${f.rácio} < ${f.esperado}  (${f.texto})`);
      };
      await medir("parado");
      for (const nome of ["Principal", "Secundário", "Texto"]) {
        await page.locator("#prova-contraste").getByRole("button", { name: nome }).hover();
        await medir(`rato em ${nome}`);
      }
      expect(falhas, falhas.join("\n")).toEqual([]);
    });
  }
}
