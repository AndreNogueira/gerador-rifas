import {
  type DragEvent,
  memo,
  type ReactElement,
  useCallback,
  useEffect,
  useLayoutEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import { useDialogos } from "./dialogos";
import { localeDe, useI18n } from "./i18n";
import { Icone } from "./icones";
import {
  CHAVE_MESAS,
  deTexto,
  faltamLugares,
  guardar,
  juntar,
  lerGuardado,
  lerNomes,
  lerNumero,
  levantarTodos,
  MAX_LUGARES,
  MAX_MESAS,
  MAX_PESSOAS,
  MAX_TITULO,
  type Mapa,
  mesaDe,
  mover,
  NOVO,
  type Pessoa,
  paraTexto,
  porMesa,
  sentar,
  tirar,
  vazio,
} from "./mesas";
import { Back } from "./paginas";
import { limparTexto } from "./quadro";

const MAX_DESFAZER = 50;
/** O que o arrasto leva: só o número da pessoa, num tipo próprio, para um nome não ir parar a outra janela. */
const ARRASTO = "application/x-rifas-pessoa";

interface Estado {
  m: Mapa;
  /** o que está guardado, tal e qual: serve para saber se outro separador o mudou */
  texto: string | null;
  ilegivel: boolean;
  porGuardar: boolean;
  anteriores: readonly Mapa[];
  /** a última mudança, para as letras de um título se desfazerem de uma vez */
  ultima: string;
}

function doTexto(texto: string | null | undefined): Estado {
  const base = { texto: texto ?? null, porGuardar: texto === undefined, anteriores: [], ultima: "" };
  try {
    return { ...base, m: texto ? deTexto(texto) : NOVO, ilegivel: false };
  } catch {
    return { ...base, m: NOVO, ilegivel: true };
  }
}

/** O mapa guardado neste browser: cada mudança parte do que lá está (outro separador pode tê-lo mudado) e grava-se logo. */
function useMapa() {
  const [estado, setEstado] = useState(() => doTexto(lerGuardado()));
  const atual = useRef(estado);
  const passarA = useCallback((e: Estado) => {
    atual.current = e;
    setEstado(e);
  }, []);
  const reler = useCallback((): Estado => {
    const a = atual.current;
    if (a.porGuardar) return a; // o que está nesta página é mais novo do que o guardado
    const texto = lerGuardado();
    return texto === undefined || texto === a.texto ? a : doTexto(texto);
  }, []);

  useEffect(() => {
    const aoMudar = (e: Event) => {
      if (e instanceof StorageEvent && e.key !== null && e.key !== CHAVE_MESAS) return;
      const novo = reler();
      if (novo !== atual.current) passarA(novo);
    };
    window.addEventListener("storage", aoMudar);
    window.addEventListener("pageshow", aoMudar); // voltar atrás no telemóvel repõe a página como estava
    return () => {
      window.removeEventListener("storage", aoMudar);
      window.removeEventListener("pageshow", aoMudar);
    };
  }, [reler, passarA]);

  const gravar = useCallback(
    (e: Estado, m: Mapa, mais: Partial<Estado>) => {
      const texto = paraTexto(m);
      const guardou = guardar(texto);
      passarA({ ...e, m, texto: guardou ? texto : e.texto, porGuardar: !guardou, ...mais });
    },
    [passarA],
  );

  /** Aplica `fazer` ao mapa e devolve o resultado. Mudanças seguidas com a mesma `chave` contam como uma só para o «Desfazer». */
  const mudar = useCallback(
    (fazer: (m: Mapa) => Mapa, chave = ""): Mapa => {
      const e = reler();
      const m = e.ilegivel ? e.m : fazer(e.m);
      if (m === e.m) passarA(e);
      else
        gravar(e, m, {
          anteriores:
            chave !== "" && chave === e.ultima ? e.anteriores : [...e.anteriores, e.m].slice(-MAX_DESFAZER),
          ultima: chave,
        });
      return m;
    },
    [reler, passarA, gravar],
  );

  const desfazer = useCallback(() => {
    const e = reler();
    const m = e.anteriores.at(-1);
    if (m) gravar(e, m, { anteriores: e.anteriores.slice(0, -1), ultima: "" });
    else passarA(e);
  }, [reler, gravar, passarA]);

  /** Não fica nada: nem guardado, nem para desfazer. */
  const apagarTudo = useCallback(() => {
    const apagou = guardar(null);
    passarA({ ...doTexto(null), porGuardar: !apagou });
  }, [passarA]);

  return { estado, mudar, desfazer, apagarTudo };
}

/** Um campo de número: só conta quando o que lá está é um número que serve; ao sair volta ao que vale. */
function Numero({
  rotulo,
  valor,
  max,
  aoMudar,
  testid,
}: {
  rotulo: string;
  valor: number;
  max: number;
  aoMudar: (n: number) => void;
  testid: string;
}) {
  const [texto, setTexto] = useState(String(valor));
  // biome-ignore lint/correctness/useExhaustiveDependencies: só quando o valor muda por fora («Desfazer», outro separador)
  useEffect(() => {
    if (lerNumero(texto, max) !== valor) setTexto(String(valor));
  }, [valor]);
  return (
    <label>
      {rotulo}
      <input
        type="number"
        inputMode="numeric"
        min={1}
        max={max}
        value={texto}
        onChange={(e) => {
          setTexto(e.target.value);
          const n = lerNumero(e.target.value, max);
          if (n !== null) aoMudar(n);
        }}
        onBlur={() => setTexto(String(valor))}
        aria-describedby="mesas-limites"
        autoComplete="off"
        data-testid={testid}
      />
    </label>
  );
}

const Linha = memo(function Linha({
  pessoa,
  mesa,
  opcoes,
  aoMover,
  aoTirar,
}: {
  pessoa: Pessoa;
  mesa: number;
  opcoes: ReactElement[];
  aoMover: (p: Pessoa, mesa: number) => void;
  aoTirar: (p: Pessoa) => void;
}) {
  const { t } = useI18n();
  const { id, nome } = pessoa;
  return (
    <li data-pessoa={id}>
      {/* biome-ignore lint/a11y/noStaticElementInteractions: o arrasto é um atalho do rato; com o teclado usa-se a lista ao lado */}
      <span
        className="nome"
        draggable
        onDragStart={(e) => {
          e.dataTransfer.setData(ARRASTO, String(id));
          e.dataTransfer.effectAllowed = "move";
        }}
      >
        {nome}
      </span>
      <select
        value={mesa}
        aria-label={t("web_mesas_mover", { nome })}
        onChange={(e) => aoMover(pessoa, Number(e.target.value))}
      >
        {opcoes}
      </select>
      <button
        type="button"
        className="texto"
        aria-label={t("web_mesas_tirar", { nome })}
        onClick={() => aoTirar(pessoa)}
      >
        <Icone nome="fechar" />
      </button>
    </li>
  );
});

/** Uma mesa (ou, com `mesa` 0, quem ainda não tem), onde se pode largar um nome arrastado. */
function Zona({
  mesa,
  titulo,
  conta,
  aviso,
  aoLargar,
  children,
}: {
  mesa: number;
  titulo: string;
  conta: string;
  aviso: string;
  aoLargar: (id: number, mesa: number) => void;
  children: ReactElement[];
}) {
  const [sobre, setSobre] = useState(false);
  const serve = (e: DragEvent) => e.dataTransfer.types.includes(ARRASTO);
  const classes = ["mesas-zona", mesa === 0 && "sem-mesa", aviso && "cheia", sobre && "sobre"];
  return (
    <section
      className={classes.filter(Boolean).join(" ")}
      aria-labelledby={`mesas-zona-${mesa}`}
      data-testid={`mesas-zona-${mesa}`}
      onDragOver={(e) => {
        if (!serve(e)) return;
        e.preventDefault();
        setSobre(true);
      }}
      onDragLeave={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget as Node | null)) setSobre(false);
      }}
      onDrop={(e) => {
        if (!serve(e)) return;
        e.preventDefault();
        setSobre(false);
        aoLargar(Number(e.dataTransfer.getData(ARRASTO)), mesa);
      }}
    >
      <h3 id={`mesas-zona-${mesa}`}>
        <span>{titulo}</span> <span className="conta">{conta}</span>
      </h3>
      {aviso && <p className="cor-aviso">{aviso}</p>}
      {/* translate="no": o tradutor do browser enviava os nomes a outro serviço */}
      <ul translate="no">{children}</ul>
    </section>
  );
}

