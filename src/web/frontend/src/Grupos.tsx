import { type ReactNode, useMemo, useState } from "react";
import { useDialogos } from "./dialogos";
import {
  amigoSecreto,
  equipas,
  fragmentoDoAmigo,
  type Impossivel,
  lerFragmentoDoAmigo,
  MAX_AMIGO,
  MIN_AMIGO,
  MIN_EQUIPAS,
  pares,
  regra,
} from "./grupos";
import { localeDe, useI18n } from "./i18n";
import { apurarNomes, lerNomes, MAX_NOMES } from "./nomesSorteio";
import { Back } from "./paginas";
import { SorteioTexto } from "./SorteioTexto";

type Modo = "equipas" | "pares" | "amigo";
interface Regra {
  a: string;
  b: string;
  ambos: boolean;
}
type Resultado = { grupos: string[][] } | { nomes: string[]; calha: number[] };

/** O que vê quem abre a sua ligação do amigo secreto: quem lhe calhou, só a pedido. */
export function AmigoSecreto({ aoOrganizar }: { aoOrganizar: () => void }) {
  const { t } = useI18n();
  const [par] = useState(() => lerFragmentoDoAmigo(window.location.hash));
  const [ver, setVer] = useState(false);
  return (
    <div className="pagina">
      <section className="cartao sorteio grupos">
        <h1>{t("web_grupos_amigo")}</h1>
        {par ? (
          <>
            <p data-testid="amigo-para" translate="no">
              {t("web_grupos_para", { nome: par.quem })}
            </p>
            <div className="botoes">
              <button type="button" onClick={() => setVer(!ver)} data-testid="amigo-ver">
                {t(ver ? "web_grupos_esconder" : "web_grupos_ver")}
              </button>
            </div>
            <div role="status" data-testid="amigo-resultado">
              {ver && (
                <div className="sorteio-numeros">
                  <p>{t("web_grupos_calhou")}</p>
                  <p className="amigo-calhou" translate="no">
                    {par.aQuem}
                  </p>
                </div>
              )}
            </div>
          </>
        ) : (
          <p role="alert" className="cor-aviso" data-testid="amigo-estragada">
            {t("web_grupos_estragada")}
          </p>
        )}
        <button type="button" className="texto" onClick={aoOrganizar} data-testid="amigo-organizar">
          {t("web_grupos_novo")}
        </button>
        <Back />
      </section>
    </div>
  );
}

/**
 * Equipas, pares e amigo secreto (#519). Os nomes e os resultados vivem só na memória desta página: nada vai ao servidor, nada se guarda e o
 * endereço não os leva. No amigo secreto o ecrã nunca mostra quem calhou a quem: cada pessoa recebe a sua ligação, com o par no fragmento.
 */
