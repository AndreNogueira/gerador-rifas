// Service worker do Gerador de Rifas: guarda só a «casca» da app (HTML, JS, CSS, ícones e os textos da interface) para a app
// instalada abrir mesmo sem rede. A geração precisa SEMPRE do servidor e nunca passa por aqui: /api (exceto os textos), /health,
// /admin, /ajuda e /videos vão direitos à rede. O nome da cache leva a versão da app (`/sw.js?v=3.14.0`): cada versão nova
// instala uma cache nova e apaga as antigas. Ficheiro simples e legível de propósito (não passa pelo ofuscador).
const VERSAO = new URL(self.location.href).searchParams.get("v") || "0";
const CACHE = `rifas-casca-${VERSAO}`;
const NUNCA = ["/api", "/health", "/admin", "/ajuda", "/videos", "/sw.js", "/sorteio-incorporado"]; // o caminho ou o que está debaixo dele
const TEXTOS = /^\/api\/(linguas|textos\/[\w-]+)$/; // com hífen: pt-br

/** As línguas cujos textos se guardam: o português (a casca é a de `/`), a das páginas abertas e as que a cache da versão anterior já tinha. */
async function textosEmUso() {
  const usados = new Set(["/api/linguas", "/api/textos/pt"]);
  for (const janela of await self.clients.matchAll({ type: "window", includeUncontrolled: true })) {
    const lingua = /^\/([a-z]{2}(?:-[a-z]{2})?)(?=\/|$)/.exec(new URL(janela.url).pathname);
    if (lingua) usados.add(`/api/textos/${lingua[1]}`);
  }
  for (const nome of await caches.keys()) {
    if (!nome.startsWith("rifas-casca-")) continue;
    for (const pedido of await (await caches.open(nome)).keys()) {
      const caminho = new URL(pedido.url).pathname;
      if (TEXTOS.test(caminho)) usados.add(caminho);
    }
  }
  return [...usados];
}

async function instalar() {
  const cache = await caches.open(CACHE);
  // a casca de `/` pede-se SEM cookies: com o cookie da língua o servidor redirecionaria `/` para `/en` e a casca guardada seria a
  // de outra página (ver src/preferencias.ts)
  const casca = await fetch(new Request("/", { credentials: "omit", cache: "no-cache" }));
  if (!casca.ok) throw new Error("sem casca");
  const html = await casca.clone().text();
  // sem o JavaScript e o CSS que o HTML pede a app não abre: se um deles falhar, a versão nova não se instala e fica a anterior
  await cache.addAll([...new Set(html.match(/\/assets\/[\w.-]+\.(?:js|css)/g)), "/icone.svg"]);
  await cache.put("/", casca);
  // o resto é bom ter mas não impede a instalação: os textos em uso e o código do gerador, onde a app instalada abre (`casca.json` é
  // escrito pelo `vite.config.ts`)
  const gerador = await fetch("/casca.json", { cache: "no-store" })
    .then((r) => (r.ok ? r.json() : []))
    .catch(() => []);
  const extras = [...(await textosEmUso()), ...gerador];
  await Promise.all(
    extras.map((caminho) =>
      fetch(caminho)
        .then((r) => (r.ok ? cache.put(caminho, r) : undefined))
        .catch(() => undefined),
    ),
  );
}

self.addEventListener("install", (evento) => {
  evento.waitUntil(instalar().then(() => self.skipWaiting()));
});

self.addEventListener("activate", (evento) => {
  evento.waitUntil(
    caches
      .keys()
      .then((nomes) => Promise.all(nomes.filter((n) => n.startsWith("rifas-casca-") && n !== CACHE).map((n) => caches.delete(n))))
      .then(() => self.clients.claim()),
  );
});

function guardar(pedido, resposta) {
  // um redirecionamento (p.ex. `/` → `/en` pelo cookie da língua) nunca fica em cache como se fosse a página pedida
  if (resposta && resposta.ok && !resposta.redirected) {
    const copia = resposta.clone();
    caches.open(CACHE).then((c) => c.put(pedido, copia));
  }
  return resposta;
}

self.addEventListener("fetch", (evento) => {
  const pedido = evento.request;
  if (pedido.method !== "GET") return;
  const url = new URL(pedido.url);
  if (url.origin !== self.location.origin) return;
  const caminho = url.pathname;
  const eTextos = TEXTOS.test(caminho);
  if (!eTextos && NUNCA.some((p) => caminho === p || caminho.startsWith(`${p}/`))) return;

  if (pedido.mode === "navigate") {
    // páginas: rede primeiro (o servidor monta o HTML por rota); sem rede, a casca da página inicial
    evento.respondWith(
      fetch(pedido)
        .then((r) => (caminho === "/" ? guardar("/", r) : r))
        .catch(() => caches.match("/").then((m) => m || Response.error())),
    );
  } else if (eTextos) {
    // os textos da interface: rede primeiro (podem mudar com a versão), cache se não houver rede
    evento.respondWith(
      fetch(pedido)
        .then((r) => guardar(pedido, r))
        .catch(() => caches.match(pedido).then((m) => m || Response.error())),
    );
  } else if (caminho.startsWith("/assets/") || caminho.startsWith("/icone") || caminho === "/manifest.webmanifest") {
    // ficheiros com hash no nome (ou ícones): cache primeiro
    evento.respondWith(caches.match(pedido).then((m) => m || fetch(pedido).then((r) => guardar(pedido, r))));
  }
});
