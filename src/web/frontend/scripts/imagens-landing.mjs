// Tira os recortes dos 3 passos da página inicial (e2e/imagens-landing.spec.ts) e converte-os para public/landing (scripts/gerar_imagens_landing.py).
// Uso: `pnpm imagens-landing` (todas as línguas) ou `pnpm imagens-landing pt en`. Precisa de `pnpm build` feito e do Chromium do Playwright.
import { spawnSync } from "node:child_process";
import { rmSync } from "node:fs";

const so = process.argv.slice(2);
rmSync("test-results-landing", { recursive: true, force: true });
const r = spawnSync("pnpm", ["exec", "playwright", "test", "e2e/imagens-landing.spec.ts", "--project=motor", "--workers=1"], {
  stdio: "inherit",
  shell: true,
  // são 23 línguas seguidas do mesmo endereço: sem isto o servidor de testes trava-as com o limite por minuto
  env: { ...process.env, GRAVAR_LANDING: so.length ? so.join(",") : "1", RATE_PESADOS_POR_MIN: "5000", RATE_LEVES_POR_MIN: "50000" },
});
if (r.status !== 0) process.exit(r.status ?? 1);
const c = spawnSync("uv", ["run", "python", "scripts/gerar_imagens_landing.py"], { stdio: "inherit", shell: true, cwd: "../../.." });
process.exit(c.status ?? 1);
