import { useState } from "react";
import { codigoDoDrand } from "./drand";
import { localeDe, useI18n } from "./i18n";
import { impressao, type ProvaDaLista } from "./listaSorteio";
import { Prova } from "./PainelLista";
import { lerPasso } from "./passo";
import { comPrefixo } from "./rota";
import {
  contados,
  lerExcluir,
  MAX_NUMEROS,
  MAX_QUANTOS,
  MAX_SEMENTE,
  sortear,
  sortearPremios,
} from "./sorteador";
import { type Inicial, lerEndereco, numeroDe, pesquisaDoSorteio } from "./sorteioLigacao";

/** O que vem no endereço, sem a língua. */
function pedido(): URLSearchParams {
  const p = new URLSearchParams(window.location.search);
  p.delete("lingua");
  return p;
}

interface SorteioFeito {
  numeros: number[];
  prova: ProvaDaLista | null;
  pesquisa: string;
}

/** O sorteio que vem pronto no endereço; null se falta, sobra ou não serve alguma coisa: ou se repete exatamente o que lá está ou não se mostra nada. */
function sorteioFeito(i: Inicial): SorteioFeito | null {
  const [de, ate, n] = [numeroDe(i.de ?? ""), numeroDe(i.ate ?? ""), numeroDe(i.n ?? "")];
  const [excluir, passo] = [lerExcluir(i.x ?? ""), lerPasso(i.passo ?? "1")];
  if (i.estragada || i.pedida || excluir === null || passo === null) return null;
  const entram = i.lista ?? contados(de, ate, passo);
  const numeros = i.premios
    ? sortearPremios(de, ate, i.premios, excluir, entram)
    : sortear(de, ate, n, i.s ?? "", excluir, entram);
  if (!numeros) return null;
  const prova = i.lista ? { quantos: i.lista.length, impressao: impressao(i.lista) } : null;
  const sementes = i.premios ?? [i.s ?? ""];
  const pesquisa = pesquisaDoSorteio(de, ate, excluir, sementes, i.premios ? undefined : n, prova, passo);
  return pesquisa === `?${pedido()}` ? { numeros, prova, pesquisa } : null;
}

function Sorteados({ numeros }: { numeros: number[] }) {
  const { t } = useI18n();
  return (
    <div className="sorteio-numeros" data-testid="incorporado-resultado">
      <h2>{t("web_sorteio_resultado")}</h2>
      <ol>
        {numeros.map((n, i) => (
          // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
          <li key={i}>{n}</li>
        ))}
      </ol>
    </div>
  );
}

/** A página do sorteio, noutro separador: a única saída daqui, porque nenhuma outra página nossa abre dentro de outro site. */
function Conferir({ ligacao }: { ligacao: string }) {
  const { t, lingua } = useI18n();
  return (
    <p>
      <a
        href={comPrefixo(`/sorteio${ligacao}`, lingua)}
        target="_blank"
        rel="noopener noreferrer"
        data-testid="incorporado-conferir"
      >
        {t("web_site_conferir")}
      </a>
    </p>
  );
}

/** Um sorteio já feito, só para ver: os dados não se mudam, para ninguém tirar dali outro resultado como se fosse o da rifa. */
function Feito({ inicial }: { inicial: Inicial }) {
  const { t } = useI18n();
  const [feito] = useState(() => sorteioFeito(inicial));
  if (!feito)
    return (
      <p role="alert" className="cor-aviso" data-testid="incorporado-erro">
        {t("web_sorteio_lista_ligacao")}
      </p>
    );
  const dados: [string, string][] = [
    [t("de"), inicial.de ?? ""],
    [t("ate"), inicial.ate ?? ""],
  ];
  if (!inicial.lista && inicial.passo && inicial.passo !== "1") dados.push([t("web_passo"), inicial.passo]);
  if (inicial.x) dados.push([t("web_saltar"), inicial.x]);
  if (inicial.premios)
    inicial.premios.forEach((s, i) => {
      dados.push([t("web_sorteio_premio_semente", { n: i + 1 }), s]);
    });
  else dados.push([t("web_sorteio_semente"), inicial.s ?? ""]);
  return (
    <>
      <div className="sorteados">
        <Sorteados numeros={feito.numeros} />
        {feito.prova && <Prova prova={feito.prova} testid="incorporado-prova" />}
      </div>
      <dl data-testid="incorporado-dados">
        {dados.map(([nome, valor]) => (
          <div key={nome}>
            <dt>{nome}</dt>
            <dd>{valor}</dd>
          </div>
        ))}
      </dl>
      <Conferir ligacao={feito.pesquisa + window.location.hash} />
    </>
  );
}

