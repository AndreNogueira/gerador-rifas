/**
 * A capa (`poster`) de um vídeo, em `public/capas/`: o primeiro fotograma é o que o leitor mostra antes de tocar, e nestes é uma
 * página em branco (#362); o tutorial principal leva também a sua, a que os dados estruturados de `/video` anunciam (#322).
 */
export const COM_CAPA: readonly string[] = [
  "tutorial_en",
  "tutorial_pt",
  "web_calendario_pt",
  "web_comentarios_pt",
  "web_partilhar_pt",
  "web_precario_pt",
  "web_visual_pt",
];

export function capaDoVideo(url: string): string | undefined {
  const nome = /([a-z0-9_]+)\.mp4(?:\?.*)?$/.exec(url)?.[1];
  return nome && COM_CAPA.includes(nome) ? `/capas/${nome}.jpg` : undefined;
}
