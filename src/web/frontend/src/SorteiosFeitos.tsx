import { useEffect, useRef, useState } from "react";
import { useDialogos } from "./dialogos";
import { localeDe, useI18n } from "./i18n";
import {
  apagarFeito,
  apagarFeitos,
  juntarFeito,
  lerFeitos,
  MAX_FEITOS,
  mudarTitulo,
  type SorteioFeito,
} from "./sorteiosFeitos";

/** O sorteio feito aqui que está à vista; `vez` distingue cada sorteio. */
export interface Atual {
  vez: number;
  ligacao: string;
  numeros: number[];
  titulo: string;
}

/** Os sorteios feitos neste aparelho (#511): guarda o `atual` e lista os últimos, com a ligação de cada um e como os apagar. */
export function SorteiosFeitos({ atual }: { atual: Atual | null }) {
  const { t, lingua } = useI18n();
  const { confirmar } = useDialogos();
  const [lista, setLista] = useState<SorteioFeito[]>(lerFeitos);
  const guardada = useRef<number | null>(null);

  // biome-ignore lint/correctness/useExhaustiveDependencies: só um sorteio novo ou um título novo o mudam
  useEffect(() => {
    if (!atual) return;
    const { vez, ligacao, numeros, titulo } = atual;
    if (guardada.current === vez) return setLista(mudarTitulo(ligacao, titulo));
    guardada.current = vez;
    setLista(juntarFeito({ data: Date.now(), titulo, numeros, ligacao }));
  }, [atual?.vez, atual?.titulo]);

  const apagarTodos = async () => {
    if (await confirmar(t("web_feitos_confirmar"), t("web_feitos_apagar_todos"))) setLista(apagarFeitos());
  };

  if (!lista.length) return null;
  return (
    <div className="sorteios-feitos" data-testid="sorteios-feitos">
      <h2>{t("web_feitos_titulo")}</h2>
      <p className="suave">{t("web_feitos_nota", { max: MAX_FEITOS })}</p>
      <ul>
        {lista.map((s, i) => {
          const data = new Date(s.data).toLocaleString(localeDe(lingua), {
            dateStyle: "medium",
            timeStyle: "short",
          });
          return (
            <li key={s.ligacao} data-testid={`sorteio-feito-${i}`}>
              <p>
                <strong>{s.titulo || t("web_sorteio")}</strong> <span className="suave">{data}</span>
              </p>
              <p className="numeros">
                {/* de um sorteio de nomes (#510) guardam-se as posições, nunca os nomes */}
                {s.ligacao.startsWith("?nomes=")
                  ? t("web_nomes_posicoes", { numeros: s.numeros.join(", ") })
                  : s.numeros.join(", ")}
              </p>
              <div className="botoes">
                {/* uma ligação a sério, que recarrega: abre como a de quem a recebe, sem contar como um sorteio novo */}
                <a
                  href={window.location.pathname + s.ligacao}
                  aria-label={`${t("web_feitos_abrir")}: ${data}`}
                  data-testid={`sorteio-feito-${i}-abrir`}
                >
                  {t("web_feitos_abrir")}
                </a>
                <button
                  type="button"
                  className="texto"
                  onClick={() => setLista(apagarFeito(s.ligacao))}
                  aria-label={`${t("web_guardados_apagar")}: ${data}`}
                  data-testid={`sorteio-feito-${i}-apagar`}
                >
                  {t("web_guardados_apagar")}
                </button>
              </div>
            </li>
          );
        })}
      </ul>
      <div className="botoes">
        <button
          type="button"
          className="secundario"
          onClick={() => void apagarTodos()}
          data-testid="sorteios-feitos-apagar-todos"
        >
          {t("web_feitos_apagar_todos")}
        </button>
      </div>
    </div>
  );
}
