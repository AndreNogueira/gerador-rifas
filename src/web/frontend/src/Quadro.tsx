import {
  type KeyboardEvent,
  type MouseEvent,
  memo,
  useCallback,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import { guardarBlob, nomeSeguro, useUmPedidoPorBotao } from "./descarga";
import { useDialogos } from "./dialogos";
import { localeDe, useI18n } from "./i18n";
import { Icone } from "./icones";
import { ligacaoPorSortear } from "./listaSorteio";
import { Back } from "./paginas";
import {
  comIntervalo,
  comNumero,
  type Quadro as Dados,
  deTexto,
  limparTexto,
  MAX_FICHEIRO_MB,
  MAX_NOME,
  MAX_QUADRO,
  MAX_TITULO,
  numerosOcupados,
  paraCsv,
  paraTexto,
  todosOsNumeros,
  vazio,
} from "./quadro";
import { fazerImagens } from "./quadroImagem";
import { Ligacao } from "./rota";
import { lerIntervaloEscrito, useQuadro } from "./useQuadro";

type Filtro = "todos" | "livres" | "ocupados";
const MAX_EXEMPLOS = 5;

const semAcentos = (s: string) => s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();

/** Os números que o filtro e a procura (o princípio de um número ou parte de um nome) deixam ver. */
function filtrar(q: Dados, filtro: Filtro, procura: string): number[] {
  const p = semAcentos(procura.trim());
  return todosOsNumeros(q).filter((n) => {
    const nome = q.ocupados.get(n);
    if (filtro !== "todos" && (filtro === "ocupados") !== (nome !== undefined)) return false;
    return !p || String(n).startsWith(p) || (nome !== undefined && semAcentos(nome).includes(p));
  });
}

/**
 * Quantas colunas cabem com quadrados de pelo menos 44 px (e 6 de folga): 20, 10 ou 5, para os números de cada coluna acabarem sempre no mesmo
 * algarismo; 4 só nos telemóveis mais estreitos.
 */
const colunasPara = (largura: number) => [20, 10, 5].find((c) => c * 50 + 2 <= largura) ?? 4;

const Celula = memo(function Celula({
  n,
  ocupado,
  rotulo,
  escolhido,
  paragem,
}: {
  n: number;
  ocupado: boolean;
  rotulo: string;
  escolhido: boolean;
  paragem: boolean;
}) {
  return (
    // biome-ignore lint/a11y/useSemanticElements: um botão, para o toque e o Enter; a célula é ele próprio
    <button
      type="button"
      role="gridcell"
      className={ocupado ? "ocupado" : undefined}
      aria-label={rotulo}
      aria-current={escolhido || undefined}
      tabIndex={paragem ? 0 : -1}
      data-n={n}
    >
      {n}
    </button>
  );
});

/** Os quadrados. Um só leva o Tab; as setas, Home, End e Page Up/Down andam entre eles. */
function Grelha({
  q,
  vistos,
  escolhido,
  aoTocar,
}: {
  q: Dados;
  vistos: readonly number[];
  escolhido: number | null;
  /** `teclado`: foi com Enter ou espaço (ou pelo leitor de ecrã) */
  aoTocar: (n: number, teclado: boolean) => void;
}) {
  const { t } = useI18n();
  const caixa = useRef<HTMLDivElement>(null);
  const [colunas, setColunas] = useState(5);
  const [foco, setFoco] = useState<number | null>(null);
  const paragem = foco !== null && vistos.includes(foco) ? foco : vistos[0];

  useEffect(() => {
    const el = caixa.current;
    if (!el || typeof ResizeObserver === "undefined") return;
    const o = new ResizeObserver(() => setColunas(colunasPara(el.clientWidth)));
    o.observe(el);
    return () => o.disconnect();
  }, []);

  const linhas = useMemo(
    () =>
      Array.from({ length: Math.ceil(vistos.length / colunas) }, (_, i) =>
        vistos.slice(i * colunas, (i + 1) * colunas),
      ),
    [vistos, colunas],
  );

  const numeroDe = (alvo: EventTarget) => {
    const n = (alvo as HTMLElement).closest<HTMLElement>("[data-n]")?.dataset.n;
    return n === undefined ? null : Number(n);
  };
  const aoClicar = (e: MouseEvent) => {
    const n = numeroDe(e.target);
    if (n === null) return;
    setFoco(n);
    aoTocar(n, e.detail === 0);
  };
  const aoTeclar = (e: KeyboardEvent) => {
    const n = numeroDe(e.target);
    const i = n === null ? -1 : vistos.indexOf(n);
    if (i < 0 || e.altKey || e.metaKey) return;
    const fim = vistos.length - 1;
    const inicioDaLinha = i - (i % colunas);
    const destinos: Record<string, number> = {
      ArrowLeft: i - 1,
      ArrowRight: i + 1,
      ArrowUp: i - colunas,
      ArrowDown: i + colunas,
      PageUp: Math.max(i % colunas, i - 5 * colunas),
      PageDown: Math.min(fim, i + 5 * colunas),
      Home: e.ctrlKey ? 0 : inicioDaLinha,
      End: e.ctrlKey ? fim : Math.min(fim, inicioDaLinha + colunas - 1),
    };
    const destino = destinos[e.key];
    if (destino === undefined) return;
    e.preventDefault();
    const novo = vistos[destino];
    if (novo === undefined) return; // já está na ponta
    setFoco(novo);
    caixa.current?.querySelector<HTMLElement>(`[data-n="${novo}"]`)?.focus();
  };

  return (
    // translate="no": o tradutor do browser enviava os nomes a outro serviço
    // biome-ignore lint/a11y/useSemanticElements: uma tabela não deixa os quadrados mudar de linha com a largura
    <div
      ref={caixa}
      className="quadro-grelha"
      role="grid"
      aria-label={t("web_quadro_titulo")}
      translate="no"
      style={{ "--colunas": colunas } as React.CSSProperties}
      onClick={aoClicar}
      onKeyDown={aoTeclar}
      data-testid="quadro-grelha"
    >
      {linhas.map((linha) => (
        // biome-ignore lint/a11y/useSemanticElements: idem
        // biome-ignore lint/a11y/useFocusableInteractive: o foco é dos quadrados
        <div role="row" key={linha[0]}>
          {linha.map((n) => {
            const nome = q.ocupados.get(n);
            const base = t(nome === undefined ? "web_quadro_n_livre" : "web_quadro_n_ocupado", { n });
            return (
              <Celula
                key={n}
                n={n}
                ocupado={nome !== undefined}
                rotulo={nome?.trim() ? `${base}, ${nome.trim()}` : base}
                escolhido={n === escolhido}
                paragem={n === paragem}
              />
            );
          })}
        </div>
      ))}
    </div>
  );
}

/** De que número a que número vai o quadro: só muda ao carregar no botão, para «1», «10», «100» não apagarem nada enquanto se escreve. */
function Intervalo({ q, aoMudar }: { q: Dados; aoMudar: (de: number, ate: number) => void }) {
  const { t, lingua } = useI18n();
  const [de, setDe] = useState(String(q.de));
  const [ate, setAte] = useState(String(q.ate));
  const [erro, setErro] = useState(false);
  const max = MAX_QUADRO.toLocaleString(localeDe(lingua));
  const campo = (rotulo: string, valor: string, mudar: (v: string) => void, id: string) => (
    <label>
      {rotulo}
      <input
        value={valor}
        onChange={(e) => {
          mudar(e.target.value);
          setErro(false);
        }}
        inputMode="numeric"
        maxLength={6}
        autoComplete="off"
        aria-invalid={erro || undefined}
        aria-describedby="quadro-intervalo-dica"
        data-testid={id}
      />
    </label>
  );
  return (
    <form
      className="quadro-intervalo"
      onSubmit={(e) => {
        e.preventDefault();
        const par = lerIntervaloEscrito(de, ate);
        setErro(!par);
        if (par) aoMudar(...par);
      }}
    >
      {campo(t("de"), de, setDe, "quadro-de")}
      {campo(t("ate"), ate, setAte, "quadro-ate")}
      <button type="submit" className="secundario" data-testid="quadro-aplicar">
        {t("web_quadro_aplicar")}
      </button>
      <p className="suave dica" id="quadro-intervalo-dica">
        {t("web_quadro_serie", { max })}
      </p>
      {erro && (
        <p role="alert" className="cor-erro" data-testid="quadro-intervalo-erro">
          {t("web_quadro_intervalo_erro", { max })}
        </p>
      )}
    </form>
  );
}

interface Imagens {
  q: Dados;
  comNomes: boolean;
  ficheiros: File[];
  urls: string[];
}

/** A imagem para partilhar: primeiro faz-se e vê-se, só depois se partilha. Os nomes entram só com a caixa marcada, que abre sempre desligada. */
function ImagemDoQuadro({ q, livres, ocupados }: { q: Dados; livres: string; ocupados: string }) {
  const { t, lingua } = useI18n();
  const { aviso } = useDialogos();
  const { correr, estado } = useUmPedidoPorBotao();
  const [comNomes, setComNomes] = useState(false);
  const [feitas, setFeitas] = useState<Imagens | null>(null);
  useEffect(() => () => feitas?.urls.forEach(URL.revokeObjectURL), [feitas]);
  const prontas = feitas?.q === q && feitas.comNomes === comNomes ? feitas : null; // mudou alguma coisa: já não servem
  const partilhavel = !!prontas && !!navigator.canShare?.({ files: prontas.ficheiros });

  const fazer = () =>
    correr("fazer", async () => {
      try {
        const data = new Date().toLocaleString(localeDe(lingua), { dateStyle: "short", timeStyle: "short" });
        const ficheiros = await fazerImagens(q, comNomes, { livres, ocupados, data });
        setFeitas({ q, comNomes, ficheiros, urls: ficheiros.map((f) => URL.createObjectURL(f)) });
      } catch {
        aviso(t("web_quadro_imagem_erro"), "erro");
      }
    });
  const descarregar = (ficheiros: File[]) =>
    correr("descarregar", async () => {
      for (const [i, f] of ficheiros.entries()) {
        if (i) await new Promise((r) => setTimeout(r, 400)); // várias de seguida: há browsers que só ficavam com a última
        guardarBlob(f, f.name);
      }
    });
  const partilhar = async (ficheiros: File[]) => {
    try {
      await navigator.share({ files: ficheiros });
    } catch (e) {
      if ((e as Error)?.name !== "AbortError") await descarregar(ficheiros); // fechar a janela de partilha não é um erro
    }
  };

  return (
    <section className="cartao texto-pagina">
      <h2>{t("web_quadro_imagem")}</h2>
      <label className="opcao">
        <input
          type="checkbox"
          checked={comNomes}
          onChange={(e) => setComNomes(e.target.checked)}
          aria-describedby={comNomes ? "quadro-nomes-aviso" : undefined}
          data-testid="quadro-com-nomes"
        />
        {t("web_quadro_com_nomes")}
      </label>
      {comNomes && (
        <p className="cor-aviso" id="quadro-nomes-aviso" data-testid="quadro-nomes-aviso">
          {t("web_quadro_nomes_aviso")}
        </p>
      )}
      {!prontas && (
        <div className="quadro-acoes">
          <button
            type="button"
            {...estado("fazer")}
            onClick={() => void fazer()}
            data-testid="quadro-fazer-imagem"
          >
            {t("web_quadro_fazer_imagem")}
          </button>
        </div>
      )}
      {prontas && (
        <>
          <ul className="quadro-imagens" data-testid="quadro-imagens">
            {prontas.urls.map((url, i) => (
              <li key={url}>
                <img
                  src={url}
                  alt={`${t("web_quadro_titulo")} (${i + 1}/${prontas.urls.length}). ${livres}. ${ocupados}.`}
                />
              </li>
            ))}
          </ul>
          <div className="quadro-acoes">
            {partilhavel && (
              <button
                type="button"
                onClick={() => void partilhar(prontas.ficheiros)}
                data-testid="quadro-partilhar"
              >
                <Icone nome="partilhar" />
                {t("web_partilhar")}
              </button>
            )}
            <button
              type="button"
              className={partilhavel ? "secundario" : undefined}
              {...estado("descarregar")}
              onClick={() => void descarregar(prontas.ficheiros)}
              data-testid="quadro-descarregar"
            >
              <Icone nome="descarregar" />
              {t("web_descarregar")}
            </button>
          </div>
        </>
      )}
    </section>
  );
}

/**
 * O quadro de números livres e ocupados (`/quadro-de-numeros`, #502): marca-se o que já tem dono, com o nome se se quiser, e partilha-se uma
 * imagem do que ainda há. Nada vai ao servidor: os nomes ficam neste browser (`quadro.ts`) e no ficheiro que a pessoa guardar.
 */
export function Quadro() {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const { estado, mudar, desfazer, substituir, apagarTudo } = useQuadro();
  const { q, ilegivel, porGuardar, anteriores, vez } = estado;
  const [escolhido, setEscolhido] = useState<number | null>(null);
  const [filtro, setFiltro] = useState<Filtro>("todos");
  const [procura, setProcura] = useState("");
  const campoNome = useRef<HTMLInputElement>(null);
  const ficheiro = useRef<HTMLInputElement>(null);

  // o que se vê só se refaz ao mudar o filtro: um número acabado de marcar não foge de baixo do dedo
  // biome-ignore lint/correctness/useExhaustiveDependencies: de propósito sem `q`; `vez` muda quando o quadro passa a ser outro
  const vistos = useMemo(() => filtrar(q, filtro, procura), [filtro, procura, q.de, q.ate, vez]);
  const sortear = useMemo(
    () => (q.ocupados.size ? ligacaoPorSortear(q.de, q.ate, numerosOcupados(q)) : undefined),
    [q],
  );

  const numero = (n: number) => n.toLocaleString(localeDe(lingua));
  const total = q.ate - q.de + 1;
  const livres = t("web_quadro_livres", { n: numero(total - q.ocupados.size) });
  const ocupados = t("web_quadro_ocupados", { n: numero(q.ocupados.size) });
  const nome = escolhido === null ? undefined : q.ocupados.get(escolhido);

  // tocar num livre ocupa-o; num ocupado só o escolhe: um toque por engano nunca apaga um nome
  const refQ = useRef(q);
  refQ.current = q;
  const tocar = useCallback(
    (n: number, teclado: boolean) => {
      const jaOcupado = refQ.current.ocupados.has(n);
      mudar((x) => (x.ocupados.has(n) ? x : comNumero(x, n, "")));
      setEscolhido(n);
      if (teclado && jaOcupado) campoNome.current?.focus();
    },
    [mudar],
  );
  const voltarAoNumero = () =>
    document.querySelector<HTMLElement>(`.quadro-grelha [data-n="${escolhido}"]`)?.focus();

  const mudarIntervalo = async (de: number, ate: number) => {
    const fora = numerosOcupados(q).filter((n) => n < de || n > ate);
    if (fora.length) {
      const exemplos = fora.slice(0, MAX_EXEMPLOS).join(", ") + (fora.length > MAX_EXEMPLOS ? "…" : "");
      const pergunta = t("web_quadro_intervalo_perde", { n: numero(fora.length), exemplos });
      if (!(await confirmar(pergunta, t("web_quadro_aplicar")))) return;
    }
    mudar((x) => (x.de === de && x.ate === ate ? x : comIntervalo(x, de, ate)));
  };

  const guardarFicheiro = () =>
    guardarBlob(
      new Blob([paraTexto(q)], { type: "application/json" }),
      `${nomeSeguro(q.titulo) || "quadro-de-numeros"}.json`,
    );
  const guardarCsv = () =>
    guardarBlob(
      new Blob([paraCsv(q, t("web_csv_cabecalho"), t("web_quadro_ocupado"))], { type: "text/csv" }),
      `${nomeSeguro(q.titulo) || "quadro-de-numeros"}.csv`,
    );
  const abrir = async (f: File) => {
    let novo: Dados;
    try {
      if (f.size > MAX_FICHEIRO_MB * 1_000_000) throw new Error("grande demais");
      novo = deTexto(await f.text());
    } catch {
      return aviso(t("web_quadro_ficheiro_erro"), "erro");
    }
    if ((ilegivel || !vazio(q)) && !(await confirmar(t("web_quadro_substituir"), t("web_quadro_abrir"))))
      return;
    substituir(novo);
    setEscolhido(null);
  };
  const apagar = async () => {
    if (!(await confirmar(t("web_quadro_apagar_confirmar"), t("web_quadro_apagar")))) return;
    apagarTudo();
    setEscolhido(null);
    setFiltro("todos");
    setProcura("");
  };

  const abrirFicheiro = (
    <button
      type="button"
      className="secundario"
      onClick={() => ficheiro.current?.click()}
      data-testid="quadro-abrir"
    >
      {t("web_quadro_abrir")}
    </button>
  );
  const apagarBotao = (
    <button type="button" className="secundario" onClick={() => void apagar()} data-testid="quadro-apagar">
      <Icone nome="lixo" />
      {t("web_quadro_apagar")}
    </button>
  );

  return (
    <div className="pagina quadro">
      <article className="cartao texto-pagina">
        <h1>{t("web_quadro_h1")}</h1>
        <p>{t("web_quadro_intro")}</p>
        <p data-testid="quadro-privado">{t("web_quadro_privado")}</p>
        <p>
          <Back />
        </p>
        <input
          ref={ficheiro}
          type="file"
          accept=".json,application/json"
          hidden
          aria-label={t("web_quadro_abrir")}
          data-testid="quadro-ficheiro"
          onChange={(e) => {
            const f = e.target.files?.[0];
            e.target.value = ""; // permite abrir o mesmo ficheiro outra vez
            if (f) void abrir(f);
          }}
        />
      </article>

      {ilegivel ? (
        <section className="cartao texto-pagina" role="alert" data-testid="quadro-ilegivel">
          <p className="cor-aviso">{t("web_quadro_ilegivel")}</p>
          <div className="quadro-acoes">
            {abrirFicheiro}
            {apagarBotao}
          </div>
        </section>
      ) : (
        <>
          <section className="cartao texto-pagina">
            {porGuardar && (
              <p role="alert" className="cor-aviso" data-testid="quadro-por-guardar">
                {t("web_quadro_por_guardar")}
              </p>
            )}
            <div className="quadro-dados">
              <label>
                {t("web_quadro_rifa")}
                <input
                  value={q.titulo}
                  onChange={(e) => {
                    const titulo = limparTexto(e.target.value, MAX_TITULO);
                    mudar((x) => ({ ...x, titulo }), "titulo");
                  }}
                  maxLength={MAX_TITULO}
                  autoComplete="off"
                  data-testid="quadro-titulo"
                />
              </label>
              <Intervalo
                key={`${q.de}-${q.ate}-${vez}`}
                q={q}
                aoMudar={(de, ate) => void mudarIntervalo(de, ate)}
              />
            </div>
            <div className="quadro-filtros">
              <fieldset>
                <legend className="so-leitores">{t("web_quadro_mostrar")}</legend>
                {(
                  [
                    ["todos", t("web_quadro_todos", { n: numero(total) })],
                    ["livres", livres],
                    ["ocupados", ocupados],
                  ] as const
                ).map(([id, rotulo]) => (
                  <label key={id}>
                    <input
                      type="radio"
                      name="quadro-filtro"
                      checked={filtro === id}
                      onChange={() => setFiltro(id)}
                      data-testid={`quadro-filtro-${id}`}
                    />
                    {rotulo}
                  </label>
                ))}
              </fieldset>
              <input
                type="search"
                value={procura}
                onChange={(e) => setProcura(e.target.value)}
                maxLength={MAX_NOME}
                placeholder={t("web_quadro_procurar")}
                aria-label={t("web_quadro_procurar")}
                autoComplete="off"
                spellCheck={false}
                data-testid="quadro-procurar"
              />
            </div>
            {/* sempre com a mesma altura: escolher um número não empurra os quadrados */}
            <form
              className="quadro-painel"
              onSubmit={(e) => {
                e.preventDefault();
                voltarAoNumero();
              }}
            >
              <p role="status" data-testid="quadro-escolhido">
                {escolhido === null || escolhido < q.de || escolhido > q.ate
                  ? t("web_quadro_toque")
                  : t(nome === undefined ? "web_quadro_n_livre" : "web_quadro_n_ocupado", { n: escolhido })}
              </p>
              {/* sem corretor nem preenchimento automático: há browsers que enviam ou guardam o que se escreve */}
              <input
                ref={campoNome}
                value={nome ?? ""}
                disabled={nome === undefined}
                onChange={(e) => {
                  const n = escolhido as number;
                  const novo = e.target.value;
                  mudar((x) => (x.ocupados.has(n) ? comNumero(x, n, novo) : x), `nome-${n}`);
                }}
                maxLength={MAX_NOME}
                placeholder={t("web_quadro_nome")}
                aria-label={t("web_quadro_nome")}
                autoComplete="off"
                autoCapitalize="words"
                spellCheck={false}
                enterKeyHint="done"
                data-testid="quadro-nome"
              />
              <button
                type="button"
                className="secundario"
                disabled={nome === undefined}
                onClick={() => {
                  mudar((x) => comNumero(x, escolhido as number, null));
                  voltarAoNumero();
                }}
                data-testid="quadro-libertar"
              >
                {t("web_quadro_libertar")}
              </button>
              <button
                type="button"
                className="texto"
                onClick={desfazer}
                aria-disabled={!anteriores.length}
                data-testid="quadro-desfazer"
              >
                {t("web_editor_desfazer")}
              </button>
            </form>
            {vistos.length ? (
              <Grelha q={q} vistos={vistos} escolhido={escolhido} aoTocar={tocar} />
            ) : (
              <p className="quadro-grelha suave" role="status" data-testid="quadro-nada">
                {t("web_quadro_nada")}
              </p>
            )}
          </section>

          <ImagemDoQuadro q={q} livres={livres} ocupados={ocupados} />

          <section className="cartao texto-pagina">
            <h2>{t("web_sorteio")}</h2>
            <p>{t("web_quadro_sortear_dica")}</p>
            {sortear && (
              <p>
                <Ligacao para={`/sorteio${sortear}`} className="botao" data-testid="quadro-sortear">
                  {t("web_quadro_sortear", { n: numero(q.ocupados.size) })}
                </Ligacao>
              </p>
            )}
          </section>

          <section className="cartao texto-pagina">
            <h2>{t("web_quadro_ficheiro")}</h2>
            <p>{t("web_quadro_ficheiro_dica")}</p>
            <div className="quadro-acoes">
              <button
                type="button"
                className="secundario"
                onClick={guardarFicheiro}
                data-testid="quadro-guardar"
              >
                {t("web_quadro_guardar")}
              </button>
              {abrirFicheiro}
              <button type="button" className="secundario" onClick={guardarCsv} data-testid="quadro-csv">
                {t("web_quadro_csv")}
              </button>
              {apagarBotao}
            </div>
          </section>
        </>
      )}
    </div>
  );
}
