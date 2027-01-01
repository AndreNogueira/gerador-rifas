import { type ReactNode, useEffect, useMemo, useRef, useState } from "react";
import { api } from "./api";
import { guardarBlob } from "./descarga";
import { useDialogos } from "./dialogos";
import { codigoDoDrand } from "./drand";
import { DESENHOS } from "./Galeria";
import { localeDe, useI18n } from "./i18n";
import {
  apurar,
  canonica,
  fragmentoDaLista,
  impressao,
  type Leitura,
  lerFragmento,
  lerLista,
  lerProva,
  ligacaoTemLista,
  type ProvaDaLista,
  provaEmTexto,
} from "./listaSorteio";
import { ligacaoDeNomes } from "./nomesSorteio";
import { DescarregarNumeros, type ListaAberta, ListaSorteio, Prova, SEM_LISTA } from "./PainelLista";
import { Partilhar } from "./Partilhar";
import { Back } from "./paginas";
import { lerPasso, MAX_PASSO } from "./passo";
import { textoDoErro } from "./rede";
import { Ligacao } from "./rota";
import { SeletorDesenho } from "./SeletorDesenho";
import { SorteioImagem } from "./SorteioImagem";
import { SorteioNomes } from "./SorteioNomes";
import { SorteioPalco } from "./SorteioPalco";
import { SorteiosFeitos } from "./SorteiosFeitos";
import { SorteioTexto } from "./SorteioTexto";
import {
  contados,
  type Intervalo,
  lerExcluir,
  MAX_NUMEROS,
  MAX_PREMIOS,
  MAX_QUANTOS,
  MAX_SEMENTE,
  sortear,
  sortearPremios,
} from "./sorteador";

interface Campos {
  de: string;
  ate: string;
  n: string;
  s: string;
  x: string;
}

function lerPesquisa(pesquisa: string): Inicial {
  const p = new URLSearchParams(pesquisa);
  const saida: Inicial = {};
  for (const k of ["de", "ate", "n"] as const) {
    const v = p.get(k);
    if (v && /^-?\d{1,15}$/.test(v)) saida[k] = v;
  }
  const s = p.get("s");
  if (s && s.length <= MAX_SEMENTE) saida.s = s;
  const x = p.get("x");
  if (x && /^[0-9 ,-]{1,1100}$/.test(x)) saida.x = x;
  saida.passo = p.get("ps")?.slice(0, 20); // o que não serve fica à vista e dá o aviso: nunca se sorteia de 1 em 1 em silêncio
  // B11.5: varios premios independentes, cada um com a sua semente (um "p" por premio, pela ordem)
  const premios = p
    .getAll("p")
    .filter((v) => v && v.length <= MAX_SEMENTE)
    .slice(0, MAX_PREMIOS);
  if (premios.length) saida.premios = premios;
  return saida;
}

interface Inicial extends Partial<Campos> {
  /** #503: de quanto em quanto se numerou a rifa */
  passo?: string;
  premios?: string[];
  /** #500: só entraram estes números, que vieram na ligação */
  lista?: number[];
  /** a lista não coube na ligação: falta o ficheiro com esta impressão digital */
  pedida?: ProvaDaLista;
  /** a ligação está cortada ou foi mexida: não se usa nada dela */
  estragada?: boolean;
}

/** O que a ligação traz. Se diz que houve uma lista, ou se confirma tudo ou não se usa nada: nunca se sorteia entre outros números em silêncio. */
function lerEndereco(pesquisa: string, fragmento: string): Inicial {
  const i = lerPesquisa(pesquisa);
  if (!ligacaoTemLista(pesquisa, fragmento)) return i;
  const prova = lerProva(new URLSearchParams(pesquisa).get("l"));
  const excluir = lerExcluir(i.x ?? "");
  const porSortear = !i.premios && !i.n && !i.s; // a lista vem do quadro de números (#502): falta sortear
  if (!prova || !excluir || !i.de || !i.ate || !(porSortear || i.premios || (i.n && i.s)))
    return { estragada: true };
  const refeita = pesquisaDoSorteio(
    Number(i.de),
    Number(i.ate),
    excluir,
    i.premios ?? (porSortear ? [] : [i.s ?? ""]),
    i.premios || porSortear ? undefined : Number(i.n),
    prova,
  );
  const lista = lerFragmento(fragmento, refeita, prova);
  if (lista === null || (porSortear && lista === "ficheiro")) return { estragada: true };
  return lista === "ficheiro" ? { ...i, pedida: prova } : { ...i, lista };
}

