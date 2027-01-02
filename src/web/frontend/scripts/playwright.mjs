// Arranca o Playwright diretamente com o Node, sem shell: os argumentos chegam como foram escritos (um filtro `-g "a|b c"`
// não vira um «pipe» nem se parte nos espaços), também no Windows, onde o `pnpm` é um `.cmd` que só a shell sabe correr.
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";

const cli = createRequire(import.meta.url).resolve("@playwright/test/cli");

export function correrPlaywright(argumentos, variaveis = {}) {
  const r = spawnSync(process.execPath, [cli, "test", ...argumentos], {
    stdio: "inherit",
    env: { ...process.env, ...variaveis },
  });
  return r.status ?? 1;
}
