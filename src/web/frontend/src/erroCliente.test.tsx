import { render, screen } from "@testing-library/react";
import { afterEach, beforeAll, beforeEach, describe, expect, it, vi } from "vitest";
import { ErroRede } from "./api";
import { vigiarErros } from "./erroCliente";
import { ProvedorI18n } from "./i18n";
import { LimiteDeErro } from "./LimiteDeErro";
import { ServidorFalso } from "./servidor-falso";

const SEGREDO = "Maria Silva, rifa dos bombeiros";
const NOSSO = `${window.location.origin}/assets/index-abc.js`;
const EXTENSAO = "chrome-extension://abcdef/conteudo.js";
let enviados: { rota: string; corpo: string }[];

beforeAll(vigiarErros);
beforeEach(() => {
  sessionStorage.clear();
  enviados = [];
  Object.defineProperty(navigator, "sendBeacon", {
    configurable: true,
    value: (rota: string, blob: Blob) => {
      const leitor = new FileReader();
      const envio = { rota, corpo: "" };
      enviados.push(envio);
      leitor.onload = () => {
        envio.corpo = String(leitor.result);
      };
      leitor.readAsText(blob);
      return true;
    },
  });
  window.history.pushState({}, "", "/en/sorteio?s=codigo-secreto");
  vi.spyOn(console, "error").mockImplementation(() => {});
});
afterEach(() => {
  Object.defineProperty(navigator, "sendBeacon", { configurable: true, value: undefined });
  vi.restoreAllMocks();
});

/** Um erro com a mensagem secreta, nascido no ficheiro `onde`; a pilha à maneira do Chrome ou do Firefox. */
function erroEm(onde: string, erro: Error = new TypeError(SEGREDO), chrome = true): Error {
  erro.stack = chrome
    ? `${erro.name}: ${SEGREDO}\n    at fazer (${onde}:1:234)\n    at ${NOSSO}:1:9`
    : `fazer@${onde}:1:234\noutra@${NOSSO}:1:9`;
  return erro;
}
function erroGlobal(onde: string, erro: Error = erroEm(onde)) {
  window.dispatchEvent(new ErrorEvent("error", { message: SEGREDO, filename: onde, error: erro }));
}
function rejeitar(reason: unknown) {
  window.dispatchEvent(Object.assign(new Event("unhandledrejection"), { reason }));
}
function Rebenta(): never {
  throw new ReferenceError(SEGREDO);
}
async function corpos() {
  await vi.waitFor(() => expect(enviados.every((e) => e.corpo)).toBe(true));
  return enviados.map((e) => JSON.parse(e.corpo));
}

describe("avisar dos erros do browser (#346)", () => {
  it("um erro e uma promessa dão um aviso cada, só com códigos: nem a mensagem nem a pilha saem do browser", async () => {
    erroGlobal(NOSSO);
    rejeitar(erroEm(NOSSO, new RangeError(SEGREDO), false));
    expect(await corpos()).toEqual([
      { tipo: "erro", pagina: "/sorteio", classe: "TypeError" },
      { tipo: "promessa", pagina: "/sorteio", classe: "RangeError" },
    ]);
    const tudo = JSON.stringify(enviados);
    for (const x of ["Maria", "assets", "fazer", "codigo-secreto"]) expect(tudo).not.toContain(x);
    expect(enviados.every((e) => e.rota === "/api/erro-cliente")).toBe(true);
  });

  it("no máximo um de cada tipo por separador", async () => {
    for (let i = 0; i < 5; i++) erroGlobal(NOSSO);
    expect(await corpos()).toHaveLength(1);
  });

  it("os erros das extensões, de outros sites, sem origem e a falta de rede não contam", () => {
    erroGlobal(EXTENSAO);
    erroGlobal("https://outro.test/assets/a.js");
    window.dispatchEvent(new ErrorEvent("error", { message: "Script error.", filename: "" }));
    rejeitar(erroEm(EXTENSAO));
    rejeitar(SEGREDO);
    rejeitar(erroEm(NOSSO, new ErroRede()));
    expect(enviados).toEqual([]);
  });

  it("uma classe ou uma página que não conhecemos vai como «outra»", async () => {
    window.history.pushState({}, "", "/a-minha-rifa-secreta");
    const erro = new Error(SEGREDO);
    erro.name = SEGREDO;
    erroGlobal(NOSSO, erroEm(NOSSO, erro));
    expect(await corpos()).toEqual([{ tipo: "erro", pagina: "outra", classe: "outra" }]);
  });

  it("um ficheiro do site que não carrega conta; o de outro site não", async () => {
    for (const src of ["https://outro.test/a.js", NOSSO]) {
      const s = document.createElement("script");
      s.type = "text/nada"; // só para o endereço: não se corre
      s.src = src;
      document.head.append(s);
      s.dispatchEvent(new Event("error"));
      s.remove();
    }
    expect(await corpos()).toEqual([{ tipo: "carregamento", pagina: "/sorteio", classe: "" }]);
  });

  it("uma página que rebenta ao desenhar conta, embora o React apanhe o erro", async () => {
    new ServidorFalso().instalar();
    render(
      <ProvedorI18n>
        <LimiteDeErro caminho="/sorteio">
          <Rebenta />
        </LimiteDeErro>
      </ProvedorI18n>,
    );
    await screen.findByTestId("falha-da-pagina");
    expect(await corpos()).toEqual([{ tipo: "erro", pagina: "/sorteio", classe: "ReferenceError" }]);
  });

  it("o painel do dono não conta", () => {
    window.history.pushState({}, "", "/admin");
    erroGlobal(NOSSO);
    expect(enviados).toEqual([]);
  });
});