export function Grupos({ escolha }: { escolha: ReactNode }) {
  const { t, lingua } = useI18n();
  const { aviso } = useDialogos();
  const [texto, setTexto] = useState("");
  const [modo, setModo] = useState<Modo>("equipas");
  const [quantas, setQuantas] = useState("2");
  const [regras, setRegras] = useState<Regra[]>([]);
  const [quem, setQuem] = useState("");
  const [nao, setNao] = useState("");
  const [ambos, setAmbos] = useState(true);
  const [resultado, setResultado] = useState<Resultado | null>(null);
  const [erro, setErro] = useState("");

  const apurados = useMemo(() => apurarNomes(lerNomes(texto)), [texto]);
  const { nomes } = apurados;
  const numero = (n: number) => n.toLocaleString(localeDe(lingua));
  // uma regra com um nome que já não está na lista não conta nem se mostra
  const presentes = new Set(nomes);
  const validas = regras.filter((r) => presentes.has(r.a) && presentes.has(r.b));

  /** Os dados mudaram: o resultado já não lhes corresponde. */
  const limpar = () => {
    setErro("");
    setResultado(null);
  };
  const porque = ({ tipo, quem, podem }: Impossivel) => {
    const lista = (p: number[]) => p.map((i) => nomes[i]).join(", ");
    if (tipo === "dar") return t("web_grupos_sem_dar", { nome: lista(quem) });
    if (tipo === "receber") return t("web_grupos_sem_receber", { nome: lista(quem) });
    return t("web_grupos_sem_grupo", {
      quem: lista(quem),
      a: numero(quem.length),
      podem: lista(podem),
      b: numero(podem.length),
    });
  };
  const sortear = () => {
    limpar();
    const minimo = modo === "amigo" ? MIN_AMIGO : MIN_EQUIPAS;
    if (nomes.length < minimo) return setErro(t("web_grupos_poucos", { n: minimo }));
    const maximo = modo === "amigo" ? MAX_AMIGO : MAX_NOMES;
    if (nomes.length > maximo)
      return setErro(
        modo === "amigo"
          ? t("web_grupos_muitos", { max: numero(maximo) })
          : t("web_nomes_erro", { max: numero(maximo), quantos: 100 }),
      );
    if (modo !== "amigo") {
      const grupos = modo === "pares" ? pares(nomes) : equipas(nomes, Number(quantas));
      return grupos
        ? setResultado({ grupos })
        : setErro(t("web_grupos_erro_equipas", { max: numero(nomes.length) }));
    }
    const posicao = new Map(nomes.map((n, i) => [n, i]));
    const proibidos = new Set<string>();
    for (const { a, b, ambos } of validas) {
      const [i, j] = [posicao.get(a) as number, posicao.get(b) as number];
      proibidos.add(regra(i, j));
      if (ambos) proibidos.add(regra(j, i));
    }
    const calha = amigoSecreto(nomes.length, proibidos);
    if (Array.isArray(calha)) return setResultado({ nomes, calha });
    if (calha) setErro(porque(calha));
  };

  const textoDaRegra = (r: Regra) =>
    t(r.ambos ? "web_grupos_regra_ambos" : "web_grupos_regra", { a: r.a, b: r.b });
  const juntar = () => {
    limpar();
    setRegras([...regras.filter((r) => !(r.a === quem && r.b === nao)), { a: quem, b: nao, ambos }]);
    setQuem("");
    setNao("");
  };

  const titulo = (i: number) => t(modo === "pares" ? "web_grupos_par" : "web_grupos_equipa", { n: i + 1 });
  const copiar = async (conteudo: string, feito: string) => {
    try {
      await navigator.clipboard.writeText(conteudo);
      aviso(feito, "aviso");
    } catch {
      aviso(conteudo, "aviso");
    }
  };
  const ligacao = (de: string, a: string) =>
    `${window.location.origin}${window.location.pathname}?amigo${fragmentoDoAmigo(de, a)}`;
  const partilhar = async (de: string, a: string) => {
    try {
      await navigator.share({ text: t("web_grupos_mensagem", { nome: de }), url: ligacao(de, a) });
    } catch {
      /* a pessoa fechou a janela de partilha */
    }
  };

  const escolhaDeNome = (rotulo: string, valor: string, mudar: (v: string) => void, testid: string) => (
    <label>
      {rotulo}
      <select
        value={presentes.has(valor) ? valor : ""}
        onChange={(e) => mudar(e.target.value)}
        data-testid={testid}
      >
        <option value="">—</option>
        {nomes.map((n) => (
          <option key={n} value={n}>
            {n}
          </option>
        ))}
      </select>
    </label>
  );

  return (
    <div className="pagina">
      <section className="cartao sorteio grupos">
        <h1>{t("web_grupos_opcao")}</h1>
        <p className="texto-longo">{t("web_grupos_acaso")}</p>
        {escolha}
        <p className="suave dica" id="dica-grupos">
          {t("web_nomes_dica")}
        </p>
        <label>
          {t("web_nomes_lista")}
          {/* sem corretor nem tradução automática, que enviariam os nomes para fora */}
          <textarea
            rows={8}
            value={texto}
            onChange={(e) => {
              limpar();
              setTexto(e.target.value);
            }}
            autoComplete="off"
            autoCorrect="off"
            spellCheck={false}
            translate="no"
            aria-describedby="dica-grupos"
            data-testid="grupos-lista"
          />
        </label>
        <div role="status" className="lista-resumo nomes-resumo" data-testid="grupos-resumo">
          {nomes.length > 0 && (
            <p>
              <strong>{t("web_nomes_entram", { n: numero(nomes.length) })}</strong>
            </p>
          )}
          {apurados.repetidos > 0 && (
            <p className="cor-aviso" data-testid="grupos-repetidos">
              {t("web_grupos_repetidos", {
                n: numero(apurados.repetidos),
                exemplos: apurados.exemplos.join(", "),
              })}
            </p>
          )}
        </div>
        <fieldset>
          <legend>{t("web_grupos_modo")}</legend>
          {(["equipas", "pares", "amigo"] as const).map((m) => (
            <label className="opcao" key={m}>
              <input
                type="radio"
                name="modo-de-grupos"
                checked={modo === m}
                onChange={() => {
                  limpar();
                  setModo(m);
                }}
                data-testid={`grupos-${m}`}
              />
              {t(`web_grupos_${m}`)}
            </label>
          ))}
        </fieldset>
        {modo === "equipas" && (
          <label>
            {t("web_grupos_quantas")}
            <input
              value={quantas}
              onChange={(e) => {
                limpar();
                setQuantas(e.target.value);
              }}
              inputMode="numeric"
              data-testid="grupos-quantas"
            />
          </label>
        )}
        {modo === "pares" && <p className="suave dica">{t("web_grupos_impar")}</p>}
        {modo === "amigo" && (
          <fieldset className="grupos-regras" translate="no">
            <legend>{t("web_grupos_regras")}</legend>
            {escolhaDeNome(t("web_grupos_quem"), quem, setQuem, "regra-quem")}
            {escolhaDeNome(t("web_grupos_nao"), nao, setNao, "regra-nao")}
            <label className="opcao">
              <input
                type="checkbox"
                checked={ambos}
                onChange={(e) => setAmbos(e.target.checked)}
                data-testid="regra-ambos"
              />
              {t("web_grupos_ambos")}
            </label>
            <div className="botoes">
              <button
                type="button"
                className="secundario"
                onClick={juntar}
                disabled={!presentes.has(quem) || !presentes.has(nao) || quem === nao}
                data-testid="regra-juntar"
              >
                {t("web_grupos_juntar_regra")}
              </button>
            </div>
            <ul data-testid="regras">
              {validas.map((r) => (
                <li key={`${r.a}\n${r.b}`}>
                  <span>{textoDaRegra(r)}</span>
                  <button
                    type="button"
                    className="texto"
                    aria-label={t("web_grupos_tirar_regra", { regra: textoDaRegra(r) })}
                    onClick={() => {
                      limpar();
                      setRegras(regras.filter((x) => x !== r));
                    }}
                  >
                    ✕
                  </button>
                </li>
              ))}
            </ul>
          </fieldset>
        )}
        <div className="botoes">
          <button type="button" onClick={sortear} data-testid="grupos-sortear">
            {t("web_sorteio_sortear")}
          </button>
        </div>
        {erro && (
          <p role="alert" className="cor-aviso" data-testid="grupos-erro">
            {erro}
          </p>
        )}
        {/* a região viva está sempre na página: só assim os leitores de ecrã anunciam o que entra nela */}
        <div role="status" data-testid="grupos-anuncio">
          {resultado && "calha" in resultado && <p>{t("web_grupos_enviar")}</p>}
          {resultado && "grupos" in resultado && (
            <ol className="grupos-saida" data-testid="grupos-saida" translate="no">
              {resultado.grupos.map((g, i) => (
                // biome-ignore lint/suspicious/noArrayIndexKey: o número da equipa é o que a identifica
                <li key={i}>
                  <h2>{titulo(i)}</h2>
                  <ul>
                    {g.map((n) => (
                      <li key={n}>{n}</li>
                    ))}
                  </ul>
                </li>
              ))}
            </ol>
          )}
        </div>
        {resultado && "grupos" in resultado && (
          <div className="botoes">
            <button
              type="button"
              className="secundario"
              onClick={() =>
                void copiar(
                  resultado.grupos.map((g, i) => `${titulo(i)}: ${g.join(", ")}`).join("\n"),
                  t("web_grupos_copiado"),
                )
              }
              data-testid="grupos-copiar"
            >
              {t("web_grupos_copiar")}
            </button>
          </div>
        )}
        {resultado && "calha" in resultado && (
          <>
            <p className="cor-aviso" data-testid="amigo-perde">
              {t("web_grupos_perde")}
            </p>
            <ul className="amigo-lista" data-testid="amigo-lista">
              {resultado.nomes.map((nome, i) => {
                const aQuem = resultado.nomes[resultado.calha[i] as number] as string;
                return (
                  <li key={nome}>
                    <span translate="no">{nome}</span>
                    {typeof navigator.share === "function" && (
                      <button
                        type="button"
                        className="secundario"
                        aria-label={`${t("web_partilhar")}: ${nome}`}
                        onClick={() => void partilhar(nome, aQuem)}
                      >
                        {t("web_partilhar")}
                      </button>
                    )}
                    <button
                      type="button"
                      className="secundario"
                      aria-label={`${t("web_copiar_ligacao")}: ${nome}`}
                      onClick={() => void copiar(ligacao(nome, aQuem), t("web_grupos_ligacao", { nome }))}
                      data-testid="amigo-copiar"
                    >
                      {t("web_copiar_ligacao")}
                    </button>
                  </li>
                );
              })}
            </ul>
          </>
        )}
        <Back />
      </section>
      <SorteioTexto />
    </div>
  );
}
