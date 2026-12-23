import { readFileSync } from "node:fs";
import { join } from "node:path";
import { render } from "@testing-library/react";
import { expect, it } from "vitest";
import { Casca } from "./Casca";

it("a casca do React é igual à que o index.html mostra antes de o JavaScript correr", () => {
  const html = readFileSync(join(__dirname, "..", "index.html"), "utf8");
  const pagina = new DOMParser().parseFromString(html, "text/html");
  const estatica = pagina.querySelector("#raiz > .casca");
  expect(estatica).not.toBeNull();
  const { container } = render(<Casca />);
  expect(container.firstChild?.isEqualNode(estatica)).toBe(true);
});
