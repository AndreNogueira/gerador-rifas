import {
  createContext,
  type ReactNode,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import {
  api,
  type Campos,
  type DadosGaleria,
  type EntregaInfo,
  ErroApi,
  ErroRede,
  type PedidoNumeradas,
  type PedidoTextos,
  type PedidoVale,
  type PreviaInfo,
  type Sessao,
} from "./api";
import { useDialogos } from "./dialogos";
import { useI18n } from "./i18n";
import { esquecerAlgarismos, guardarAlgarismos, lerAlgarismos } from "./memoria";
import { erroDeConteudo, textoDoErro } from "./rede";
import { useLocalizacao } from "./rota";
import { esquecerSessao, guardarSessao, lerSessao, reservarSessao } from "./sessaoGuardada";
import type { ListaDeTextos } from "./textosBilhete";

export type Ocupado = "template" | "algarismos" | "logotipo" | "previa" | "gerar" | null;
const A_CORRER = ["a_gerar", "a_cancelar"];
const INTERVALO_MS = 500;
const INTERVALO_MAX_MS = 5000; // sem resposta (ou com o separador escondido) pergunta-se cada vez mais devagar, até isto
const AVISO_REDE_MS = 10_000; // ao fim deste tempo sem uma resposta, diz-se que não há ligação
const AVISO_EXPIRA_S = 5 * 60; // avisar quando faltarem 5 minutos para a sessão expirar (issue #238)
const VERIFICAR_EXPIRA_MS = 20_000;
const FOLGA_EXPIRA_S = 90; // o servidor apaga as sessões fora de prazo de minuto a minuto: perguntar antes disso ressuscitava-a

/**
 * Os campos que mudam a página final: o nome do ficheiro e o preço (que só serve para a conta) não contam. O tamanho máximo de cada ficheiro só conta
 * por pilha: os números da 1.ª folha dependem de quantas folhas tem o ficheiro. Com uma lista de textos conta também a versão dela.
 */
export const chaveDaPrevia = (c: Campos, lista?: ListaDeTextos | null): string =>
  JSON.stringify({ ...c, nome: "", max_ficheiro: c.por_pilha === "1" ? c.max_ficheiro : "", preco: "" }) +
  (lista?.versao ?? "");

export const aCorrer = (s: Sessao | null): boolean => !!s && A_CORRER.includes(s.trabalho.estado);

/** O servidor já não tem esta sessão (404). */
const sessaoPerdida = (e: unknown): boolean => e instanceof ErroApi && e.estado === 404;

export interface Ficheiros {
  template: File | null;
  algarismos: File | null;
}

interface Contexto {
  sessao: Sessao | null;
  /** O registo da geração (linhas já traduzidas, em ordem). */
  registo: string[];
  /** Que pedido está em curso (para mostrar «a analisar…» e desativar botões). */
  ocupado: Ocupado;
  carregarTemplate: (f: File) => Promise<void>;
  carregarAlgarismos: (f: File) => Promise<void>;
  /** O logótipo da marca própria (PNG ou JPG): o servidor valida-o; só conta em templates de uma rifa. */
  carregarLogotipo: (f: File) => Promise<void>;
  removerLogotipo: () => Promise<void>;
  /** «Usar este template» da galeria: o servidor cria o template e os algarismos na sessão. */
  usarGaleria: (dados: DadosGaleria) => Promise<void>;
  /** «Usar este template» do editor: `depois` corre quando o template ficou na sessão (sem erro). */
  usarEditor: (desenho: unknown, depois?: () => void) => Promise<void>;
  /** «Criar vales numerados» do preçário: `depois` corre quando o template do vale ficou na sessão (sem erro). */
  usarVales: (vale: PedidoVale, depois?: () => void) => Promise<void>;
  /** «Usar estas etiquetas» (B8): o template da etiqueta numerada e os algarismos passam a ser os da sessão. */
  usarEtiquetas: (pedido: PedidoNumeradas) => Promise<void>;
  /**
   * Pede a pré-visualização com números reais. `automatico` = foi o próprio ecrã a pedir (a pessoa mexeu em algo): não abre janelas de erro,
   * o motivo fica em `erroPrevia` e aparece junto ao visor.
   */
  /** Devolve se há uma pré-visualização nova. */
  pedirPrevia: (c: Campos, automatico?: boolean) => Promise<boolean>;
  /** #507: a lista com o texto de cada bilhete. Só na memória da página: nunca se guarda nem se partilha. */
  lista: ListaDeTextos | null;
  definirLista: (l: ListaDeTextos | null) => void;
  /** A pré-visualização e os ficheiros a mostrar: os da sessão ou, com uma lista, os que só esta página tem. */
  previa: PreviaInfo | null;
  entrega: EntregaInfo | null;
  /** Porque falhou a última pré-visualização automática ("" = nada a mostrar). */
  erroPrevia: string;
  /** Essa falha passa sozinha (sem rede, servidor ocupado): vale a pena voltar a tentar sem ninguém mudar nada. */
  erroPreviaPassageiro: boolean;
  /** `chaveDaPrevia` dos campos com que se fez a pré-visualização que se vê ("" = nenhuma). */
  previaDe: string;
  /** Pergunta primeiro ao servidor se há algo a confirmar com estes campos (muitas rifas por folha). Devolve se a geração começou. */
  pedirGerar: (c: Campos) => Promise<boolean>;
  cancelar: () => Promise<void>;
  /** O nome do ficheiro dos algarismos reutilizado da última vez nesta sessão ("" se não houve). */
  algarismosLembrados: string;
  /** «Limpar tudo»: apaga os ficheiros no servidor e começa uma sessão nova. */
  /** Devolve se correu bem (se não, os ficheiros continuam cá). */
  limpar: () => Promise<boolean>;
  /** A sessão perdeu-se com ficheiros lá dentro: o passo 1 diz para os carregar de novo (issue #268). */
  perdeuFicheiros: boolean;
  /** Não foi possível abrir a sessão ao entrar no gerador (sem rede, servidor cheio): o motivo, dito no passo 1 sem abrir uma janela. */
  erroAoAbrir: string;
  /** A gerar, mas o servidor não responde há mais de 10 s: diz-se junto do estado e continua-se a tentar (issue #296). */
  semLigacao: boolean;
  /** Faltam poucos minutos para a sessão expirar por inatividade (issue #238): mostrar o aviso de continuar. */
  expiraEmBreve: boolean;
  /** Pedido leve que renova a sessão (já basta um `GET`: `sessoes.py::tocar()`) e esconde o aviso. */
  renovarSessao: () => Promise<void>;
  /** Um pedido que a página fez sozinha falhou: se foi por a sessão `sid` já não existir, larga-a (e diz-se no passo 1). */
  falharEmFundo: (e: unknown, sid: string) => void;
  /** O servidor respondeu bem a um pedido da sessão `sid` que não traz o estado dela: o prazo recomeçou lá e recomeça aqui (issue #474). */
  sessaoRenovada: (sid: string) => void;
  /**
   * Os ficheiros que a sessão tem agora, para «Guardar para a próxima vez»: pedem-se ao servidor, porque a página pode ter sido recarregada ou o
   * template ter vindo da galeria, do editor, dos vales ou das etiquetas. `null` se não se conseguiram ir buscar (e já se disse porquê).
   */
  ficheirosDaSessao: () => Promise<Ficheiros | null>;
  /** Carrega de seguida os ficheiros de um guardado; `depois` corre com a sessão já com eles (sem erro de rede nem recusa). */
  reporFicheiros: (f: Ficheiros, depois: (s: Sessao) => void) => Promise<void>;
}

const Ctx = createContext<Contexto | null>(null);

/** Solta um ficheiro que só existia nesta página. */
const soltar = (x: { url: string } | null) => x && URL.revokeObjectURL(x.url);

/** Há aqui trabalho que se perde com a sessão (um ficheiro recusado não conta). */
const temFicheiros = (s: Sessao): boolean =>
  s.template.estado === "ok" || (s.algarismos.nome !== "" && s.algarismos.estado !== "erro") || !!s.logotipo;

export function ProvedorSessao({ children }: { children: ReactNode }) {
  const { t, lingua } = useI18n();
  const { aviso, confirmar } = useDialogos();
  const [sessao, setSessao] = useState<Sessao | null>(null);
  const [registo, setRegisto] = useState<string[]>([]);
  const [ocupado, setOcupado] = useState<Ocupado>(null);
  const [erroPrevia, setErroPrevia] = useState("");
  const [previaPassageira, setPreviaPassageira] = useState(false); // a última falha não foi do que se pediu
  const [previaDe, setPreviaDe] = useState("");
  const [lista, setLista] = useState<ListaDeTextos | null>(null);
  const [previaTextos, setPreviaTextos] = useState<PreviaInfo | null>(null);
  const [entregaTextos, setEntregaTextos] = useState<EntregaInfo | null>(null);
  useEffect(() => () => void soltar(previaTextos), [previaTextos]);
  useEffect(() => () => void soltar(entregaTextos), [entregaTextos]);
  const [semLigacao, setSemLigacao] = useState(false);
  const [perdeuFicheiros, setPerdeuFicheiros] = useState(false);
  const [erroAoAbrir, setErroAoAbrir] = useState("");
  // só o gerador precisa de uma sessão logo ao abrir; as outras páginas (landing, guias, termos, …) nunca a pedem sozinhas (issue #268)
  const emCriar = useLocalizacao().split("?")[0] === "/criar";
  const id = useRef<string | null>(null);
  const comFicheiros = useRef(false);
  const aAbrir = useRef<Promise<string> | null>(null); // a sessão que está a ser aberta: quem a pedir entretanto espera pela mesma
  const soltarReserva = useRef<(() => void) | null>(null); // a sessão é só deste separador enquanto não se soltar (issue #326)
  const podeRetomar = useRef(true); // só a primeira sessão do separador se retoma; depois de a perder ou de «Limpar tudo» começa-se do zero
  const desde = useRef(0);
  const [lembrado, setLembrado] = useState<{ sessao: string; nome: string } | null>(null);
  const tentouLembrar = useRef(new Set<string>());
  const [expiraEmBreve, setExpiraEmBreve] = useState(false);
  // quanto falta (em segundos) a contar de quando a sessão chegou, não um alvo absoluto: o relógio do browser não tem de bater certo com o servidor
  const expira = useRef({ restantes: 0, desde: 0 });
  const perguntado = useRef<object | null>(null); // o prazo (`expira.current`) que já passou e pelo qual já se perguntou

  /** Troca o estado pelo que o servidor devolveu (com o registo completo, no idioma do pedido). */
  const aplicar = useCallback((s: Sessao) => {
    id.current = s.sessao;
    comFicheiros.current = temFicheiros(s);
    setErroAoAbrir("");
    guardarSessao({ id: s.sessao, ficheiros: comFicheiros.current });
    if (s.template.estado === "ok") setPerdeuFicheiros(false);
    desde.current = s.trabalho.proximo;
    setSessao(s);
    setRegisto(s.trabalho.registo);
    setErroPrevia("");
    expira.current = { restantes: s.expira_em, desde: Date.now() };
    setExpiraEmBreve(false);
  }, []);

  const sessaoRenovada = useCallback((sid: string) => {
    if (id.current !== sid) return;
    expira.current = { restantes: expira.current.restantes, desde: Date.now() };
    setExpiraEmBreve(false);
  }, []);

  /** Retoma a sessão guardada, se o servidor ainda a tem e nenhum outro separador a está a usar; senão cria uma. */
  const abrirSessao = useCallback(async (): Promise<string> => {
    const anterior = podeRetomar.current ? lerSessao() : null;
    const soltar = anterior && (await reservarSessao(anterior.id, anterior.desteSeparador));
    if (anterior && soltar) {
      try {
        aplicar(await api.sessao(anterior.id));
        podeRetomar.current = false;
        soltarReserva.current = soltar;
        return anterior.id;
      } catch (e) {
        soltar();
        if (!sessaoPerdida(e)) throw e;
        esquecerSessao(anterior.id);
        if (anterior.ficheiros) setPerdeuFicheiros(true);
      }
    }
    podeRetomar.current = false;
    const s = await api.criarSessao();
    soltarReserva.current = await reservarSessao(s.sessao, false);
    aplicar(s);
    return s.sessao;
  }, [aplicar]);

  /** O id da sessão, abrindo-a se ainda não a há. Todas as ações passam por aqui: duas seguidas partilham a mesma promessa, nunca criam duas. */
  const garantirSessao = useCallback((): Promise<string> => {
    if (id.current) return Promise.resolve(id.current);
    if (!aAbrir.current)
      aAbrir.current = abrirSessao().finally(() => {
        aAbrir.current = null;
      });
    return aAbrir.current;
  }, [abrirSessao]);

  /** Esquece a sessão `sid` (o servidor já não a tem, ou apagou-se). False se entretanto já se está noutra. */
  const largarSessao = useCallback((sid: string): boolean => {
    if (!sid || id.current !== sid) return false;
    id.current = null;
    comFicheiros.current = false;
    soltarReserva.current?.();
    soltarReserva.current = null;
    esquecerSessao(sid);
    setSessao(null);
    setRegisto([]);
    setErroPrevia("");
    setPreviaDe("");
    setPreviaTextos(null);
    return true;
  }, []);

  /** Mostra o erro de um pedido que a pessoa fez, com a sessão `sid` ("" = ainda não havia sessão). */
  const falhar = useCallback(
    async (e: unknown, sid = "") => {
      if (sessaoPerdida(e)) {
        // o servidor perdeu a sessão (reiniciou, adormeceu ou apagou-a por inatividade): recomeça-se do zero
        const perdeu = comFicheiros.current;
        if (!largarSessao(sid)) return;
        if (perdeu) {
          setPerdeuFicheiros(true);
          aviso(t("web_sessao_expirada"), "aviso");
        }
      } else if (e instanceof ErroApi) aviso(e.message, e.tipo);
      else if (e instanceof ErroRede) aviso(t("web_erro_rede"), "erro");
      else aviso(String(e), "erro");
    },
    [aviso, largarSessao, t],
  );

  /** O mesmo para um pedido que a página fez sozinha: uma sessão perdida só se diz no passo 1, sem abrir nenhuma janela. */
  const falharEmFundo = useCallback(
    (e: unknown, sid: string) => {
      const perdeu = comFicheiros.current;
      if (sessaoPerdida(e) && largarSessao(sid) && perdeu) setPerdeuFicheiros(true);
    },
    [largarSessao],
  );

  // ---- no gerador há sempre uma sessão: ao abri-lo, e outra vez se ela se perder
  const semSessao = sessao === null;
  const jaFalhou = useRef(false);
  const textoDoErroAoAbrir = useRef<(e: unknown) => string>(() => "");
  textoDoErroAoAbrir.current = (e) => (e instanceof ErroApi && e.message ? e.message : t("web_erro_rede"));
  useEffect(() => {
    if (!emCriar || !semSessao) {
      jaFalhou.current = false;
      return;
    }
    if (jaFalhou.current) return;
    let ativo = true;
    garantirSessao().catch((e) => {
      if (!ativo) return; // já saiu do gerador
      jaFalhou.current = true; // não insiste sozinho; a ação seguinte volta a tentar
      setErroAoAbrir(textoDoErroAoAbrir.current(e)); // ninguém pediu nada: diz-se no passo 1, sem janela (issue #317)
    });
    return () => {
      ativo = false;
    };
  }, [emCriar, semSessao, garantirSessao]);

  // ---- mudou a língua: pede de novo o estado (os textos vêm traduzidos do servidor)
  useEffect(() => {
    const sid = id.current;
    if (!sid || !lingua) return; // a língua mudou (ou é a 1.ª): os textos vêm traduzidos do servidor
    api
      .sessao(sid)
      .then((s) => {
        if (id.current === sid) aplicar(s);
      })
      .catch((e) => falharEmFundo(e, sid)); // sem rede ficam os textos que já lá estavam
  }, [lingua, aplicar, falharEmFundo]);

  // ---- a gerar: consulta o progresso de meio em meio segundo. Se a rede falhar nunca desiste: espaça as tentativas e volta a tentar logo que a
  // rede regressa ou o separador reaparece (issue #296)
  const idSessao = sessao?.sessao;
  const rodando = aCorrer(sessao);
  useEffect(() => {
    if (!rodando || !idSessao) return;
    let ativo = true;
    let falhas = 0;
    let vez = 0; // uma pergunta pendurada numa rede morta não tranca as seguintes: pode haver mais do que uma no ar
    let recebida = 0; // a mais recente que já teve resposta: as anteriores a ela já não interessam
    let temporizador: ReturnType<typeof setTimeout>;
    let paraAvisar: ReturnType<typeof setTimeout>;
    const houveResposta = () => {
      setSemLigacao(false);
      clearTimeout(paraAvisar);
      paraAvisar = setTimeout(() => setSemLigacao(true), AVISO_REDE_MS);
    };
    const agendar = (ms: number) => {
      clearTimeout(temporizador);
      temporizador = setTimeout(volta, document.hidden ? INTERVALO_MAX_MS : ms);
    };
    const volta = async () => {
      const minha = ++vez;
      agendar(INTERVALO_MAX_MS); // se esta pergunta não tiver resposta nenhuma, faz-se outra
      const de = desde.current;
      try {
        const tr = await api.trabalho(idSessao, de);
        if (!ativo || minha < recebida) return;
        recebida = minha;
        falhas = 0;
        houveResposta();
        const novas = tr.registo.slice(Math.max(0, desde.current - de)); // sem as linhas que outra resposta já trouxe
        desde.current = Math.max(desde.current, tr.proximo);
        if (novas.length) setRegisto((r) => [...r, ...novas]);
        setSessao((s) => (s && s.sessao === idSessao ? { ...s, trabalho: tr } : s));
        if (tr.estado === "falhou" && tr.erro) aviso(tr.erro, "erro");
        if (A_CORRER.includes(tr.estado)) agendar(INTERVALO_MS);
        else clearTimeout(temporizador);
      } catch (e) {
        if (!ativo || minha !== vez) return;
        if (sessaoPerdida(e)) {
          clearTimeout(temporizador);
          falharEmFundo(e, idSessao);
          return;
        }
        if (e instanceof ErroApi && e.estado === 429) houveResposta(); // o servidor está lá: só pede mais devagar
        agendar(Math.min(INTERVALO_MS * 2 ** falhas++, INTERVALO_MAX_MS));
      }
    };
    const jaTentar = () => {
      if (!document.hidden) void volta();
    };
    houveResposta();
    agendar(300);
    window.addEventListener("online", jaTentar);
    document.addEventListener("visibilitychange", jaTentar);
    return () => {
      ativo = false;
      clearTimeout(temporizador);
      clearTimeout(paraAvisar);
      setSemLigacao(false);
      window.removeEventListener("online", jaTentar);
      document.removeEventListener("visibilitychange", jaTentar);
    };
  }, [rodando, idSessao, aviso, falharEmFundo]);

  // ---- perto de expirar por inatividade (issue #238): só conta a partir do relógio local. Passado o prazo pergunta-se ao servidor se ainda a tem,
  // uma só vez porque perguntar renova-a, e outra ao voltar ao separador se essa ficou sem resposta (issue #443)
  useEffect(() => {
    if (!idSessao) return;
    const verificar = (outraVez = false) => {
      const prazo = expira.current;
      const restantes = prazo.restantes - (Date.now() - prazo.desde) / 1000;
      const acabou = restantes <= -FOLGA_EXPIRA_S;
      setExpiraEmBreve(!acabou && restantes <= AVISO_EXPIRA_S);
      if (!acabou || (perguntado.current === prazo && !outraVez)) return;
      perguntado.current = prazo;
      api
        .sessao(idSessao)
        .then((s) => {
          if (id.current === idSessao && expira.current === prazo) aplicar(s); // senão já chegou um estado mais novo
        })
        .catch((e) => falharEmFundo(e, idSessao));
    };
    const aoVoltar = () => {
      if (!document.hidden) verificar(true);
    };
    verificar();
    const intervalo = setInterval(verificar, VERIFICAR_EXPIRA_MS);
    document.addEventListener("visibilitychange", aoVoltar);
    return () => {
      clearInterval(intervalo);
      document.removeEventListener("visibilitychange", aoVoltar);
    };
  }, [idSessao, aplicar, falharEmFundo]);

  const renovarSessao = useCallback(async () => {
    const sid = id.current;
    if (!sid) return;
    try {
      const s = await api.sessao(sid);
      if (id.current === sid) aplicar(s);
    } catch (e) {
      await falhar(e, sid);
    }
  }, [aplicar, falhar]);

  // ---- ações
  /** Faz um pedido com a sessão e aplica a resposta; devolve se correu bem (se não, já se disse porquê). */
  const tentar = useCallback(
    async (
      que: Exclude<Ocupado, null>,
      pedido: (sid: string) => Promise<Sessao>,
      depois?: (s: Sessao) => void,
    ): Promise<boolean> => {
      setOcupado(que);
      let sid = "";
      try {
        sid = await garantirSessao();
        let s: Sessao;
        try {
          s = await pedido(sid);
        } catch (e) {
          // a sessão expirou vazia: não se perdeu nada, por isso cria-se outra e repete-se o pedido sem incomodar ninguém
          if (!sessaoPerdida(e) || comFicheiros.current || !largarSessao(sid)) throw e;
          sid = await garantirSessao();
          s = await pedido(sid);
        }
        if (id.current !== sid) return false; // entretanto a sessão foi apagada: esta resposta já não interessa
        aplicar(s);
        if (que !== "previa" && que !== "gerar") setPreviaTextos(null); // mudou o template, os algarismos ou o logótipo
        depois?.(s);
        return true;
      } catch (e) {
        await falhar(e, sid);
        return false;
      } finally {
        setOcupado(null);
      }
    },
    [aplicar, falhar, garantirSessao, largarSessao],
  );
  const executar = useCallback(
    async (...pedido: Parameters<typeof tentar>): Promise<void> => {
      await tentar(...pedido);
    },
    [tentar],
  );

  const mostrarErrosDeFicheiros = useCallback(
    (s: Sessao) => {
      if (s.template.estado === "erro") aviso(s.template.detalhe || s.template.texto, "erro");
      else if (s.algarismos.estado === "erro") aviso(s.algarismos.detalhe || s.algarismos.texto, "erro");
    },
    [aviso],
  );

  // ---- já há template mas faltam os algarismos: reutiliza os da última vez (guardados só neste browser), uma vez por sessão
  useEffect(() => {
    if (!sessao || ocupado !== null || sessao.algarismos.estado !== "precisa") return;
    const sid = sessao.sessao;
    if (tentouLembrar.current.has(sid)) return;
    tentouLembrar.current.add(sid);
    void lerAlgarismos().then((f) => {
      if (!f || id.current !== sid) return;
      void executar(
        "algarismos",
        (atual) => api.algarismos(atual, f),
        (s) => {
          if (s.algarismos.estado === "ok") {
            setLembrado({ sessao: s.sessao, nome: f.name });
          } else void esquecerAlgarismos(); // já não serve (ficheiro estragado): não insiste
        },
      );
    });
  }, [sessao, ocupado, executar]);

  const definirLista = useCallback((l: ListaDeTextos | null) => {
    setLista(l);
    if (!l) {
      setPreviaTextos(null);
      setEntregaTextos(null);
      setErroPrevia("");
    }
  }, []);

  const valor = useMemo<Contexto>(() => {
    const pedidoDaLista = (l: ListaDeTextos): PedidoTextos => ({
      textos: l.textos,
      textos_x: l.x ?? sessao?.info?.textos?.[0] ?? 50,
      textos_y: l.y ?? sessao?.info?.textos?.[1] ?? 50,
      textos_tamanho: l.tamanho,
    });
    return {
      lista,
      definirLista,
      previa: (lista && previaTextos) || (sessao?.previa ?? null),
      entrega: lista ? entregaTextos : (sessao?.trabalho.entrega ?? null),
      sessao,
      registo,
      ocupado,
      algarismosLembrados: lembrado && lembrado.sessao === sessao?.sessao ? lembrado.nome : "",
      carregarTemplate: (f) =>
        executar(
          "template",
          (sid) => api.template(sid, f),
          (s) => {
            mostrarErrosDeFicheiros(s);
          },
        ),
      carregarAlgarismos: (f) =>
        executar(
          "algarismos",
          (sid) => api.algarismos(sid, f),
          (s) => {
            mostrarErrosDeFicheiros(s);
            setLembrado(null);
            if (s.algarismos.estado === "ok") {
              void guardarAlgarismos(f); // para a próxima vez (F4)
            }
          },
        ),
      carregarLogotipo: (f) => executar("logotipo", (sid) => api.logotipo(sid, f)),
      removerLogotipo: () => executar("logotipo", (sid) => api.removerLogotipo(sid)),
      usarGaleria: (dados) =>
        executar(
          "template",
          (sid) => api.usarGaleria(sid, dados),
          (s) => {
            mostrarErrosDeFicheiros(s);
            setLembrado(null);
          },
        ),
      usarEditor: (desenho, depois) =>
        executar(
          "template",
          (sid) => api.usarEditor(sid, desenho),
          (s) => {
            mostrarErrosDeFicheiros(s);
            setLembrado(null);
            if (s.template.estado !== "erro") depois?.();
          },
        ),
      usarVales: (vale, depois) =>
        executar(
          "template",
          (sid) => api.usarVales(sid, vale),
          (s) => {
            mostrarErrosDeFicheiros(s);
            setLembrado(null);
            if (s.template.estado !== "erro") depois?.();
          },
        ),
      usarEtiquetas: (pedido) =>
        executar(
          "template",
          (sid) => api.usarEtiquetas(sid, pedido),
          (s) => {
            mostrarErrosDeFicheiros(s);
            setLembrado(null);
          },
        ),
      erroPrevia,
      erroPreviaPassageiro: !!erroPrevia && previaPassageira,
      previaDe,
      pedirPrevia: async (c, automatico = false) => {
        const sid = id.current;
        if (!sid) return false;
        const chave = chaveDaPrevia(c, lista);
        if (!automatico && !lista)
          return tentar(
            "previa",
            (atual) => api.previa(atual, c),
            () => setPreviaDe(chave),
          );
        setOcupado("previa");
        try {
          if (lista) {
            const p = await api.previaTextos(sid, c, pedidoDaLista(lista));
            if (id.current !== sid) return false;
            setPreviaTextos(p);
            setErroPrevia("");
            sessaoRenovada(sid);
          } else {
            const s = await api.previa(sid, c);
            if (id.current !== sid) return false;
            aplicar(s);
          }
          setPreviaDe(chave);
          return true;
        } catch (e) {
          if (!automatico) await falhar(e, sid);
          else if (sessaoPerdida(e)) falharEmFundo(e, sid);
          else if (id.current === sid) {
            setErroPrevia(textoDoErro(e, t));
            // um 500 é o motor a falhar (ou a esgotar o tempo) com este template: repetir só o voltava a ocupar
            setPreviaPassageira(!erroDeConteudo(e) && !(e instanceof ErroApi && e.estado === 500));
          }
          return false;
        } finally {
          setOcupado(null);
        }
      },
      pedirGerar: async (c) => {
        const sid = id.current;
        if (!sid) return false;
        let confirmacao: string;
        setOcupado("gerar");
        try {
          confirmacao = (await api.calcular(sid, c, undefined, lista?.textos.length)).confirmar; // o cálculo que está no ecrã pode ainda ser o do campo anterior (issue #444)
        } catch (e) {
          await falhar(e, sid);
          return false;
        } finally {
          setOcupado(null);
        }
        if (id.current !== sid) return false;
        if (confirmacao && !(await confirmar(confirmacao, t("gerar")))) return false;
        if (!lista) return tentar("gerar", (atual) => api.gerar(atual, c));
        setEntregaTextos(null);
        setOcupado("gerar");
        try {
          const e = await api.gerarTextos(sid, c, pedidoDaLista(lista));
          if (id.current !== sid) return false;
          setEntregaTextos(e);
          sessaoRenovada(sid);
          return true;
        } catch (e) {
          await falhar(e, sid);
          return false;
        } finally {
          setOcupado(null);
        }
      },
      cancelar: async () => {
        const sid = id.current;
        if (!sid) return;
        try {
          const tr = await api.cancelar(sid);
          setSessao((s) => (s && s.sessao === sid ? { ...s, trabalho: tr } : s));
        } catch (e) {
          await falhar(e, sid);
        }
      },
      limpar: async () => {
        const antigo = id.current;
        try {
          if (antigo) {
            await api.apagarSessao(antigo);
            largarSessao(antigo);
          }
          await esquecerAlgarismos(); // «Limpar tudo» apaga também o que ficou neste browser
          definirLista(null);
          setLembrado(null);
          setPerdeuFicheiros(false);
          await garantirSessao();
          return true;
        } catch (e) {
          await falhar(e, antigo ?? "");
          return false;
        }
      },
      perdeuFicheiros,
      erroAoAbrir,
      semLigacao,
      expiraEmBreve,
      renovarSessao,
      falharEmFundo,
      sessaoRenovada,
      ficheirosDaSessao: async () => {
        const sid = id.current;
        if (!sid) return { template: null, algarismos: null };
        try {
          const [template, algarismos] = await Promise.all([
            api.ficheiroDaSessao(sid, "template"),
            api.ficheiroDaSessao(sid, "algarismos"),
          ]);
          return { template, algarismos };
        } catch (e) {
          await falhar(e, sid);
          return null;
        }
      },
      reporFicheiros: ({ template, algarismos }, depois) =>
        executar(
          "template",
          async (sid) => {
            if (algarismos) tentouLembrar.current.add(sid); // o guardado traz os seus: não se vão buscar os da última vez
            const s = template ? await api.template(sid, template) : await api.sessao(sid);
            if (!algarismos) return s;
            if (id.current === sid) aplicar(s); // se os algarismos falharem a seguir, o ecrã já diz que o template é o novo
            return api.algarismos(sid, algarismos);
          },
          (s) => {
            mostrarErrosDeFicheiros(s);
            if (algarismos) {
              setLembrado(null);
              if (s.algarismos.estado === "ok") void guardarAlgarismos(algarismos);
            }
            depois(s);
          },
        ),
    };
  }, [
    lista,
    definirLista,
    previaTextos,
    entregaTextos,
    sessao,
    registo,
    ocupado,
    erroPrevia,
    previaPassageira,
    previaDe,
    lembrado,
    tentar,
    executar,
    aplicar,
    mostrarErrosDeFicheiros,
    confirmar,
    t,
    falhar,
    falharEmFundo,
    sessaoRenovada,
    perdeuFicheiros,
    erroAoAbrir,
    semLigacao,
    garantirSessao,
    largarSessao,
    expiraEmBreve,
    renovarSessao,
  ]);

  return <Ctx.Provider value={valor}>{children}</Ctx.Provider>;
}

export function useSessao(): Contexto {
  const c = useContext(Ctx);
  if (!c) throw new Error("useSessao fora do ProvedorSessao");
  return c;
}
