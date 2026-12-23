import { readdirSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { COM_CAPA, capaDoVideo } from "./capas";

describe("capas dos vídeos (#322, #362)", () => {
  it("cada nome da lista tem a sua imagem em public/capas, e não sobra nenhuma", () => {
    const imagens = readdirSync(join(import.meta.dirname, "..", "public", "capas"));
    expect(imagens.sort()).toEqual(COM_CAPA.map((n) => `${n}.jpg`).sort());
  });

  it("só os vídeos da lista levam capa", () => {
    expect(capaDoVideo("/videos/tutorial_pt.mp4")).toBe("/capas/tutorial_pt.jpg");
    expect(capaDoVideo("/videos/web_visual_pt.mp4")).toBe("/capas/web_visual_pt.jpg");
    expect(capaDoVideo("/videos/web_visual_en.mp4")).toBeUndefined();
    expect(capaDoVideo("")).toBeUndefined();
  });
});
