// Grava o vídeo de 60 s em inglês, sem som (ver README.md). Uso, a partir da raiz do repositório:
//   1. pnpm --dir src/web/frontend install && pnpm --dir src/web/frontend build
//   2. PORT=8127 uv run python -m src.web        (noutro terminal)
//   3. node docs/divulgacao/videos/gravar_60s.cjs <pasta_de_saida>
const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const RAIZ = path.resolve(__dirname, '../../..');
const { chromium } = require(require.resolve('@playwright/test', { paths: [path.join(RAIZ, 'src/web/frontend')] }));
const L = path.resolve(process.argv[2] || 'video-60s'), B = 'http://127.0.0.1:8127/en';
const py = (cmd) => execFileSync('uv', ['run', 'python', path.join(__dirname, 'preparar.py'), cmd, L], { cwd: RAIZ, stdio: 'inherit' });
const uri = (f) => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
(async () => {
  fs.mkdirSync(L + '/f', { recursive: true }); py('modelo');
  if (!fs.existsSync(L + '/drand.json')) fs.writeFileSync(L + '/drand.json', await (await fetch('https://api.drand.sh/public/latest')).text());
  const fixo = '/opt/pw-browsers/chromium';   // como em playwright.config.ts
  const b = await chromium.launch(fs.existsSync(fixo) ? { executablePath: fixo } : {});
  const c = await b.newContext({ viewport: { width: 360, height: 640 }, deviceScaleFactor: 3, locale: 'en-GB', isMobile: true, hasTouch: true, acceptDownloads: true });
  const p = await c.newPage(); const card = await b.newPage({ viewport: { width: 360, height: 640 }, deviceScaleFactor: 3 });
  let n = 0, cur; const seg = {};
  const shot = async (secs, pg = p) => { const f = `${L}/f/${String(n++).padStart(4,'0')}.jpg`; await pg.screenshot({ path: f, type: 'jpeg', quality: 92 }); seg[cur].push([f, secs]); };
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
  const id = (x) => p.getByTestId(x);
  const rolar = async (loc, y = 300, passos = 14) => {
    const [de, para] = await loc.evaluate((e, y) => [scrollY, Math.max(0, scrollY + e.getBoundingClientRect().top - y)], y);
    for (let i = 1; i <= passos; i++) { const t = i / passos, k = t < .5 ? 2*t*t : 1 - (-2*t+2)**2/2; await p.evaluate((v) => window.scrollTo(0, v), de + (para - de) * k); await shot(1/30); }
  };
  const tocar = async (loc) => {
    const bx = await loc.boundingBox(); await palco();
    await p.evaluate(([x, y]) => { const t = document.getElementById('__tap'); t.style.left = x+'px'; t.style.top = y+'px'; t.style.display = 'block'; }, [bx.x + bx.width/2, bx.y + bx.height/2]);
    await shot(.35); await p.evaluate(() => { document.getElementById('__tap').style.display = 'none'; });
  };
  const escrever = async (x, partes, ms = .18) => { const l = id(x); await tocar(l); await l.fill(''); for (const s of partes) { await l.pressSequentially(s); await shot(ms); } };
  const pausa = (ms = 600) => p.waitForTimeout(ms);

  // 1. desenho do Canva
  await p.goto(B + '/criar'); await id('upload-template').waitFor({ state: 'attached' }); await pausa(800);
  usar('upload'); await cap('Got a <b>Canva design</b>?<br>Upload it');
  await rolar(id('estado-template'), 330); await shot(.7); await tocar(id('upload-template').locator('xpath=..'));
  await id('upload-template').setInputFiles(L + '/spring-raffle.pdf'); await id('estado-template').filter({ hasText: '✔' }).waitFor(); await pausa(); await shot(1);
  usar('digitos'); await cap('Add the <b>digits 0–9</b><br>in your font');
  await rolar(id('estado-algarismos'), 360); await shot(.5); await tocar(id('upload-algarismos').locator('xpath=..'));
  await id('upload-algarismos').setInputFiles(L + '/digits.pdf'); await id('estado-algarismos').filter({ hasText: '✔' }).waitFor(); await pausa(); await shot(1);
  usar('quantas'); await cap('How many tickets?<br><b>500</b>'); await rolar(id('ate'), 320); await escrever('ate', ['5','0','0'], .25); await pausa(800); await shot(1);
  usar('nome'); await cap('Name your <b>files</b>'); await rolar(id('nome'), 320); await escrever('nome', ['Spr','ing ','raf','fle']); await pausa(); await shot(.5);
  usar('gerar'); await cap('Tap <b>Generate</b>'); await rolar(id('gerar'), 420); await shot(.6); await tocar(id('gerar')); await id('gerar').click(); await pausa(300); await shot(.4);
  await id('descarregar').waitFor({ timeout: 120000 });
  usar('pronto'); await id('estado').evaluate((e) => window.scrollTo(0, scrollY + e.getBoundingClientRect().top - 260)); await cap('<b>Ready</b> to print ✔'); await shot(1);
  console.log(await id('estado').innerText());
  const [dl] = await Promise.all([p.waitForEvent('download'), id('descarregar').click()]); await dl.saveAs(L + '/saida.zip');
  py('folhas');

  // 2. galeria
  await p.goto(B + '/criar'); await pausa(1200);
  await id('limpar').click().catch(() => {}); await pausa(800); await p.goto(B + '/criar'); await pausa(1200);
  usar('escolher'); await cap('No design?<br><b>Pick one</b>'); await rolar(id('galeria'), 200);
  if (!(await id('galeria-desenho').isVisible())) await id('galeria').locator('summary').click();
  await rolar(id('galeria-desenho'), 250); await tocar(id('galeria-desenho')); await id('galeria-desenho').click(); await pausa(); await shot(1.6);
  const ops = p.getByRole('option'); console.log('desenhos', await ops.count());
  let natal = p.getByRole('option', { name: /xmas|noel|natal|christ/i }).first(); if (!(await natal.count())) natal = ops.nth(2); await natal.scrollIntoViewIfNeeded();
  await tocar(natal); await natal.click(); await pausa(); await shot(.6);
  usar('preencher'); await cap('Add your title<br>and <b>prizes</b>');
  await rolar(id('galeria-titulo'), 250); await escrever('galeria-titulo', ['Christ','mas ','raf','fle']);
  await rolar(id('galeria-premio-1'), 300, 8); await escrever('galeria-premio-1', ['Christ','mas ','ham','per']);
  await escrever('galeria-premio-2', ['Shop','ping ','vou','cher']);
  usar('previa'); await cap('See it <b>before</b><br>you use it'); await id('galeria-previa').waitFor(); await pausa(2500); await rolar(id('galeria-previa'), 170); await shot(2.5);
  await rolar(id('galeria-usar'), 420); await tocar(id('galeria-usar')); await id('galeria-usar').click(); await id('estado-template').filter({ hasText: 'galeria-' }).waitFor(); await pausa(); await rolar(id('estado-template'), 330); await shot(1);

  // 3. sorteio
  await p.goto(B + '/sorteio'); await id('sorteio-sortear').waitFor(); await pausa(800);
  usar('sorteio'); await cap('Then draw<br>the <b>winners</b>'); await rolar(id('sorteio-de'), 250);
  await escrever('sorteio-de', ['1']); await escrever('sorteio-ate', ['500']); await escrever('sorteio-n', ['3']);
  await rolar(id('sorteio-semente'), 280, 8); await p.route('https://api.drand.sh/**', (r) => r.fulfill({ contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: fs.readFileSync(L + '/drand.json', 'utf8') }));
  await rolar(id('sorteio-drand'), 360, 8); await tocar(id('sorteio-drand')); await id('sorteio-drand').click(); await pausa(); await rolar(id('sorteio-semente'), 280, 8); await shot(1.2);
  await rolar(id('sorteio-sortear'), 420, 8); await tocar(id('sorteio-sortear')); await id('sorteio-sortear').click(); await id('sorteio-resultado').waitFor(); await pausa();
  usar('resultado'); await cap('Same code,<br><b>same result</b>'); await rolar(id('sorteio-resultado'), 190); await shot(2);

  // cartões
  const css = `<meta charset="utf-8"><style>*{margin:0;box-sizing:border-box}body{width:360px;height:640px;overflow:hidden;background:#141028;color:#fff;font:800 30px/1.2 system-ui,sans-serif;text-align:center;position:relative}
.t{position:absolute;left:18px;right:18px;z-index:2}b{color:#ffc247}img{position:absolute;left:50%;width:300px;border-radius:8px;box-shadow:0 18px 50px rgba(0,0,0,.55)}</style>`;
  const e = (t) => 1 - (1 - t) ** 3;
  const anim = async (secs, fn) => { const q = Math.round(secs * 30); for (let i = 0; i < q; i++) { await card.setContent(css + fn(i / Math.max(1, q - 1)), { waitUntil: 'load' }); await shot(1/30, card); } };
  const F = (i) => uri(`${L}/folha${i}.png`);
  usar('gancho'); await anim(3, (t) => `<div class="t" style="top:80px;font-size:38px">Numbering<br><b>500 raffle tickets</b><br>by hand?</div><img src="${F(0)}" style="top:300px;transform:translateX(-50%) rotate(-5deg) scale(${1+.12*t})">`);
  usar('prova'); await anim(4, (t) => `<div class="t" style="top:70px">Get them<br><b>already numbered</b></div><img src="${F(0)}" style="top:175px;transform-origin:50% 5%;transform:translateX(-50%) scale(${1+.17*e(Math.min(1,t*1.5))})">`);
  usar('folhas'); const nomes = ['0001 – 0005','0006 – 0010','0011 – 0015','0016 – 0020','… up to 0500'];
  for (let i = 0; i < 5; i++) await anim(i === 4 ? 1.7 : .7, (t) => `<div class="t" style="top:62px">500 tickets<br><b>100 sheets</b></div><div class="t" style="top:150px;font-size:22px">${nomes[i]}</div><img src="${F(i)}" style="top:190px;transform:translateX(calc(-50% + ${(1-e(Math.min(1,t*3)))*70}px))">`);
  usar('fim'); await anim(1, () => `<div class="t" style="top:150px;font-size:34px">Raffle Generator</div><div class="t" style="top:245px;font-size:27px">No install<br>No account<br>23 languages</div><div class="t" style="top:420px;font-size:34px"><b>Link in profile</b></div>`);

  const alvo = { gancho:3, prova:4, upload:4, digitos:3.5, quantas:3.5, nome:3, gerar:3, pronto:2.5, folhas:4.5, escolher:5, preencher:5.5, previa:5, sorteio:5.5, resultado:4, fim:4 };
  let l = '', t = 0, ult; const tempos = {};
  for (const [k, alvoS] of Object.entries(alvo)) {
    const q = seg[k], antes = q.slice(0,-1).reduce((a,x)=>a+x[1],0), natural = antes + q.at(-1)[1];
    const fator = antes + .4 > alvoS ? (alvoS - .4) / antes : 1;
    const durs = q.slice(0,-1).map((x) => x[1]*fator); durs.push(alvoS - durs.reduce((a,x)=>a+x,0));
    q.forEach(([f], i) => { l += `file '${f}'\nduration ${durs[i].toFixed(4)}\n`; ult = f; });
    tempos[k] = [t, t + alvoS]; t += alvoS; console.log(k, natural.toFixed(1), '->', alvoS);
  }
  fs.writeFileSync(L + '/lista.txt', l + `file '${ult}'\n`); fs.writeFileSync(L + '/tempos.json', JSON.stringify(tempos)); console.log('total', t);
  await b.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', L + '/lista.txt', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
    '-vf', 'fps=30,scale=1080:1920,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-t', '60', '-movflags', '+faststart', L + '/raffle-60s-en.mp4']);
})();