/** O que sai no papel: o mapa, mesa a mesa, e a lista por ordem alfabética noutra página. No ecrã não se vê. */
function Impressao({ m }: { m: Mapa }) {
  const { t, lingua } = useI18n();
  const grupos = porMesa(m);
  const onde = (mesa: number) => (mesa ? t("web_mesas_mesa", { n: mesa }) : t("web_mesas_sem_mesa"));
  const alfabetica = [...m.pessoas].sort((a, b) => a.nome.localeCompare(b.nome, localeDe(lingua)));
  return (
    <div className="mesas-impressao" translate="no" data-testid="mesas-impressao">
      <h1>{m.titulo || t("web_mesas_titulo")}</h1>
      <div className="mapa">
        {[...grupos.keys()]
          .slice(1)
          .concat(grupos[0]?.length ? [0] : [])
          .map((mesa) => (
            <section key={mesa}>
              <h2>{onde(mesa)}</h2>
              <ul>
                {grupos[mesa]?.map((p) => (
                  <li key={p.id}>{p.nome}</li>
                ))}
              </ul>
            </section>
          ))}
      </div>
      <div className="lista">
        <h2>{t("web_mesas_lista")}</h2>
        <ul>
          {alfabetica.map((p) => (
            <li key={p.id}>
              <span>{p.nome}</span> <strong>{onde(mesaDe(m, p))}</strong>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}

/**
 * O mapa de mesas (`/mapa-de-mesas`, #518): cola-se a lista de pessoas, diz-se quantas mesas e lugares há, arruma-se cada um (arrastando o nome
 * ou, com o teclado e no telemóvel, na lista ao lado) e imprime-se o mapa e a lista. Nada vai ao servidor: os nomes ficam neste browser.
 */
export function Mesas() {
  const { t, lingua } = useI18n();
  const { confirmar } = useDialogos();
  const { estado, mudar, desfazer, apagarTudo } = useMapa();
  const { m, ilegivel, porGuardar, anteriores } = estado;
  const [colados, setColados] = useState("");
  const [anuncio, setAnuncio] = useState("");
  const [fora, setFora] = useState(0);
  const caixa = useRef<HTMLTextAreaElement>(null);
  const quadro = useRef<HTMLDivElement>(null);
  /** a pessoa cuja lista de mesas volta a ter o foco depois de mudar de sítio */
  const focar = useRef<number | null>(null);

  useLayoutEffect(() => {
    const id = focar.current;
    if (id === null) return;
    focar.current = null;
    const alvo = quadro.current?.querySelector<HTMLElement>(`[data-pessoa="${id}"] select`);
    (alvo ?? caixa.current)?.focus();
  });

  const numero = (n: number) => n.toLocaleString(localeDe(lingua));
  const onde = useCallback(
    (mesa: number) => (mesa ? t("web_mesas_mesa", { n: mesa }) : t("web_mesas_sem_mesa")),
    [t],
  );
  // as mesmas opções em todas as linhas: só se refazem quando muda o número de mesas ou a língua
  const opcoes = useMemo(
    () =>
      Array.from({ length: m.mesas + 1 }, (_, i) => (
        // biome-ignore lint/suspicious/noArrayIndexKey: o índice é o número da mesa
        <option key={i} value={i}>
          {onde(i)}
        </option>
      )),
    [m.mesas, onde],
  );
  const grupos = porMesa(m);
  const semMesa = grupos[0]?.length ?? 0;
  const faltam = faltamLugares(m);
  const aMais = (mesa: number, n: number) =>
    mesa && n > m.lugares ? t("web_mesas_cheia", { m: mesa, n: n - m.lugares }) : "";

  const passar = useCallback(
    (id: number, mesa: number) => {
      const novo = mudar((x) => mover(x, id, mesa));
      const p = novo.pessoas.find((x) => x.id === id);
      if (!p) return;
      const cheia = mesa ? (porMesa(novo)[mesa]?.length ?? 0) : 0;
      const movido = t("web_mesas_movido", { nome: p.nome, destino: onde(mesa) });
      setAnuncio(
        cheia > novo.lugares
          ? `${movido} ${t("web_mesas_cheia", { m: mesa, n: cheia - novo.lugares })}`
          : movido,
      );
    },
    [mudar, onde, t],
  );
  const aoMover = useCallback(
    (p: Pessoa, mesa: number) => {
      focar.current = p.id; // a linha muda de mesa: o foco vai atrás dela
      passar(p.id, mesa);
    },
    [passar],
  );
  const aoTirar = useCallback(
    (p: Pessoa) => {
      // o foco passa para a pessoa seguinte (ou a anterior) que se vê
      const linhas = [...(quadro.current?.querySelectorAll<HTMLElement>("[data-pessoa]") ?? [])];
      const i = linhas.findIndex((l) => l.dataset.pessoa === String(p.id));
      focar.current = Number((linhas[i + 1] ?? linhas[i - 1])?.dataset.pessoa ?? 0);
      mudar((x) => tirar(x, p.id));
      setFora(0);
      setAnuncio(t("web_mesas_tirado", { nome: p.nome }));
    },
    [mudar, t],
  );

  const nomes = lerNomes(colados);
  const adicionar = () => {
    if (!nomes.length) return caixa.current?.focus();
    let sobraram = 0;
    const novo = mudar((x) => {
      const r = juntar(x, nomes);
      sobraram = r.fora;
      return r.mapa;
    });
    setFora(sobraram);
    setColados("");
    setAnuncio(t("web_mesas_pessoas_n", { n: numero(novo.pessoas.length) }));
    caixa.current?.focus();
  };

  const apagar = async () => {
    if (!(await confirmar(t("web_mesas_apagar_confirmar"), t("web_quadro_apagar")))) return;
    apagarTudo();
    setColados("");
    setFora(0);
    setAnuncio("");
  };
  const apagarBotao = (
    <button type="button" className="secundario" onClick={() => void apagar()} data-testid="mesas-apagar">
      <Icone nome="lixo" />
      {t("web_quadro_apagar")}
    </button>
  );

  return (
    <div className="pagina mesas">
      <article className="cartao texto-pagina">
        <h1>{t("web_mesas_h1")}</h1>
        <p>{t("web_mesas_intro")}</p>
        <p data-testid="mesas-privado">{t("web_mesas_privado")}</p>
        <p>
          <Back />
        </p>
      </article>

      {ilegivel ? (
        <section className="cartao texto-pagina" role="alert" data-testid="mesas-ilegivel">
          <p className="cor-aviso">{t("web_mesas_ilegivel")}</p>
          <div className="mesas-acoes">{apagarBotao}</div>
        </section>
      ) : (
        <>
          <section className="cartao texto-pagina">
            <h2>{t("web_mesas_pessoas_titulo")}</h2>
            {porGuardar && (
              <p role="alert" className="cor-aviso" data-testid="mesas-por-guardar">
                {t("web_mesas_por_guardar")}
              </p>
            )}
            <label>
              {t("web_mesas_evento")}
              <input
                value={m.titulo}
                onChange={(e) => {
                  const titulo = limparTexto(e.target.value, MAX_TITULO);
                  mudar((x) => ({ ...x, titulo }), "titulo");
                }}
                maxLength={MAX_TITULO}
                autoComplete="off"
                data-testid="mesas-titulo"
              />
            </label>
            <label>
              {t("web_mesas_nomes")}
              {/* sem corretor nem preenchimento automático: há browsers que enviam ou guardam o que se escreve */}
              <textarea
                ref={caixa}
                value={colados}
                onChange={(e) => setColados(e.target.value)}
                rows={6}
                autoComplete="off"
                autoCorrect="off"
                spellCheck={false}
                translate="no"
                data-testid="mesas-nomes"
              />
            </label>
            <div className="mesas-acoes">
              <button
                type="button"
                onClick={adicionar}
                aria-disabled={!nomes.length}
                data-testid="mesas-juntar"
              >
                {t("web_mesas_juntar")}
              </button>
            </div>
            {fora > 0 && (
              <p role="alert" className="cor-aviso" data-testid="mesas-fora">
                {t("web_mesas_fora", { max: numero(MAX_PESSOAS), n: numero(fora) })}
              </p>
            )}
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_mesas_mesas_titulo")}</h2>
            <div className="mesas-numeros">
              <Numero
                rotulo={t("web_mesas_quantas")}
                valor={m.mesas}
                max={MAX_MESAS}
                aoMudar={(mesas) => mudar((x) => (x.mesas === mesas ? x : { ...x, mesas }), "mesas")}
                testid="mesas-quantas"
              />
              <Numero
                rotulo={t("web_mesas_lugares")}
                valor={m.lugares}
                max={MAX_LUGARES}
                aoMudar={(lugares) =>
                  mudar((x) => (x.lugares === lugares ? x : { ...x, lugares }), "lugares")
                }
                testid="mesas-lugares"
              />
            </div>
            <p className="suave" id="mesas-limites">
              {t("web_mesas_limites", { mesas: MAX_MESAS, lugares: MAX_LUGARES })}
            </p>
            <p data-testid="mesas-resumo">
              {t("web_mesas_resumo", {
                n: numero(m.pessoas.length),
                lugares: numero(m.mesas * m.lugares),
                sem: numero(semMesa),
              })}
            </p>
            {faltam > 0 && (
              <p role="alert" className="cor-aviso" data-testid="mesas-faltam">
                {t("web_mesas_faltam", { n: numero(faltam) })}
              </p>
            )}
            <div className="mesas-acoes">
              <button
                type="button"
                onClick={() => {
                  const novo = mudar(sentar);
                  setAnuncio(t("web_mesas_sentados", { n: numero(porMesa(novo)[0]?.length ?? 0) }));
                }}
                aria-disabled={sentar(m) === m}
                aria-describedby="mesas-sentar-dica"
                data-testid="mesas-sentar"
              >
                {t("web_mesas_sentar")}
              </button>
              <button
                type="button"
                className="secundario"
                onClick={() => mudar(levantarTodos)}
                aria-disabled={levantarTodos(m) === m}
                data-testid="mesas-levantar"
              >
                {t("web_mesas_levantar")}
              </button>
              <button
                type="button"
                className="texto"
                onClick={desfazer}
                aria-disabled={!anteriores.length}
                data-testid="mesas-desfazer"
              >
                {t("web_editor_desfazer")}
              </button>
            </div>
            <p className="suave" id="mesas-sentar-dica">
              {t("web_mesas_sentar_dica")}
            </p>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_mesas_titulo")}</h2>
            <p>{t("web_mesas_arrastar")}</p>
            <div className="mesas-zonas" ref={quadro} data-testid="mesas-zonas">
              {grupos.map((grupo, mesa) =>
                // «Sem mesa» só aparece com alguém (ou quando já há pessoas, para se poder largar lá um nome)
                mesa === 0 && !m.pessoas.length ? null : (
                  <Zona
                    // biome-ignore lint/suspicious/noArrayIndexKey: o índice é o número da mesa
                    key={mesa}
                    mesa={mesa}
                    titulo={onde(mesa)}
                    conta={mesa ? `${grupo.length}/${m.lugares}` : String(grupo.length)}
                    aviso={aMais(mesa, grupo.length)}
                    aoLargar={passar}
                  >
                    {grupo.map((p) => (
                      <Linha
                        key={p.id}
                        pessoa={p}
                        mesa={mesa}
                        opcoes={opcoes}
                        aoMover={aoMover}
                        aoTirar={aoTirar}
                      />
                    ))}
                  </Zona>
                ),
              )}
            </div>
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_mesas_imprimir_titulo")}</h2>
            <p>{t("web_mesas_imprimir_dica")}</p>
            <div className="mesas-acoes">
              <button
                type="button"
                onClick={() => m.pessoas.length && window.print()}
                aria-disabled={!m.pessoas.length}
                data-testid="mesas-imprimir"
              >
                {t("web_mesas_imprimir")}
              </button>
              {!vazio(m) && apagarBotao}
            </div>
          </section>
          <Impressao m={m} />
        </>
      )}
      <p className="so-leitores" role="status" data-testid="mesas-anuncio">
        {anuncio}
      </p>
    </div>
  );
}
