import { expect, test } from "@playwright/test";

// B4: o botão flutuante de voltar ao topo, numa página a sério num browser (sem o motor).
// `pnpm e2e -g topo`.
test("não aparece perto do topo, aparece depois de descer e volta ao topo ao clicar", async ({ page }) => {
  await page.goto("/criar"); // página comprida a sério (a landing pode não ter altura suficiente para o scroll do teste)
  await expect(page.getByTestId("inicio-modelo")).toBeVisible(); // espera que o gerador (preguiçoso desde a issue #225) acabe de montar
  await expect(page.getByTestId("botao-topo")).toBeHidden();

  await page.evaluate(() => window.scrollTo(0, 800));
  const botao = page.getByTestId("botao-topo");
  await expect(botao).toBeVisible();

  await botao.click();
  await expect.poll(() => page.evaluate(() => window.scrollY)).toBe(0);
  await expect(botao).toBeHidden();
});
