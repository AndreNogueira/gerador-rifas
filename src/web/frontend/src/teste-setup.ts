import "@testing-library/jest-dom/vitest";
import { configure } from "@testing-library/react";
import { beforeEach } from "vitest";
import { _cookieBruto, _reiniciar } from "./preferencias";

// dentro do Docker (o CI constrói a imagem com os testes lá dentro) a máquina está carregada e 1 s não chega para a página aparecer
configure({ asyncUtilTimeout: 5000 });

// o endereço do jsdom persiste entre testes do mesmo ficheiro: sem isto, uma língua escolhida num teste (`/en`) mandava no seguinte
beforeEach(() => window.history.replaceState(null, "", "/"));

// os cookies das preferências (`preferencias.ts`) também persistem no jsdom: cada teste começa sem nenhum e sem aviso pendente
beforeEach(() => {
  for (const parte of document.cookie.split(";")) {
    const nome = parte.split("=")[0]?.trim();
    if (nome) _cookieBruto(`${nome}=; Path=/; Max-Age=0`);
  }
  try {
    sessionStorage.clear();
  } catch {
    /* sem armazenamento */
  }
  _reiniciar();
});
