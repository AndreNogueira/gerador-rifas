import { useSyncExternalStore } from "react";
import { useI18n } from "./i18n";
import { avisoPorVer, avisoVisto, esquecerPreferencias, subscreverAviso } from "./preferencias";
import { Ligacao } from "./rota";

/*
 * O aviso dos cookies das preferências (`preferencias.ts`): aparece só na primeira vez que se guarda uma escolha (língua, tema ou
 * modo), não tapa a página (é um aviso de estado, `role="status"`, num canto) e não bloqueia nada: os cookies só guardam o que a
 * pessoa acabou de escolher e não servem para mais nada. «OK» não o mostra mais; «Esquecer» apaga os cookies e não guarda mais até a
 * página fechar. Sem equivalente na app Windows: lá as preferências ficam no `config.json` da pasta do utilizador, sem cookies.
 */
export function AvisoCookies() {
  const { t } = useI18n();
  const aberto = useSyncExternalStore(subscreverAviso, avisoPorVer, () => false);
  if (!aberto) return null;
  return (
    <div className="aviso-cookies" role="status" data-testid="aviso-cookies">
      <p>
        {t("web_cookies_texto")} <Ligacao para="/privacidade">{t("web_privacidade")}</Ligacao>
      </p>
      <div className="botoes">
        <button type="button" className="botao" onClick={avisoVisto} data-testid="aviso-cookies-ok">
          {t("web_cookies_ok")}
        </button>
        <button
          type="button"
          className="texto"
          onClick={esquecerPreferencias}
          data-testid="aviso-cookies-esquecer"
        >
          {t("web_cookies_esquecer")}
        </button>
      </div>
    </div>
  );
}
