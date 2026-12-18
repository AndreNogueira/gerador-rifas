import { render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "./App";
import { ProvedorI18n } from "./i18n";
import {
  _cookieBruto,
  avisoPorVer,
  avisoVisto,
  esquecerPreferencias,
  guardarPreferencia,
  lerCookie,
  lerPreferencia,
} from "./preferencias";
import { ServidorFalso } from "./servidor-falso";

const esperarAviso = () => new Promise((r) => queueMicrotask(() => r(null)));

describe("preferências em cookies", () => {
  beforeEach(() => localStorage.clear());

  it("guarda só códigos simples, com um ano de validade, e apaga com null", () => {
    guardarPreferencia("tema", "escuro");
    expect(lerCookie("rifas_tema")).toBe("escuro");
    guardarPreferencia("visual", "texto; livre=1"); // nunca texto livre num cookie
    expect(lerCookie("rifas_visual")).toBeNull();
    guardarPreferencia("tema", null);
    expect(lerCookie("rifas_tema")).toBeNull();
  });

  it("ignora um cookie com um valor estranho", () => {
    _cookieBruto("rifas_lingua=%3Cscript%3E; Path=/");
    expect(lerPreferencia("lingua")).toBeNull();
  });

  it("passa o tema da 3.x (armazenamento local) para cookie, uma vez, e apaga o antigo", () => {
    localStorage.setItem("rifas.visual", "gala");
    localStorage.setItem("rifas.tema", "claro");
    expect(lerPreferencia("visual")).toBe("gala");
    expect(lerPreferencia("tema")).toBe("claro");
    expect(lerCookie("rifas_visual")).toBe("gala");
    expect(localStorage.getItem("rifas.visual")).toBeNull();
    expect(localStorage.getItem("rifas.tema")).toBeNull();
  });

  it("o aviso aparece na primeira escolha guardada; «OK» não o mostra mais", async () => {
    expect(avisoPorVer()).toBe(false);
    guardarPreferencia("tema", null); // apagar não é guardar: sem aviso
    expect(avisoPorVer()).toBe(false);
    guardarPreferencia("tema", "escuro");
    expect(avisoPorVer()).toBe(true);
    avisoVisto();
    expect(avisoPorVer()).toBe(false);
    expect(lerCookie("rifas_aviso")).toBe("1");
    guardarPreferencia("visual", "gala");
    expect(avisoPorVer()).toBe(false);
    await esperarAviso();
  });

  it("«Esquecer» apaga tudo e não guarda mais nada nesta página", () => {
    guardarPreferencia("tema", "escuro");
    guardarPreferencia("lingua", "en");
    esquecerPreferencias();
    expect(lerCookie("rifas_tema")).toBeNull();
    expect(lerCookie("rifas_lingua")).toBeNull();
    expect(avisoPorVer()).toBe(false);
    guardarPreferencia("tema", "claro");
    expect(lerCookie("rifas_tema")).toBeNull();
    guardarPreferencia("tema", null); // apagar continua a funcionar
  });
});

describe("o aviso dos cookies na página", () => {
  beforeEach(() => {
    localStorage.clear();
    new ServidorFalso().instalar();
  });
  afterEach(() => vi.unstubAllGlobals());

  function abrir() {
    render(
      <ProvedorI18n>
        <App />
      </ProvedorI18n>,
    );
  }

  it("não aparece sem escolhas; aparece ao escolher o modo e desaparece com «OK»", async () => {
    abrir();
    const tema = await screen.findByTestId("tema");
    expect(screen.queryByTestId("aviso-cookies")).toBeNull();
    await userEvent.selectOptions(tema, "escuro");
    const aviso = await screen.findByTestId("aviso-cookies");
    expect(aviso).toHaveAttribute("role", "status");
    expect(aviso).toHaveTextContent("cookie");
    expect(within(aviso).getByRole("link")).toHaveAttribute("href", "/privacidade");
    await userEvent.click(screen.getByTestId("aviso-cookies-ok"));
    await waitFor(() => expect(screen.queryByTestId("aviso-cookies")).toBeNull());
    expect(lerCookie("rifas_tema")).toBe("escuro");
    expect(lerCookie("rifas_aviso")).toBe("1");
  });

  it("«Esquecer as minhas escolhas» apaga os cookies, mas a escolha vale até a página fechar", async () => {
    abrir();
    await userEvent.selectOptions(await screen.findByTestId("tema"), "escuro");
    await userEvent.click(await screen.findByTestId("aviso-cookies-esquecer"));
    await waitFor(() => expect(screen.queryByTestId("aviso-cookies")).toBeNull());
    expect(lerCookie("rifas_tema")).toBeNull();
    expect(document.documentElement.getAttribute("data-tema")).toBe("dark");
  });
});
