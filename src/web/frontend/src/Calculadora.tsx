import { useState } from "react";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { Back } from "./paginas";
import { reconciliar } from "./reconciliacao";
import {
  type CamposCalculadora,
  calcular,
  centavos,
  inteiroPositivo,
  MOEDAS,
  moedaPadrao,
} from "./rentabilidade";

function nomeMoeda(codigo: string, lingua: string): string {
  try {
    return new Intl.DisplayNames(lingua, { type: "currency" }).of(codigo) ?? codigo;
  } catch {
    return codigo;
  }
}

/** Calculadora de rentabilidade da rifa (`/calculadora-de-rifa`): tudo calculado no browser, sem sessão nem servidor. */
export function Calculadora() {
  const { t, lingua } = useI18n();
  const [moeda, setMoeda] = useState(() => moedaPadrao(lingua));
  const [c, setC] = useState<CamposCalculadora>({
    custoPremios: "",
    outrosCustos: "",
    precoBilhete: "",
    nBilhetes: "",
    percentagem: "100",
  });
  const mudar = (k: keyof CamposCalculadora, v: string) => setC((x) => ({ ...x, [k]: v }));
  const r = calcular(c);
  const dinheiro = new Intl.NumberFormat(lingua, { style: "currency", currency: moeda });
  const formatar = (centimos: number) => dinheiro.format(centimos / 100);

  const [precoBilhete, setPrecoBilhete] = useState("");
  const [vendidos, setVendidos] = useState("");
  const [entregue, setEntregue] = useState("");
  const rec = reconciliar(centavos(precoBilhete), inteiroPositivo(vendidos), centavos(entregue));

  return (
    <div className="pagina">
      <section className="cartao calculadora">
        <h1>{t("web_calculadora")}</h1>
        <p className="texto-longo">{t("web_calculadora_intro")}</p>
        <label>
          {t("web_calc_moeda")}
          <select value={moeda} onChange={(e) => setMoeda(e.target.value)} data-testid="calc-moeda">
            {MOEDAS.map((m) => (
              <option key={m} value={m}>
                {m} – {nomeMoeda(m, lingua)}
              </option>
            ))}
          </select>
        </label>
        <div className="linha">
          <label>
            {t("web_calc_custo_premios")}
            <input
              value={c.custoPremios}
              onChange={(e) => mudar("custoPremios", e.target.value)}
              inputMode="decimal"
              data-testid="calc-custo-premios"
            />
          </label>
          <label>
            {t("web_calc_outros_custos")}
            <input
              value={c.outrosCustos}
              onChange={(e) => mudar("outrosCustos", e.target.value)}
              inputMode="decimal"
              data-testid="calc-outros-custos"
            />
          </label>
        </div>
        <div className="linha">
          <label>
            {t("web_calc_preco_bilhete")}
            <input
              value={c.precoBilhete}
              onChange={(e) => mudar("precoBilhete", e.target.value)}
              inputMode="decimal"
              data-testid="calc-preco-bilhete"
            />
          </label>
          <label>
            {t("web_calc_n_bilhetes")}
            <input
              value={c.nBilhetes}
              onChange={(e) => mudar("nBilhetes", e.target.value)}
              inputMode="numeric"
              data-testid="calc-n-bilhetes"
            />
          </label>
          <label>
            {t("web_calc_percentagem")}
            <input
              value={c.percentagem}
              onChange={(e) => mudar("percentagem", e.target.value)}
              inputMode="numeric"
              data-testid="calc-percentagem"
            />
          </label>
        </div>
        <div className="sorteados" data-testid="calc-resultados">
          <h2>{t("web_calc_resultados")}</h2>
          <dl>
            <dt>{t("web_calc_receita_total")}</dt>
            <dd data-testid="calc-receita-total" data-valor={r.receitaTotal}>
              {formatar(r.receitaTotal)}
            </dd>
            <dt>{t("web_calc_lucro_total")}</dt>
            <dd data-testid="calc-lucro-total" data-valor={r.lucroTotal}>
              {formatar(r.lucroTotal)}
            </dd>
            <dt>{t("web_calc_equilibrio")}</dt>
            <dd data-testid="calc-equilibrio" data-valor={r.equilibrio ?? ""}>
              {r.equilibrio ?? "—"}
            </dd>
            <dt>{t("web_calc_lucro_percentagem", { pct: c.percentagem.trim() || "100" })}</dt>
            <dd data-testid="calc-lucro-percentagem" data-valor={r.lucroPercentagem}>
              {formatar(r.lucroPercentagem)}
            </dd>
          </dl>
          {r.prejuizo && (
            <p role="alert" className="cor-aviso" data-testid="calc-aviso">
              {t("web_calc_aviso_prejuizo")}
            </p>
          )}
        </div>
        <p className="suave">{t("web_calc_como")}</p>
      </section>
      <section className="cartao calculadora" data-testid="reconciliar">
        <h2>
          <Icone nome="moeda" /> {t("web_reconciliar_titulo")}
        </h2>
        <p className="texto-longo">{t("web_reconciliar_intro")}</p>
        <div className="linha">
          <label>
            {t("web_calc_preco_bilhete")}
            <input
              value={precoBilhete}
              onChange={(e) => setPrecoBilhete(e.target.value)}
              inputMode="decimal"
              data-testid="reconciliar-preco-bilhete"
            />
          </label>
          <label>
            {t("web_reconciliar_vendidos")}
            <input
              value={vendidos}
              onChange={(e) => setVendidos(e.target.value)}
              inputMode="numeric"
              data-testid="reconciliar-vendidos"
            />
          </label>
          <label>
            {t("web_reconciliar_entregue")}
            <input
              value={entregue}
              onChange={(e) => setEntregue(e.target.value)}
              inputMode="decimal"
              data-testid="reconciliar-entregue"
            />
          </label>
        </div>
        <div className="sorteados" data-testid="reconciliar-resultados">
          <dl>
            <dt>{t("web_reconciliar_esperado")}</dt>
            <dd data-testid="reconciliar-esperado" data-valor={rec.esperado}>
              {formatar(rec.esperado)}
            </dd>
            <dt>{t("web_reconciliar_diferenca")}</dt>
            <dd data-testid="reconciliar-diferenca" data-valor={rec.diferenca}>
              {rec.diferenca === 0
                ? t("web_reconciliar_certo")
                : rec.diferenca < 0
                  ? t("web_reconciliar_falta", { valor: formatar(-rec.diferenca) })
                  : t("web_reconciliar_sobra", { valor: formatar(rec.diferenca) })}
            </dd>
          </dl>
        </div>
        <p className="suave">{t("web_calc_como")}</p>
        <Back />
      </section>
    </div>
  );
}