/**
 * O sorteio que está no ecrã, tudo num sítio só: os números que saíram, a lista que entrou (#500; null = entraram todos os do intervalo) e a
 * pesquisa e o fragmento do endereço (`?de=…#lista=…`) que o repetem, feitos com os valores que o deram.
 */
interface Sorteado {
  numeros: number[];
  lista: (ProvaDaLista & { numeros: number[]; cabe: boolean }) | null;
  pesquisa: string;
  fragmento: string;
  vez: number; // muda a cada sorteio, para o mesmo resultado voltar a ser anunciado
  aqui: boolean; // sorteado a pedido neste aparelho, e não ao abrir uma ligação (#511)
}

/**
 * A pesquisa do endereço que repete um sorteio, a partir dos valores já lidos e não do que está escrito nos campos («1e3» sai «1000»), para
 * `lerPesquisa` a aceitar sempre. Com `n` é uma só semente para todos os números; sem ele (B11.5) é um «p» por prémio, pela ordem.
 * A prova da lista (#500) e o «de quanto em quanto» (#503, só sem lista) vão à frente: uma ligação cortada continua a dizer que houve uma lista ou que faltam números.
 */
export function pesquisaDoSorteio(
  de: number,
  ate: number,
  excluir: Intervalo[],
  sementes: string[],
  n?: number,
  prova?: ProvaDaLista | null,
  passo: number | null = 1,
): string {
  const p = new URLSearchParams(prova ? { l: provaEmTexto(prova) } : {});
  if (!prova && passo && passo !== 1) p.set("ps", String(passo));
  p.set("de", String(de));
  p.set("ate", String(ate));
  if (n !== undefined) {
    p.set("n", String(n));
    p.set("s", (sementes[0] ?? "").trim());
  } else for (const s of sementes) p.append("p", s.trim());
  if (excluir.length) p.set("x", excluir.map(([a, b]) => (a === b ? `${a}` : `${a}-${b}`)).join(","));
  return `?${p.toString()}`;
}

/** O número de um campo; vazio não é 0 (`Number("")` é 0): é inválido, para o aviso aparecer. */
const numeroDe = (v: string) => (v.trim() ? Number(v) : Number.NaN);

/** `lerLista`, com null em vez do erro. */
function lerOuNada(l: ListaAberta, cabecalho: string): Leitura | null {
  try {
    return lerLista(l.texto, cabecalho, l.coluna, l.linhas);
  } catch {
    return null;
  }
}

/**
 * Sorteio verificável (M7): o resultado só depende dos números, de quantos se sorteiam, dos números saltados e do código público (a «semente» do algoritmo);
 * qualquer pessoa repete o sorteio com a ligação. O sorteio em si faz-se todo no browser, sem nada ir ao servidor; só o cartão do
 * vencedor (B11.4, opcional, depois de haver resultado) pede ao servidor o PDF já pronto, com o QR de verificação se houver evento.
 */
