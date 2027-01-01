import { lazy, StrictMode, Suspense } from "react";
import "@fontsource-variable/bricolage-grotesque";
import "@fontsource-variable/fraunces";
import "@fontsource-variable/fredoka";
import "@fontsource-variable/jetbrains-mono";
import "@fontsource-variable/jost";
import "@fontsource-variable/orbitron";
import "@fontsource-variable/pixelify-sans";
import "@fontsource-variable/playfair-display";
import "@fontsource-variable/source-serif-4";
import "@fontsource-variable/space-grotesk";
import "@fontsource/alfa-slab-one";
import "@fontsource/creepster";
import "@fontsource/marcellus";
import "@fontsource/rye";
import { createRoot } from "react-dom/client";
import { App } from "./App";
import { Casca } from "./Casca";
import { INCORPORADO } from "./caminhos";
import { vigiarErros } from "./erroCliente";
import { ProvedorI18n, useI18n } from "./i18n";
import "./estilos/main.scss";

// O sorteio que se põe noutros sites (#512) decide-se aqui, uma só vez, e nunca muda: o servidor deixou este endereço aparecer dentro de outro site, e
// por isso nada do resto do site (nem o que usa cookies ou guarda no aparelho, como o tema, o aviso de erros ou a app instalável) se monta nele.
const incorporado = window.location.pathname === INCORPORADO;
function SemFicheiro() {
  const { t } = useI18n();
  return <p role="alert">{t("web_erro_rede")}</p>;
}
// sem `preguicoso()`, que se lembra de ter recarregado
const SorteioIncorporado = lazy(() =>
  import("./SorteioIncorporado")
    .then((m) => ({ default: m.SorteioIncorporado }))
    .catch(() => ({ default: SemFicheiro })),
);

if (!incorporado) vigiarErros();
const raiz = document.getElementById("raiz");
if (!raiz) throw new Error("falta #raiz");
createRoot(raiz).render(
  <StrictMode>
    <ProvedorI18n>
      {incorporado ? (
        <Suspense fallback={<Casca />}>
          <SorteioIncorporado />
        </Suspense>
      ) : (
        <App />
      )}
    </ProvedorI18n>
  </StrictMode>,
);
