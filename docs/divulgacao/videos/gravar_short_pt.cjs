// Fotogramas dos cinco passos do Short de 22 s em português. Grava só os passos: os ecrãs de abertura e de fecho e a
// montagem final do vídeo não ficaram guardados. Uso, com o site em http://127.0.0.1:8127:
//   node docs/divulgacao/videos/gravar_short_pt.cjs <pasta_de_saida>
// Esta cópia teve os caminhos ajustados e não voltou a ser corrida.
const fs = require('fs'); const path = require('path');
const RAIZ = path.resolve(__dirname, '../../..');
const { chromium } = require(require.resolve('@playwright/test', { paths: [path.join(RAIZ, 'src/web/frontend')] }));
(async () => {
  const S = path.resolve(process.argv[2] || 'short-pt'), R = path.join(RAIZ, 'app/exemplos') + path.sep, FPS = 30;
  fs.mkdirSync(S + '/f', { recursive: true });
  const fixo = '/opt/pw-browsers/chromium';
  const b = await chromium.launch(fs.existsSync(fixo) ? { executablePath: fixo } : {});
  const c = await b.newContext({ viewport: { width: 360, height: 640 }, deviceScaleFactor: 3, locale: 'pt-PT', isMobile: true, hasTouch: true, acceptDownloads: true });
  const p = await c.newPage();
  let n = 0; const seg = {}; let cur;
  const shot = async (secs, pg = p) => { const f = `${S}/f/${String(n++).padStart(4,'0')}.jpg`; await pg.screenshot({ path: f, type: 'jpeg', quality: 92 }); seg[cur].push([f, secs]); };
  const usar = (k) => { cur = k; seg[k] ||= []; };
  const palco = () => p.evaluate(() => {
    if (document.getElementById('__cap')) return;
    const s = document.createElement('style');
    s.textContent = `#__cap{position:fixed;left:14px;right:14px;top:54px;z-index:2147483646;background:#141028;color:#fff;font:800 25px/1.25 system-ui,sans-serif;padding:14px 16px;border-radius:16px;text-align:center;box-shadow:0 8px 28px rgba(0,0,0,.35);pointer-events:none}
    #__cap b{color:#ffc247}#__tap{position:fixed;z-index:2147483647;width:46px;height:46px;margin:-23px;border-radius:50%;background:rgba(106,53,245,.35);border:3px solid #6a35f5;pointer-events:none;display:none}`;
    document.head.appendChild(s);
    for (const id of ['__cap','__tap']) { const d = document.createElement('div'); d.id = id; document.body.appendChild(d); }
  });
  const cap = async (h) => { await palco(); await p.evaluate((h) => { document.getElementById('__cap').innerHTML = h; }, h); };
  const rolar = async (id, y = 300, passos = 14) => {
    const [de, para] = await p.getByTestId(id).evaluate((e, y) => [scrollY, Math.max(0, scrollY + e.getBoundingClientRect().top - y)], y);
    for (let i = 1; i <= passos; i++) { const t = i / passos, k = t < .5 ? 2*t*t : 1 - (-2*t+2)**2/2; await p.evaluate((v) => window.scrollTo(0, v), de + (para - de) * k); await shot(1/FPS); }
  };
  const tocar = async (loc) => {
    const bx = await loc.boundingBox(); await palco();
    await p.evaluate(([x, y]) => { const t = document.getElementById('__tap'); t.style.left = x+'px'; t.style.top = y+'px'; t.style.display = 'block'; }, [bx.x + bx.width/2, bx.y + bx.height/2]);
    await shot(.3); await p.evaluate(() => { document.getElementById('__tap').style.display = 'none'; });
  };
  const rotulo = (id) => p.getByTestId(id).locator('xpath=..');

  await p.goto('http://127.0.0.1:8127/criar');
  await p.getByTestId('upload-template').waitFor({ state: 'attached' });
  await p.waitForTimeout(800);
  usar('template'); await cap('1. Carrega o <b>desenho</b> da rifa');
  await rolar('estado-template', 330); await shot(.5); await tocar(rotulo('upload-template'));
  await p.getByTestId('upload-template').setInputFiles(R + 'template_exemplo.pdf');
  await p.getByTestId('estado-template').filter({ hasText: '✔' }).waitFor(); await p.waitForTimeout(500); await shot(1.1);
  usar('digitos'); await cap('2. E os <b>algarismos 0–9</b><br>(também do Canva)');
  await rolar('estado-algarismos', 360); await tocar(rotulo('upload-algarismos'));
  await p.getByTestId('upload-algarismos').setInputFiles(R + 'digitos_exemplo.pdf');
  await p.getByTestId('estado-algarismos').filter({ hasText: '✔' }).waitFor(); await p.waitForTimeout(500); await shot(1.1);
  usar('quantas'); await cap('3. Quantas são? <b>500</b>');
  await rolar('ate', 320); const ate = p.getByTestId('ate'); await tocar(ate); await ate.fill('');
  for (const ch of '500') { await ate.pressSequentially(ch); await shot(.22); }
  await p.waitForTimeout(800); await shot(.7);
  usar('nome'); await cap('4. Dá um <b>nome</b>');
  await rolar('nome', 320); const nome = p.getByTestId('nome'); await tocar(nome);
  for (const ch of ['Ri','fa ','de ','Na','tal']) { await nome.pressSequentially(ch); await shot(.14); }
  await p.waitForTimeout(600); await shot(.5);
  usar('gerar'); await cap('5. Carrega em <b>Gerar</b>');
  await rolar('gerar', 420); await shot(.4); await tocar(p.getByTestId('gerar'));
  await p.getByTestId('gerar').click();
  const t0 = Date.now();
  await p.waitForTimeout(400); await shot(.4);
  const desc = p.locator('[data-testid^="descarregar"], a[download], a[href*="descarregar"]').first();
  await desc.waitFor({ timeout: 120000 }); console.log('geração (ms)', Date.now() - t0);
  await p.getByTestId('estado').evaluate((e) => window.scrollTo(0, scrollY + e.getBoundingClientRect().top - 260));
  await cap('Pronto ✔'); await shot(1.2);
  console.log(await p.getByTestId('estado').innerText());
  const [dl] = await Promise.all([p.waitForEvent('download'), desc.click()]);
  await dl.saveAs(S + '/saida_' + dl.suggestedFilename()); console.log(dl.suggestedFilename());
  fs.writeFileSync(S + '/seg.json', JSON.stringify({ seg, n }));
  await b.close();
})();