function SorteioNumeros({ qr, escolha }: { qr: boolean; escolha: ReactNode }) {
  const { t, lingua } = useI18n();
  const { aviso } = useDialogos();
  const inicial = useRef<Inicial>(null as unknown as Inicial);
  inicial.current ??= lerEndereco(window.location.search, window.location.hash);
  const [c, setC] = useState<Campos>({
    de: inicial.current.de ?? "1",
    ate: inicial.current.ate ?? "100",
    n: inicial.current.n ?? "1",
    s: inicial.current.s ?? "",
    x: inicial.current.x ?? "",
  });
  const [passo, setPasso] = useState(inicial.current.passo ?? "1"); // #503: numa rifa de 2 em 2 só entram os que existem; com lista, manda a lista
  const [resultado, setResultado] = useState<Sorteado | null>(null);
  const vez = useRef(0);
  const [erro, setErro] = useState(() => (inicial.current.estragada ? t("web_sorteio_lista_ligacao") : ""));

  // #500: só entram os números de uma lista, lida aqui no browser. Do texto (que pode ter nomes) só saem daqui os números.
  const [usaLista, setUsaLista] = useState(Boolean(inicial.current.lista || inicial.current.pedida));
  const [lista, setLista] = useState<ListaAberta>(() => ({
    ...SEM_LISTA,
    texto: canonica(inicial.current.lista ?? []),
  }));
  const [pedida, setPedida] = useState<ProvaDaLista | null>(inicial.current.pedida ?? null);
  const cabecalho = t("web_csv_cabecalho");
  const leitura = useMemo(() => lerOuNada(lista, cabecalho), [lista, cabecalho]);
  const apurada = useMemo(() => {
    const [de, ate] = [numeroDe(c.de), numeroDe(c.ate)];
    if (!usaLista || !leitura || !Number.isInteger(de) || !Number.isInteger(ate)) return null;
    return apurar(leitura, de, ate, lerExcluir(c.x) ?? []);
  }, [usaLista, leitura, c.de, c.ate, c.x]);
  const prova = useMemo<ProvaDaLista | null>(
    () =>
      apurada?.numeros.length
        ? { quantos: apurada.numeros.length, impressao: impressao(apurada.numeros) }
        : null,
    [apurada],
  );

  // B11.5: varios premios independentes (1.o, 2.o, 3.o premio...), cada um com a sua propria semente, em vez de
  // todos saidos de uma so semente; sobre o mesmo lote (de/ate/x). Partilha o resto da pagina com o modo normal
  // (resultado, ler em voz alta, cartao do vencedor): so muda como `resultado` e calculado.
  const [modoPremios, setModoPremios] = useState(Boolean(inicial.current.premios));
  // cada prémio tem o seu número: o código do drand pode chegar depois de se remover outro prémio
  const [premios, setPremios] = useState(() =>
    (inicial.current.premios ?? [""]).map((semente, id) => ({ id, semente })),
  );
  const proximoPremio = useRef(premios.length);

  // B11.4: o cartao do vencedor (premio + numero sorteado + QR opcional), pedido ao servidor so quando se carrega em descarregar
  const [premio, setPremio] = useState("");
  const [evento, setEvento] = useState("");
  const [identificador, setIdentificador] = useState("");
  const [desenhoCartao, setDesenhoCartao] = useState<string>(DESENHOS[0].id);
  const [numeroEscolhido, setNumeroEscolhido] = useState<number | null>(null);
  const [erroCartao, setErroCartao] = useState("");

  // #501: o ecrã para projetar. `doPalco`: o que ele sorteou não aparece na página antes da hora («oculto»); depois de revelado lá, a
  // região viva da página fica calada, para o número não ser anunciado duas vezes
  const [palco, setPalco] = useState(false);
  const [doPalco, setDoPalco] = useState<"oculto" | "revelado" | null>(null);
  const [titulo, setTitulo] = useState<string | null>(null); // null: ainda ninguém escreveu, usa-se o do evento
  const botaoPalco = useRef<HTMLButtonElement>(null);
  const abriuPalco = useRef(false);
  const aVista = doPalco === "oculto" ? null : resultado;

  /** Mostra os números e guarda com eles a ligação que os repete: mexer depois nos campos já não a muda. */
  const mostrar = (numeros: number[], pesquisa: string, aqui: boolean) => {
    vez.current += 1;
    const { origin, pathname } = window.location;
    const daLista = apurada && prova && { ...prova, numeros: apurada.numeros };
    const { fragmento, cabe } = daLista
      ? fragmentoDaLista(origin + pathname, pesquisa, daLista.numeros)
      : { fragmento: "", cabe: true };
    setResultado({
      numeros,
      lista: daLista && { ...daLista, cabe },
      pesquisa,
      fragmento,
      vez: vez.current,
      aqui,
    });
    setNumeroEscolhido(numeros[0] ?? null);
    window.history.replaceState(null, "", pathname + pesquisa + fragmento);
    return true;
  };

  /** Os números que entram para sortear `quantos`: os da lista ou os contados de `passo` em `passo`; undefined = todos, null se não servem (e diz porquê). */
  const numerosDaLista = (quantos: number): number[] | undefined | null => {
    if (!usaLista) {
      const cada = lerPasso(passo);
      if (cada !== null) return contados(numeroDe(c.de), numeroDe(c.ate), cada);
      setErro(t("err_passo", { max: MAX_PASSO }));
      return null;
    }
    if (leitura && !apurada) return []; // o intervalo é que não serve: `sortear` recusa e o aviso é o dele
    if (!prova) {
      setErro(t("web_sorteio_lista_vazia"));
      return null;
    }
    if (quantos > prova.quantos) {
      setErro(t("web_sorteio_lista_poucos", { n: prova.quantos, quantos }));
      return null;
    }
    return apurada?.numeros;
  };

  /** Os dados mudaram: o resultado (e o cartão do vencedor) já não lhes corresponde. O endereço fica: recarregar repõe o último sorteio. */
  const limpar = () => {
    setErro("");
    setResultado(null);
    setDoPalco(null);
    setErroCartao("");
  };

  const executar = (campos: Campos, aqui = true) => {
    limpar();
    const excluir = lerExcluir(campos.x);
    if (excluir === null) return setErro(t("err_saltar"));
    if (!campos.s.trim() || campos.s.trim().length > MAX_SEMENTE)
      return setErro(t("web_sorteio_erro_semente", { max: MAX_SEMENTE }));
    const [de, ate, n] = [numeroDe(campos.de), numeroDe(campos.ate), numeroDe(campos.n)];
    const daLista = numerosDaLista(n);
    if (daLista === null) return;
    const r = sortear(de, ate, n, campos.s, excluir, daLista);
    if (r === null)
      return setErro(
        t("web_sorteio_erro_numeros", {
          max: MAX_NUMEROS.toLocaleString(localeDe(lingua)),
          quantos: MAX_QUANTOS,
        }),
      );
    return mostrar(r, pesquisaDoSorteio(de, ate, excluir, [campos.s], n, prova, lerPasso(passo)), aqui);
  };

  const executarPremios = (de: string, ate: string, x: string, sementes: string[], aqui = true) => {
    limpar();
    const excluir = lerExcluir(x);
    if (excluir === null) return setErro(t("err_saltar"));
    const codigos = sementes.map((s) => s.trim());
    if (
      codigos.length < 1 ||
      codigos.length > MAX_PREMIOS ||
      codigos.some((s) => !s || s.length > MAX_SEMENTE)
    )
      return setErro(t("web_sorteio_premio_vazio", { max: MAX_PREMIOS }));
    const daLista = numerosDaLista(codigos.length);
    if (daLista === null) return;
    const r = sortearPremios(numeroDe(de), numeroDe(ate), codigos, excluir, daLista);
    if (r === null)
      return setErro(
        t("web_sorteio_erro_numeros", {
          max: MAX_NUMEROS.toLocaleString(localeDe(lingua)),
          quantos: MAX_QUANTOS,
        }),
      );
    const pesquisa = pesquisaDoSorteio(
      numeroDe(de),
      numeroDe(ate),
      excluir,
      codigos,
      undefined,
      prova,
      lerPasso(passo),
    );
    return mostrar(r, pesquisa, aqui);
  };

  const codigos = modoPremios ? premios.map((p) => p.semente) : [c.s];
  const preenchido = codigos.every((s) => s.trim()) && [c.de, c.ate].every((v) => v.trim());
  /** Sorteia se ainda não houver resultado (com as validações e os avisos da página) e abre o ecrã. */
  const abrirPalco = () => {
    if (!resultado) {
      const feito = modoPremios ? executarPremios(c.de, c.ate, c.x, codigos) : executar(c);
      if (!feito) return;
      setDoPalco("oculto");
    }
    abriuPalco.current = true;
    setPalco(true);
  };
  // fechado o ecrã, o foco volta ao botão que o abriu
  useEffect(() => {
    if (!palco && abriuPalco.current) botaoPalco.current?.focus();
  }, [palco]);

  // uma ligação partilhada com tudo preenchido repete logo o sorteio
  // biome-ignore lint/correctness/useExhaustiveDependencies: só ao abrir a página
  useEffect(() => {
    const i = inicial.current;
    if (i.pedida) return; // falta o ficheiro
    if (i.premios) executarPremios(i.de ?? c.de, i.ate ?? c.ate, i.x ?? "", i.premios, false);
    else if (i.de && i.ate && i.n && i.s)
      executar({ de: i.de, ate: i.ate, n: i.n, s: i.s, x: i.x ?? "" }, false);
  }, []);

  // o ficheiro que faltava: só com a impressão digital da ligação é que se mostra o resultado
  const certa = pedida !== null && prova?.impressao === pedida.impressao;
  // biome-ignore lint/correctness/useExhaustiveDependencies: uma só vez, quando a lista certa chega (os campos estão escondidos até lá)
  useEffect(() => {
    if (!certa) return;
    setPedida(null);
    if (modoPremios)
      executarPremios(
        c.de,
        c.ate,
        c.x,
        premios.map((p) => p.semente),
        false,
      );
    else executar(c, false);
  }, [certa]);

  // colar outra ligação que só muda depois do «#» não recarrega a página: ficava o sorteio anterior no ecrã
  useEffect(() => {
    const mudou = () => ligacaoTemLista("", window.location.hash) && window.location.reload();
    window.addEventListener("hashchange", mudou);
    return () => window.removeEventListener("hashchange", mudou);
  }, []);

  const mudarPremios = (nova: (lista: typeof premios) => typeof premios) => {
    limpar();
    setPremios(nova);
  };
  /** Sem o prémio `id` na lista (removeu-se entretanto), não muda nada. */
  const mudarSementePremio = (id: number, semente: string) =>
    mudarPremios((lista) => lista.map((p) => (p.id === id ? { id, semente } : p)));
  const removerPremio = (id: number) => mudarPremios((lista) => lista.filter((p) => p.id !== id));
  const acrescentarPremio = () => {
    const id = proximoPremio.current++;
    mudarPremios((lista) => [...lista, { id, semente: "" }]);
  };
  const mudarModo = (premios: boolean) => {
    limpar();
    setModoPremios(premios);
  };

  const mudarLista = (nova: ListaAberta) => {
    limpar();
    setLista(nova);
  };
  /** Desligada, a lista esquece-se: entram todos. */
  const ligarLista = (ligada: boolean) => {
    mudarLista(SEM_LISTA);
    setUsaLista(ligada);
  };
  /** Deixar a ligação que pede um ficheiro: volta tudo ao princípio. */
  const recomecar = () => {
    ligarLista(false);
    setPedida(null);
    setModoPremios(false);
    setPremios([{ id: proximoPremio.current++, semente: "" }]);
    setC({ de: "1", ate: "100", n: "1", s: "", x: "" });
    setPasso("1");
    window.history.replaceState(null, "", window.location.pathname);
  };

  const mudar = (k: keyof Campos, v: string) => {
    limpar();
    setC((x) => ({ ...x, [k]: v }));
  };

  /** Vai buscar o código ao drand para o campo único ou, com vários prémios, para o do prémio `id`. */
  const usarDrand = async (id?: number) => {
    try {
      const codigo = await codigoDoDrand();
      if (id === undefined) mudar("s", codigo);
      else mudarSementePremio(id, codigo);
    } catch {
      aviso(t("web_sorteio_drand_erro"), "aviso");
    }
  };

  // só existe com um resultado no ecrã: antes disso não há o que copiar nem partilhar (o código do sorteio não se divulga cedo demais)
  const ligacao =
    aVista && window.location.origin + window.location.pathname + aVista.pesquisa + aVista.fragmento;
  const copiar = async () => {
    if (!ligacao) return;
    try {
      await navigator.clipboard.writeText(ligacao);
      aviso(t("web_ligacao_copiada"), "aviso");
    } catch {
      aviso(ligacao, "aviso");
    }
  };

  // B11.8: ler o resultado em voz alta (Web Speech API, so no browser); sem suporte, o botao nem aparece
  const temVoz = typeof window !== "undefined" && "speechSynthesis" in window;
  const lerVoz = (texto: string) => {
    const falar = new SpeechSynthesisUtterance(texto);
    falar.lang = document.documentElement.lang;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(falar);
  };

  // B11.4: liga o sorteio (numero ja escolhido acima) ao PDF do cartao do vencedor, que o servidor desenha com `core.cartao_vencedor`
  const descarregarCartao = async () => {
    if (numeroEscolhido === null) return;
    setErroCartao("");
    try {
      const blob = await api.cartaoVencedorPdf({
        premio,
        numero: String(numeroEscolhido),
        desenho: desenhoCartao,
        evento,
        identificador,
      });
      guardarBlob(blob, "cartao-vencedor.pdf");
    } catch (x) {
      setErroCartao(textoDoErro(x, t));
    }
  };

  // o caminho principal para o código do sorteio: em destaque enquanto o campo está vazio; escrevê-lo à mão fica como alternativa (#375)
  const botaoDrand = (codigo: string, i?: number, id?: number) => (
    <button
      type="button"
      className={codigo.trim() ? "secundario" : undefined}
      onClick={() => void usarDrand(id)}
      aria-label={
        i === undefined
          ? undefined
          : `${t("web_sorteio_drand")}: ${t("web_sorteio_premio_semente", { n: i + 1 })}`
      }
      aria-describedby="dica-drand"
      data-testid={i === undefined ? "sorteio-drand" : `sorteio-premio-${i}-drand`}
    >
      {t("web_sorteio_drand")}
    </button>
  );

  const painelDaLista = (
    <ListaSorteio lista={lista} aoMudar={mudarLista} leitura={leitura} apurada={apurada} prova={prova} />
  );

  return (
    <div className="pagina">
      <section className="cartao sorteio">
        <h1>{t("web_sorteio_h1")}</h1>
        <p className="texto-longo">{t("web_sorteio_intro")}</p>
        {escolha}
        {pedida ? (
          <>
            <p data-testid="sorteio-lista-pedida">
              {t("web_sorteio_lista_pedida", { n: pedida.quantos.toLocaleString(localeDe(lingua)) })}
            </p>
            <Prova prova={pedida} testid="sorteio-prova-pedida" />
            {painelDaLista}
            {prova && !certa && (
              <p role="alert" className="cor-aviso" data-testid="sorteio-lista-outra">
                {t("web_sorteio_lista_outra")}
              </p>
            )}
            <div className="botoes">
              <button
                type="button"
                className="secundario"
                onClick={recomecar}
                data-testid="sorteio-recomecar"
              >
                {t("limpar")}
              </button>
            </div>
          </>
        ) : (
          <>
            <div className="linha">
              <label>
                {t("de")}
                <input
                  value={c.de}
                  onChange={(e) => mudar("de", e.target.value)}
                  inputMode="numeric"
                  data-testid="sorteio-de"
                />
              </label>
              <label>
                {t("ate")}
                <input
                  value={c.ate}
                  onChange={(e) => mudar("ate", e.target.value)}
                  inputMode="numeric"
                  data-testid="sorteio-ate"
                />
              </label>
              {!modoPremios && (
                <label>
                  {t("web_sorteio_quantos")}
                  <input
                    value={c.n}
                    onChange={(e) => mudar("n", e.target.value)}
                    inputMode="numeric"
                    data-testid="sorteio-n"
                  />
                </label>
              )}
            </div>
            <label>
              {t("web_saltar")}
              <input
                value={c.x}
                onChange={(e) => mudar("x", e.target.value)}
                placeholder="13, 100-110"
                data-testid="sorteio-x"
              />
            </label>
            {!usaLista && (
              <>
                <label>
                  {t("web_passo")}
                  <input
                    value={passo}
                    onChange={(e) => {
                      limpar();
                      setPasso(e.target.value);
                    }}
                    inputMode="numeric"
                    maxLength={20}
                    autoComplete="off"
                    aria-describedby="dica-sorteio-passo"
                    data-testid="sorteio-passo"
                  />
                </label>
                <p className="suave dica" id="dica-sorteio-passo">
                  {t("web_passo_dica")}
                </p>
              </>
            )}
            <label className="opcao">
              <input
                type="checkbox"
                checked={usaLista}
                onChange={(e) => ligarLista(e.target.checked)}
                data-testid="sorteio-usa-lista"
              />
              {t("web_sorteio_lista")}
            </label>
            {usaLista && painelDaLista}
            <label className="opcao">
              <input
                type="checkbox"
                checked={modoPremios}
                onChange={(e) => mudarModo(e.target.checked)}
                data-testid="sorteio-modo-premios"
              />
              {t("web_sorteio_premios")}
            </label>
            <p className="suave dica" id="dica-semente">
              {t("web_sorteio_semente_dica")}
            </p>
            {/* mesmo antes do botão: é o único que liga o browser a um serviço de fora (#382) */}
            <p className="suave dica" id="dica-drand" data-testid="sorteio-drand-aviso">
              {t("web_sorteio_drand_aviso")}
            </p>
            {modoPremios ? (
              <div className="premios-independentes">
                {premios.map(({ id, semente }, i) => (
                  <div className="linha" key={id}>
                    <label>
                      {t("web_sorteio_premio_semente", { n: i + 1 })}
                      <input
                        value={semente}
                        onChange={(e) => mudarSementePremio(id, e.target.value)}
                        maxLength={MAX_SEMENTE}
                        autoComplete="off"
                        aria-describedby="dica-semente"
                        data-testid={`sorteio-premio-${i}-semente`}
                      />
                    </label>
                    {botaoDrand(semente, i, id)}
                    {premios.length > 1 && (
                      <button
                        type="button"
                        className="secundario"
                        onClick={() => removerPremio(id)}
                        data-testid={`sorteio-premio-${i}-remover`}
                      >
                        {t("web_calendario_remover")}
                      </button>
                    )}
                  </div>
                ))}
                <div className="botoes">
                  {premios.length < MAX_PREMIOS && (
                    <button
                      type="button"
                      className="secundario"
                      onClick={acrescentarPremio}
                      data-testid="sorteio-premio-mais"
                    >
                      {t("web_sorteio_premio_mais")}
                    </button>
                  )}
                  <button
                    type="button"
                    onClick={() =>
                      executarPremios(
                        c.de,
                        c.ate,
                        c.x,
                        premios.map((p) => p.semente),
                      )
                    }
                    data-testid="sorteio-sortear"
                  >
                    {t("web_sorteio_sortear")}
                  </button>
                </div>
              </div>
            ) : (
              <>
                <div className="botoes">{botaoDrand(c.s)}</div>
                <label>
                  {t("web_sorteio_semente")}
                  <input
                    value={c.s}
                    onChange={(e) => mudar("s", e.target.value)}
                    maxLength={MAX_SEMENTE}
                    autoComplete="off"
                    aria-describedby="dica-semente"
                    data-testid="sorteio-semente"
                  />
                </label>
                <div className="botoes">
                  <button type="button" onClick={() => executar(c)} data-testid="sorteio-sortear">
                    {t("web_sorteio_sortear")}
                  </button>
                </div>
              </>
            )}
          </>
        )}
        {erro && (
          <p role="alert" className="cor-aviso" data-testid="sorteio-erro">
            {erro}
          </p>
        )}
        {!pedida && (resultado || preenchido) && (
          <div className="palco-abrir">
            <label>
              {t("web_palco_titulo")}
              <input
                value={titulo ?? evento}
                onChange={(e) => setTitulo(e.target.value)}
                maxLength={60}
                autoComplete="off"
                data-testid="sorteio-palco-titulo"
              />
            </label>
            <div className="botoes">
              <button
                type="button"
                ref={botaoPalco}
                className="secundario"
                onClick={abrirPalco}
                data-testid="sorteio-palco"
              >
                {t("web_palco_abrir")}
              </button>
            </div>
          </div>
        )}
        {doPalco === "oculto" && !palco && (
          <div className="palco-abrir" data-testid="sorteio-por-revelar">
            <p>{t("web_palco_por_revelar")}</p>
            <div className="botoes">
              <button
                type="button"
                className="secundario"
                onClick={() => setDoPalco(null)}
                data-testid="sorteio-mostrar-aqui"
              >
                {t("web_palco_mostrar")}
              </button>
            </div>
          </div>
        )}
        {palco && resultado && (
          <SorteioPalco
            resultado={resultado}
            titulo={(titulo ?? evento).trim()}
            aoRevelarTudo={() => setDoPalco((d) => d && "revelado")}
            aoLer={temVoz ? lerVoz : undefined}
            aoFechar={() => setPalco(false)}
          />
        )}
        <div className={aVista ? "sorteados" : undefined}>
          {/* a região viva está sempre na página: só assim os leitores de ecrã anunciam os números quando entram nela (#335) */}
          <div role="status" aria-live={doPalco ? "off" : undefined} data-testid="sorteio-anuncio">
            {aVista && (
              <div className="sorteio-numeros" key={aVista.vez} data-testid="sorteio-resultado">
                <h2>{t("web_sorteio_resultado")}</h2>
                <ol>
                  {aVista.numeros.map((n, i) => (
                    // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
                    <li key={i}>{n}</li>
                  ))}
                </ol>
              </div>
            )}
          </div>
          {aVista && (
            <>
              {aVista.lista && (
                <>
                  <Prova prova={aVista.lista} testid="sorteio-prova" />
                  {!aVista.lista.cabe && (
                    <>
                      <p className="cor-aviso" data-testid="sorteio-nao-cabe">
                        {t("web_sorteio_lista_nao_cabe")}
                      </p>
                      <DescarregarNumeros numeros={aVista.lista.numeros} testid="sorteio-descarregar-lista" />
                    </>
                  )}
                </>
              )}
              {ligacao && (
                <Partilhar
                  variante="resultado"
                  conteudo={{
                    rotulo: t("web_sorteio_partilhar"),
                    assunto: t("web_sorteio"),
                    texto: t("web_sorteio_partilhar_texto", { numeros: aVista.numeros.join(", ") }),
                    url: ligacao,
                  }}
                />
              )}
              <button
                type="button"
                className="texto"
                onClick={() => void copiar()}
                data-testid="sorteio-copiar"
              >
                {t("web_copiar_ligacao")}
              </button>
              {temVoz && (
                <button
                  type="button"
                  className="texto"
                  onClick={() => lerVoz(`${t("web_sorteio_resultado")}: ${aVista.numeros.join(", ")}`)}
                  data-testid="sorteio-ler-voz"
                >
                  {t("web_sorteio_ler_voz")}
                </button>
              )}
              <div className="cartao-vencedor" data-testid="sorteio-cartao">
                <h3>{t("web_cartao_titulo")}</h3>
                <label>
                  {t("web_cartao_premio")}
                  <input
                    value={premio}
                    onChange={(e) => setPremio(e.target.value)}
                    maxLength={60}
                    data-testid="cartao-premio"
                  />
                </label>
                {aVista.numeros.length > 1 && (
                  <label>
                    {t("web_cartao_numero_escolher")}
                    <select
                      value={numeroEscolhido ?? ""}
                      onChange={(e) => setNumeroEscolhido(Number(e.target.value))}
                      data-testid="cartao-numero"
                    >
                      {aVista.numeros.map((n, i) => (
                        // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada prémio
                        <option key={i} value={n}>
                          {n}
                        </option>
                      ))}
                    </select>
                  </label>
                )}
                {qr && (
                  <label>
                    {t("web_cartao_evento")}
                    <input
                      value={evento}
                      onChange={(e) => setEvento(e.target.value)}
                      maxLength={40}
                      data-testid="cartao-evento"
                    />
                  </label>
                )}
                {qr && <p className="suave dica">{t("web_cartao_evento_dica")}</p>}
                {qr && (
                  <label>
                    {t("web_qr_id")}
                    <input
                      value={identificador}
                      onChange={(e) => setIdentificador(e.target.value)}
                      maxLength={20}
                      autoComplete="off"
                      autoCapitalize="characters"
                      spellCheck={false}
                      data-testid="cartao-identificador"
                    />
                  </label>
                )}
                <SeletorDesenho
                  opcoes={DESENHOS}
                  valor={desenhoCartao}
                  aoEscolher={setDesenhoCartao}
                  nomeDaLista={t("web_cartao_desenho")}
                />
                {erroCartao && (
                  <p role="alert" className="cor-aviso" data-testid="sorteio-cartao-erro">
                    {erroCartao}
                  </p>
                )}
                <button
                  type="button"
                  onClick={() => void descarregarCartao()}
                  data-testid="sorteio-cartao-descarregar"
                >
                  {t("web_cartao_descarregar")}
                </button>
              </div>
              {ligacao && (
                <SorteioImagem
                  key={aVista.vez}
                  numeros={aVista.numeros}
                  titulo={(titulo ?? evento).trim()}
                  premio={premio}
                  numeroPremiado={numeroEscolhido}
                  lista={aVista.lista}
                  ligacao={ligacao}
                  relativa={aVista.pesquisa + aVista.fragmento}
                />
              )}
            </>
          )}
        </div>
        <SorteiosFeitos
          atual={
            aVista?.aqui
              ? {
                  vez: aVista.vez,
                  ligacao: aVista.pesquisa + aVista.fragmento,
                  numeros: aVista.numeros,
                  titulo: (titulo ?? evento).trim(),
                }
              : null
          }
        />
        <p className="suave">
          {t("web_sorteio_como")}{" "}
          <Ligacao para="/sorteio-de-rifa-verificavel" data-testid="sorteio-guia">
            {t("web_lp_ver_guia")}
          </Ligacao>
        </p>
        <p>
          <Ligacao para="/criar" data-testid="sorteio-criar">
            {t("web_sorteio_criar")}
          </Ligacao>
        </p>
        <Back />
      </section>
      <SorteioTexto />
    </div>
  );
}

