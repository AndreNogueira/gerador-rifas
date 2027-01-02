// Grava os vídeos das funcionalidades (e2e/videos.spec.ts) com o browser a sério. Uso: `pnpm videos` (todos) ou `pnpm videos series qr` (só esses).
// Precisa de `pnpm build` feito e do Chromium do Playwright. Depois: `uv run --with imageio-ffmpeg python scripts/videos_para_mp4.py` (na raiz).
import { correrPlaywright } from "./playwright.mjs";

const so = process.argv.slice(2);
process.exit(correrPlaywright(["e2e/videos.spec.ts"], { GRAVAR_VIDEOS: so.length ? so.join(",") : "1" }));
