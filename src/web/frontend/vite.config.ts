import react from "@vitejs/plugin-react";
import type { Plugin } from "vite";
import { defineConfig } from "vitest/config";
import { ofuscar } from "./ofuscar";

// Em desenvolvimento o Vite (5173) reencaminha a API para o FastAPI (python -m src.web, porta 8080).
const api = process.env.API_URL ?? "http://127.0.0.1:8080";

/** Escreve `dist/casca.json`: os ficheiros do gerador (`/criar`), que o service worker guarda ao instalar para a app instalada abrir sem rede. */
function cascaDoGerador(): Plugin {
  return {
    name: "casca-do-gerador",
    generateBundle(_, pacote) {
      const nomes = new Set<string>();
      const juntar = (nome: string) => {
        const parte = pacote[nome];
        if (nomes.has(nome) || parte?.type !== "chunk") return;
        nomes.add(nome);
        for (const outro of parte.imports) juntar(outro);
      };
      for (const parte of Object.values(pacote))
        if (parte.type === "chunk" && parte.facadeModuleId?.endsWith("/src/Gerador.tsx"))
          juntar(parte.fileName);
      if (!nomes.size) this.error("casca.json: não encontrei o ficheiro do gerador (src/Gerador.tsx)");
      const source = JSON.stringify([...nomes].map((n) => `/${n}`));
      this.emitFile({ type: "asset", fileName: "casca.json", source });
    },
  };
}

export default defineConfig({
  plugins: [react(), ofuscar(), cascaDoGerador()],
  server: { proxy: { "/api": api, "/health": api } },
  build: {
    outDir: "dist",
    sourcemap: false, // um mapa publicado desfaria a ofuscação (e pesa mais de 1 MB)
    cssCodeSplit: false, // UM só CSS
    // as letras nunca vão embutidas no CSS (#585): o browser só descarrega as do tema em uso; as outras imagens pequenas seguem a regra do Vite
    assetsInlineLimit: (ficheiro) => (/\.woff2?$/.test(ficheiro) ? false : undefined),
    // as partes preguiçosas (Admin, Editor, Sorteio) são ficheiros à parte e partilham com o principal um pedaço pequeno (o runtime do JSX): o Vite liga-o no
    // index.html com `modulepreload` para o browser o pedir JÁ, em paralelo com o principal (senão só o descobria depois de o carregar: uma viagem a mais à rede)
    modulePreload: { polyfill: false },
  },
  // 20 s: os testes dos temas compilam os 14 temas com o Sass, o que numa máquina ocupada passa dos 5 s por omissão
  test: {
    environment: "jsdom",
    globals: true,
    exclude: ["e2e/**", "node_modules/**", "dist/**"],
    setupFiles: ["./src/teste-setup.ts"],
    testTimeout: 20000,
  },
});
