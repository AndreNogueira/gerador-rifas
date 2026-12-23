import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, expect, it, vi } from "vitest";
import { ErroRede } from "./api";
import { ProvedorI18n } from "./i18n";
import { LimiteDeErro } from "./LimiteDeErro";
import { ServidorFalso } from "./servidor-falso";

let servidor: ServidorFalso;
let saudeOk: boolean;
const recarregar = vi.fn();

beforeEach(() => {
  servidor = new ServidorFalso();
  saudeOk = true;
  const original = servidor.manejar;
  servidor.manejar = (entrada, init) =>
    String(entrada) === "/health" && !saudeOk
      ? Promise.reject(new TypeError("Failed to fetch"))
      : original(entrada, init);
  servidor.instalar();
  recarregar.mockClear();
  vi.stubGlobal("location", { ...window.location, reload: recarregar });
  vi.spyOn(console, "error").mockImplementation(() => {});
});
afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});

function Rebenta({ erro }: { erro: unknown }): never {
  throw erro;
}
const arvore = (caminho: string, erro: unknown) => (
  <ProvedorI18n>
    <p>cabeçalho</p>
    <LimiteDeErro caminho={caminho}>{erro ? <Rebenta erro={erro} /> : <p>outra página</p>}</LimiteDeErro>
  </ProvedorI18n>
);

it("uma página que não carregou não leva o resto do site; o botão só recarrega quando o servidor responde", async () => {
  saudeOk = false;
  render(arvore("/precario", new ErroRede()));
  expect(await screen.findByTestId("falha-da-pagina")).toHaveTextContent("Sem ligação ao servidor.");
  expect(screen.getByText("cabeçalho")).toBeInTheDocument();
  await userEvent.click(screen.getByTestId("tentar-de-novo"));
  await waitFor(() => expect(screen.getByTestId("tentar-de-novo")).toBeEnabled());
  expect(recarregar).not.toHaveBeenCalled();
  saudeOk = true;
  window.dispatchEvent(new Event("online")); // e recupera sozinha quando a rede volta
  await waitFor(() => expect(recarregar).toHaveBeenCalledTimes(1));
});

it("mudar de página limpa a falha", async () => {
  const { rerender } = render(arvore("/precario", new ErroRede()));
  await screen.findByTestId("falha-da-pagina");
  rerender(arvore("/", null));
  expect(await screen.findByText("outra página")).toBeInTheDocument();
  expect(screen.queryByTestId("falha-da-pagina")).toBeNull();
});

it("um erro do código não se disfarça de falha de rede", async () => {
  render(arvore("/precario", new RangeError("detalhe interno")));
  const falha = await screen.findByTestId("falha-da-pagina");
  expect(falha).not.toHaveTextContent("Sem ligação ao servidor.");
  expect(falha).not.toHaveTextContent("detalhe interno");
});
