import { useEffect, useId, useState } from "react";
import { api } from "./api";
import { localeDe, useI18n } from "./i18n";
import { Icone } from "./icones";
import { Back } from "./paginas";
import { reconciliar } from "./reconciliacao";
import { useTentarDeNovo } from "./rede";
import {
  type CamposCalculadora,
  calcular,
  camposIlegiveis,
  centavos,
  inteiroPositivo,
  lerDinheiro,
  lerInteiro,
  lerPercentagem,
  MOEDAS,
  moedaPadrao,
} from "./rentabilidade";
import { comPrefixo } from "./rota";

function nomeMoeda(codigo: string, lingua: string): string {
  try {
    return new Intl.DisplayNames(lingua, { type: "currency" }).of(codigo) ?? codigo;
  } catch {
    return codigo;
  }
}

type Tipo = "dinheiro" | "inteiro" | "percentagem";

/**
 * Um campo de número. Por baixo diz o que se leu quando o escrito não são só algarismos («1.500» → «1500,00 €»), ou que não se
 * percebeu (nesse caso os resultados ficam com «—»: nunca se calcula com um zero que ninguém escreveu).
 */
function Campo({
  rotulo,
  valor,
  aoMudar,
  tipo,
  testid,
  lingua,
  formatar,
}: {
  rotulo: string;
  valor: string;
  aoMudar: (v: string) => void;
  tipo: Tipo;
  testid: string;
  lingua: string;
  formatar: (centimos: number) => string;
}) {
  const { t } = useI18n();
  const id = useId();
  const lido =
    tipo === "dinheiro"
      ? lerDinheiro(valor, lingua)
      : tipo === "inteiro"
        ? lerInteiro(valor)
        : lerPercentagem(valor);
  const exemplo = tipo === "dinheiro" ? formatar(150_050) : tipo === "inteiro" ? "2000" : "80";
  const mostrar = lido !== null && !/^\s*\d*\s*$/.test(valor);
  return (
    <div className="campo">
      <label>
        {rotulo}
        <input
          value={valor}
          onChange={(e) => aoMudar(e.target.value)}
          inputMode={tipo === "dinheiro" ? "decimal" : "numeric"}
          aria-invalid={lido === null}
          aria-describedby={id}
          data-testid={testid}
        />
      </label>
      <small id={id} aria-live="polite">
        {lido === null ? (
          <span className="cor-erro" data-testid={`${testid}-erro`}>
            {t("web_calc_valor_invalido", { exemplo })}
          </span>
        ) : (
          mostrar && (
            <span className="suave" data-testid={`${testid}-lido`}>
              = {tipo === "dinheiro" ? formatar(lido) : tipo === "percentagem" ? `${lido} %` : lido}
            </span>
          )
        )}
      </small>
    </div>
  );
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
  const r = calcular(c, lingua);
  const ilegivel = camposIlegiveis(c, lingua).length > 0;
  const dinheiro = new Intl.NumberFormat(localeDe(lingua), { style: "currency", currency: moeda });
  const formatar = (centimos: number) => dinheiro.format(centimos / 100);

  const [precoBilhete, setPrecoBilhete] = useState("");
  const [vendidos, setVendidos] = useState("");
  const [entregue, setEntregue] = useState("");
  const rec = reconciliar(
    centavos(precoBilhete, lingua),
    inteiroPositivo(vendidos),
    centavos(entregue, lingua),
  );
  const recIlegivel =
    lerDinheiro(precoBilhete, lingua) === null ||
    lerInteiro(vendidos) === null ||
    lerDinheiro(entregue, lingua) === null;
  const campo = { lingua, formatar };
  const quantos = lerInteiro(c.nBilhetes) ?? 0;

  // o limite de números por pedido é do servidor (`MAX_NUMEROS`): sem o saber, não se oferece um pedido que o gerador podia recusar
  const [maximo, setMaximo] = useState(0);
  const [semMaximo, setSemMaximo] = useState(false);
  const [tentativa] = useTentarDeNovo(semMaximo);
  // biome-ignore lint/correctness/useExhaustiveDependencies: `tentativa` só serve para pedir de novo
  useEffect(() => {
    let ativo = true;
    api
      .publico()
      .then((p) => {
        if (!ativo) return;
        setMaximo(p.max_numeros);
        setSemMaximo(false);
      })
      .catch(() => ativo && setSemMaximo(true));
    return () => {
      ativo = false;
    };
  }, [tentativa]);
  const noPedido = Math.min(quantos, maximo);
  const numero = new Intl.NumberFormat(localeDe(lingua));
  const idDividir = useId();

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
          <Campo
            rotulo={t("web_calc_custo_premios")}
            valor={c.custoPremios}
            aoMudar={(v) => mudar("custoPremios", v)}
            tipo="dinheiro"
            testid="calc-custo-premios"
            {...campo}
          />
          <Campo
            rotulo={t("web_calc_outros_custos")}
            valor={c.outrosCustos}
            aoMudar={(v) => mudar("outrosCustos", v)}
            tipo="dinheiro"
            testid="calc-outros-custos"
            {...campo}
          />
        </div>
        <div className="linha">
          <Campo
            rotulo={t("web_calc_preco_bilhete")}
            valor={c.precoBilhete}
            aoMudar={(v) => mudar("precoBilhete", v)}
            tipo="dinheiro"
            testid="calc-preco-bilhete"
            {...campo}
          />
          <Campo
            rotulo={t("web_calc_n_bilhetes")}
            valor={c.nBilhetes}
            aoMudar={(v) => mudar("nBilhetes", v)}
            tipo="inteiro"
            testid="calc-n-bilhetes"
            {...campo}
          />
          <Campo
            rotulo={t("web_calc_percentagem")}
            valor={c.percentagem}
            aoMudar={(v) => mudar("percentagem", v)}
            tipo="percentagem"
            testid="calc-percentagem"
            {...campo}
          />
        </div>
        <div className="sorteados" data-testid="calc-resultados">
          <h2>{t("web_calc_resultados")}</h2>
          <dl>
            <div>
              <dt>{t("web_calc_receita_total")}</dt>
              <dd data-testid="calc-receita-total" data-valor={ilegivel ? "" : r.receitaTotal}>
                {ilegivel ? "—" : formatar(r.receitaTotal)}
              </dd>
            </div>
            <div>
              <dt>{t("web_calc_lucro_total")}</dt>
              <dd data-testid="calc-lucro-total" data-valor={ilegivel ? "" : r.lucroTotal}>
                {ilegivel ? "—" : formatar(r.lucroTotal)}
              </dd>
            </div>
            <div>
              <dt>{t("web_calc_equilibrio")}</dt>
              <dd data-testid="calc-equilibrio" data-valor={ilegivel ? "" : (r.equilibrio ?? "")}>
                {ilegivel ? "—" : (r.equilibrio ?? "—")}
              </dd>
            </div>
            <div>
              <dt>
                {t("web_calc_lucro_percentagem", {
                  pct: lerPercentagem(c.percentagem) === null ? "—" : r.percentagem,
                })}
              </dt>
              <dd data-testid="calc-lucro-percentagem" data-valor={ilegivel ? "" : r.lucroPercentagem}>
                {ilegivel ? "—" : formatar(r.lucroPercentagem)}
              </dd>
            </div>
          </dl>
          {!ilegivel && r.prejuizo && (
            <p role="alert" className="cor-aviso" data-testid="calc-aviso">
              {t("web_calc_aviso_prejuizo")}
            </p>
          )}
        </div>
        {/* a quantidade escrita segue para o gerador (`ate`, como em «Copiar ligação»): carrega-se a página, que é quando a ligação se lê */}
        {noPedido > 0 && (
          <p>
            <a
              className="botao"
              href={comPrefixo(`/criar?de=1&ate=${noPedido}`, lingua)}
              aria-describedby={quantos > maximo ? idDividir : undefined}
              data-testid="calc-criar"
            >
              {t("web_calc_criar", { n: noPedido })}
            </a>
          </p>
        )}
        {noPedido > 0 && quantos > maximo && (
          <p id={idDividir} className="cor-aviso" data-testid="calc-dividir">
            {t("web_calc_dividir", {
              max: numero.format(maximo),
              total: numero.format(quantos),
              pedidos: Math.ceil(quantos / maximo),
            })}
          </p>
        )}
        <p className="suave">{t("web_calc_como")}</p>
      </section>
      <section className="cartao calculadora" data-testid="reconciliar">
        <h2>
          <Icone nome="moeda" /> {t("web_reconciliar_titulo")}
        </h2>
        <p className="texto-longo">{t("web_reconciliar_intro")}</p>
        <div className="linha">
          <Campo
            rotulo={t("web_calc_preco_bilhete")}
            valor={precoBilhete}
            aoMudar={setPrecoBilhete}
            tipo="dinheiro"
            testid="reconciliar-preco-bilhete"
            {...campo}
          />
          <Campo
            rotulo={t("web_reconciliar_vendidos")}
            valor={vendidos}
            aoMudar={setVendidos}
            tipo="inteiro"
            testid="reconciliar-vendidos"
            {...campo}
          />
          <Campo
            rotulo={t("web_reconciliar_entregue")}
            valor={entregue}
            aoMudar={setEntregue}
            tipo="dinheiro"
            testid="reconciliar-entregue"
            {...campo}
          />
        </div>
        <div className="sorteados" data-testid="reconciliar-resultados">
          <dl>
            <div>
              <dt>{t("web_reconciliar_esperado")}</dt>
              <dd data-testid="reconciliar-esperado" data-valor={recIlegivel ? "" : rec.esperado}>
                {recIlegivel ? "—" : formatar(rec.esperado)}
              </dd>
            </div>
            <div>
              <dt>{t("web_reconciliar_diferenca")}</dt>
              <dd
                data-testid="reconciliar-diferenca"
                data-valor={recIlegivel ? "" : rec.diferenca}
                className={recIlegivel ? undefined : rec.diferenca === 0 ? "cor-ok" : "cor-aviso"}
              >
                {recIlegivel
                  ? "—"
                  : rec.diferenca === 0
                    ? t("web_reconciliar_certo")
                    : rec.diferenca < 0
                      ? t("web_reconciliar_falta", { valor: formatar(-rec.diferenca) })
                      : t("web_reconciliar_sobra", { valor: formatar(rec.diferenca) })}
              </dd>
            </div>
          </dl>
        </div>
        <p className="suave">{t("web_calc_como")}</p>
        <Back />
      </section>
    </div>
  );
}