/** Um sorteador por preencher, para quem visita o site; não se guarda nada, nem no endereço. */
function PorFazer({ inicial }: { inicial: Inicial }) {
  const { t, lingua } = useI18n();
  const [c, setC] = useState({
    de: inicial.de ?? "1",
    ate: inicial.ate ?? "100",
    n: inicial.n ?? "1",
    x: inicial.x ?? "",
    s: "",
  });
  const [erro, setErro] = useState("");
  const [saiu, setSaiu] = useState<{ numeros: number[]; ligacao: string; vez: number } | null>(null);

  const mudar = (k: keyof typeof c, v: string) => {
    setErro("");
    setSaiu(null);
    setC((antes) => ({ ...antes, [k]: v }));
  };
  const usarDrand = async () => {
    try {
      mudar("s", await codigoDoDrand());
    } catch {
      setErro(t("web_sorteio_drand_erro"));
    }
  };
  const executar = () => {
    setErro("");
    setSaiu(null);
    const excluir = lerExcluir(c.x);
    if (excluir === null) return setErro(t("err_saltar"));
    if (!c.s.trim()) return setErro(t("web_sorteio_erro_semente", { max: MAX_SEMENTE }));
    const [de, ate, n] = [numeroDe(c.de), numeroDe(c.ate), numeroDe(c.n)];
    const numeros = sortear(de, ate, n, c.s, excluir);
    if (!numeros)
      return setErro(
        t("web_sorteio_erro_numeros", {
          max: MAX_NUMEROS.toLocaleString(localeDe(lingua)),
          quantos: MAX_QUANTOS,
        }),
      );
    setSaiu({
      numeros,
      ligacao: pesquisaDoSorteio(de, ate, excluir, [c.s], n),
      vez: (saiu?.vez ?? 0) + 1,
    });
  };
  const campo = (k: "de" | "ate" | "n" | "x", rotulo: string) => (
    <label>
      {rotulo}
      <input
        value={c[k]}
        onChange={(e) => mudar(k, e.target.value)}
        inputMode={k === "x" ? undefined : "numeric"}
        placeholder={k === "x" ? "13, 100-110" : undefined}
        autoComplete="off"
        data-testid={`incorporado-${k}`}
      />
    </label>
  );

  return (
    <>
      <div className="linha">
        {campo("de", t("de"))}
        {campo("ate", t("ate"))}
        {campo("n", t("web_sorteio_quantos"))}
      </div>
      {campo("x", t("web_saltar"))}
      <label>
        {t("web_sorteio_semente")}
        <input
          value={c.s}
          onChange={(e) => mudar("s", e.target.value)}
          maxLength={MAX_SEMENTE}
          autoComplete="off"
          data-testid="incorporado-semente"
        />
      </label>
      <p className="suave dica" id="dica-drand">
        {t("web_sorteio_drand_aviso")}
      </p>
      <div className="botoes">
        <button
          type="button"
          className="secundario"
          onClick={() => void usarDrand()}
          aria-describedby="dica-drand"
          data-testid="incorporado-drand"
        >
          {t("web_sorteio_drand")}
        </button>
        <button type="button" onClick={executar} data-testid="incorporado-sortear">
          {t("web_sorteio_sortear")}
        </button>
      </div>
      {erro && (
        <p role="alert" className="cor-aviso" data-testid="incorporado-erro">
          {erro}
        </p>
      )}
      <div className={saiu ? "sorteados" : undefined}>
        <div role="status">{saiu && <Sorteados key={saiu.vez} numeros={saiu.numeros} />}</div>
      </div>
      {saiu && <Conferir ligacao={saiu.ligacao} />}
    </>
  );
}

/**
 * O sorteio reduzido que se põe noutros sites (#512, `/sorteio-incorporado`): o único endereço nosso que outro site pode mostrar. Por isso não tem
 * ligações para dentro do site, não usa cookies nem guarda nada no aparelho, e monta-se sozinho, sem o resto da app (`main.tsx`).
 */
export function SorteioIncorporado() {
  const { t, lingua } = useI18n();
  const [inicial] = useState(() => lerEndereco(window.location.search, window.location.hash));
  // um código, uma lista ou um passo só vêm num sorteio já feito: com eles, ou se mostra esse sorteio inteiro ou se diz que não serve
  const [pronto] = useState(() => inicial.estragada || ["s", "p", "l", "ps"].some((k) => pedido().has(k)));
  return (
    <main className="pagina incorporado">
      <section className="cartao sorteio">
        <h1>{t("web_sorteio")}</h1>
        {pronto ? <Feito inicial={inicial} /> : <PorFazer inicial={inicial} />}
        <p className="suave">
          <a href={comPrefixo("/", lingua)} target="_blank" rel="noopener noreferrer">
            {t("app_nome")}
          </a>
        </p>
      </section>
    </main>
  );
}
