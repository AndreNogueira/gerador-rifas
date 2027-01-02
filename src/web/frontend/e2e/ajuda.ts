import { join } from "node:path";
import type { Page } from "@playwright/test";

/** Os ficheiros de exemplo de `tests/fixtures` (na raiz do repositório). */
export const fixture = (nome: string) =>
  join(import.meta.dirname, "..", "..", "..", "..", "tests", "fixtures", nome);

/** Abre «Mais opções» e «Listas e partilha» (#571), que começam fechados; os que já abriram sozinhos ficam como estão. */
export async function abrirOpcoes(page: Page) {
  for (const id of ["mais-opcoes", "listas-partilha"]) {
    const grupo = page.getByTestId(id);
    await grupo.waitFor();
    if (!(await grupo.evaluate((e) => (e as HTMLDetailsElement).open)))
      await grupo.locator("> summary").click();
  }
}
