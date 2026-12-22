// Utilitários de descarga partilhados por várias páginas-ferramenta (Gerador, Sorteio, Precário, Etiquetas, Cartaz,
// Calendário de Atividades): ficam à parte de `Gerador.tsx` para esse ficheiro poder carregar-se à parte ("/criar",
// `preguicoso.ts`) sem puxar as outras páginas para o seu pedaço (issue #225, M7.lcp.utilitarios_presos_ao_gerador).

/** Um nome para o ficheiro descarregado: sem o que o Windows não aceita e sem nada de caminhos. */
export function nomeSeguro(nome: string): string {
  return [...nome]
    .filter((c) => c >= " " && !'<>:"/\\|?*'.includes(c))
    .join("")
    .trim()
    .replace(/^[. ]+|[. ]+$/g, "")
    .slice(0, 80);
}

/** Entrega um Blob como descarga. */
export function guardarBlob(blob: Blob, nome: string): void {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = nome;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/** Quanto se espera, depois da última alteração, para refazer a pré-visualização sozinha (o servidor aceita 30 pedidos pesados por minuto). */
export const ESPERA_PREVIA_MS = 700;
