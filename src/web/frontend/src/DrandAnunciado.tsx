import { useState } from "react";
import { codigoDoDrand, horaDaRonda, rondaDoDrand } from "./drand";
import { localeDe, useI18n } from "./i18n";

/** Um erro de quem usa (hora ou ronda inválida, ou ainda por sair), já traduzido. */
export class AvisoDrand extends Error {}

function quando(ronda: number, lingua: string): string {
  return new Date(horaDaRonda(ronda) * 1000).toLocaleString(localeDe(lingua), {
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    timeZoneName: "short",
  });
}

/**
 * #615: quem anunciou uma hora ou uma ronda antes de vender pede essa, e não a do momento do clique. `campos` vai junto do botão do drand;
 * `obter` devolve o código (a ronda manda na hora; sem nenhuma, o mais recente).
 */
export function useDrandAnunciado() {
  const { t, lingua } = useI18n();
  const [hora, setHora] = useState("");
  const [ronda, setRonda] = useState("");
  const obter = async (): Promise<string> => {
    let pedida: number | undefined;
    if (ronda.trim()) pedida = /^\d{1,12}$/.test(ronda.trim()) ? Number(ronda) : 0;
    else if (hora) pedida = rondaDoDrand(new Date(hora).getTime() / 1000);
    if (pedida !== undefined) {
      if (!(pedida > 0)) throw new AvisoDrand(t("web_drand_invalida"));
      if (horaDaRonda(pedida) * 1000 > Date.now())
        throw new AvisoDrand(t("web_drand_ainda", { quando: quando(pedida, lingua) }));
    }
    return codigoDoDrand(pedida);
  };
  const campos = (
    <details className="drand-anunciado">
      <summary>{t("web_drand_anunciado")}</summary>
      <label>
        {t("web_drand_hora")}
        <input
          type="datetime-local"
          value={hora}
          onChange={(e) => setHora(e.target.value)}
          data-testid="drand-hora"
        />
      </label>
      <label>
        {t("web_drand_ronda")}
        <input
          value={ronda}
          onChange={(e) => setRonda(e.target.value)}
          inputMode="numeric"
          maxLength={12}
          autoComplete="off"
          data-testid="drand-ronda"
        />
      </label>
      <p className="suave dica">{t("web_drand_dica")}</p>
    </details>
  );
  return { campos, obter };
}

/** A ronda e a hora dos códigos do drand com que se sorteou; um código escrito à mão não diz nada. */
export function RondasDoCodigo({ codigos }: { codigos: string[] }) {
  const { t, lingua } = useI18n();
  const rondas = [...new Set(codigos.map((c) => Number(/^drand:(\d{1,12}):/.exec(c.trim())?.[1] ?? 0)))];
  return rondas
    .filter((r) => r > 0)
    .map((r) => (
      <p key={r} className="suave dica" data-testid="sorteio-ronda">
        {t("web_drand_feito", { ronda: String(r), quando: quando(r, lingua) })}
      </p>
    ));
}
