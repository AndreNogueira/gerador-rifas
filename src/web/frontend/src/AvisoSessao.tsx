import { useI18n } from "./i18n";
import { useLocalizacao } from "./rota";
import { useSessao } from "./sessao";

/*
 * Aviso de que a sessão vai expirar em breve por inatividade (`JOB_TTL_MIN`, issue #238): só em "/criar" (as
 * outras páginas, a landing incluída, nem sequer usam a sessão a sério — issue #225). Canto inferior esquerdo,
 * como `AvisoCookies`, não bloqueia nada: «Continuar» faz um pedido leve que já renova a sessão (`sessoes.py::tocar()`
 * em cada `GET /api/sessoes/{id}`), sem rota nova.
 */
export function AvisoSessao() {
  const { t } = useI18n();
  const caminho = useLocalizacao().split("?")[0] ?? "/";
  const { expiraEmBreve, renovarSessao } = useSessao();
  if (caminho !== "/criar" || !expiraEmBreve) return null;
  return (
    <div className="aviso-sessao" role="status" data-testid="aviso-sessao">
      <p>{t("web_sessao_a_expirar")}</p>
      <div className="botoes">
        <button
          type="button"
          className="botao"
          onClick={() => void renovarSessao()}
          data-testid="aviso-sessao-continuar"
        >
          {t("web_sessao_continuar")}
        </button>
      </div>
    </div>
  );
}