/** A página do sorteio: de números (o de sempre) ou de nomes (#510), que abre logo com uma ligação de nomes ou com `/sorteio?nomes`. */
export function Sorteio({ qr }: { qr: boolean }) {
  const { t } = useI18n();
  const [nomes, setNomes] = useState(() => ligacaoDeNomes(window.location.search, window.location.hash));

  // colar outra ligação que só muda depois do «#» não recarrega a página: ficava o sorteio anterior no ecrã
  useEffect(() => {
    const mudou = () => ligacaoDeNomes("", window.location.hash) && window.location.reload();
    window.addEventListener("hashchange", mudou);
    return () => window.removeEventListener("hashchange", mudou);
  }, []);

  const escolher = (deNomes: boolean) => {
    window.history.replaceState(null, "", window.location.pathname); // o endereço era o do outro sorteio
    setNomes(deNomes);
  };
  const escolha = (
    <fieldset>
      <legend>{t("web_nomes_escolha")}</legend>
      {[false, true].map((deNomes) => (
        <label className="opcao" key={String(deNomes)}>
          <input
            type="radio"
            name="o-que-sortear"
            checked={nomes === deNomes}
            onChange={() => escolher(deNomes)}
            data-testid={deNomes ? "sorteio-de-nomes" : "sorteio-de-numeros"}
          />
          {t(deNomes ? "web_nomes_nomes" : "web_nomes_numeros")}
        </label>
      ))}
    </fieldset>
  );
  return nomes ? <SorteioNomes escolha={escolha} /> : <SorteioNumeros qr={qr} escolha={escolha} />;
}
