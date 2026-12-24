// Cliente da API do painel de administração. A palavra-passe só viaja no pedido de entrada: o servidor responde com um cookie
// HttpOnly (que o JavaScript nem consegue ler), por isso aqui nunca se guarda nada em localStorage nem em memória.

export interface Sistema {
  cpu: number;
  cpu_nucleos: number;
  mem_servidor_mb: number;
  mem_motor_mb: number;
  mem_contentor_mb: number;
  mem_limite_mb: number | null;
  mem_no_contentor: boolean;
  disco_usado_mb: number;
  disco_livre_mb: number;
  sessoes_ativas: number;
  geracao_em_curso: boolean;
  motor_vivo: boolean;
  motor_reinicios: number;
  python: string;
  plataforma: string;
}
export type VeredictoProxy = "sem_dados" | "poucos_pedidos" | "sem_proxy" | "ok" | "problema";
export interface Estado {
  /** «leitura»: entrou com o CLAUDE_TOKEN (só vê); «admin»: o dono. */
  papel?: "admin" | "leitura";
  versao: string;
  agora: number;
  arranque: number;
  dados_desde: number;
  dados_efemeros: boolean;
  /** O site está fora dos motores de pesquisa (`SEM_INDICE`, só no staging). */
  sem_indice?: boolean;
  base_de_dados: { tipo: "sqlite" | "postgres"; erro: boolean; intervalo_min: number };
  sistema: Sistema;
  limites: Record<string, number | string>;
  proxy: {
    pedidos: number;
    ips_distintos: number;
    privados_pct: number | null;
    xff_pct: number | null;
    pais_pct: number | null;
    veredicto: VeredictoProxy;
  };
  acordado: {
    ativo: boolean;
    cada_min: number;
    chamadas: number;
    falhas: number;
    ultima_em: number | null;
    ultima_ok: boolean | null;
    ultimo_ms: number;
  };
  intervalos: string[];
}
export interface ErroAssinatura {
  tipo: string;
  rota: string;
  estado: number;
  excecao: string;
  onde: string;
  explicacao: string;
  ignoravel: boolean | "depende";
  n: number;
  primeira: number;
  ultima: number;
}
export interface LivroErros {
  intervalo: string;
  desde_arranque: number;
  total: number;
  erros: ErroAssinatura[];
  recentes: { t: number; tipo: string; rota: string; estado: number; excecao: string }[];
}
export interface PontoSistema {
  t: number;
  cpu: number | null;
  mem_servidor: number | null;
  mem_motor: number | null;
  mem_contentor: number | null;
  disco: number | null;
  sessoes: number | null;
  geracoes: number | null;
}
export interface PontoPedidos {
  t: number;
  n: number;
  e4: number;
  e5: number;
  p50: number | null;
  p95: number | null;
}
export interface PontoEventos {
  t: number;
  sessoes: number;
  previas: number;
  geracoes: number;
  paginas: number;
  numeros: number;
}
export interface LinhaPedido {
  pedido: string;
  n: number;
  e4: number;
  e5: number;
  medio_ms: number;
  p50: number | null;
  p95: number | null;
  max_ms: number;
  sondagem: boolean;
}
export interface Contagem {
  chave: string;
  n: number;
}
export interface Resumo {
  /** Sessões abertas por pessoas; as dos robôs contam à parte. */
  sessoes: number;
  sessoes_robos: number;
  previas: { ok: number; erro: number };
  templates: { ok: number; erro: number };
  algarismos: { ok: number; erro: number };
  geracoes: Record<string, number>;
  numeros: number;
  paginas: number;
  descargas: Contagem[];
  funil: Contagem[];
  duracao: { mediana_s: number | null; p95_s: number | null; max_s: number | null; histograma: Contagem[] };
  linguas: Contagem[];
  temas: Contagem[];
  dispositivos: Contagem[];
  /** Códigos ISO de duas letras (`??` = desconhecido): o nome escreve-se no browser. */
  paises: Contagem[];
  paginas_vistas: Contagem[];
  robos: number;
  erros_http: Contagem[];
  falhas: Contagem[];
  classes_de_ecra: Contagem[];
  ecras: Contagem[];
  dispositivos_detalhe: Contagem[];
  janelas: Contagem[];
  toque: Contagem[];
  reinicios_motor: number;
  arranques: number;
}
export interface Dados {
  intervalo: string;
  desde: number;
  passo_s: number;
  sistema: PontoSistema[];
  pedidos: PontoPedidos[];
  eventos: PontoEventos[];
  tabela_pedidos: LinhaPedido[];
  resumo: Resumo;
}

/** Sem sessão de administrador (o servidor responde 404 para não confirmar que o painel existe). */
export interface SerieDiaria {
  nome: string;
  /** Um valor por dia (`null` = sem dados nesse dia). */
  valores: (number | null)[];
  /** Como se resume a série no período. */
  agregado: "soma" | "media" | "max";
  /** Só nas percentagens: a do período inteiro (soma a dividir por soma), que não é a média das dos dias; `null` = sem dados. */
  resumo?: number | null;
}
export interface PainelDiario {
  id: string;
  grupo: string;
  titulo: string;
  explica: string;
  tipo: "barras" | "linhas";
  unidade: string;
  agregado: "soma" | "media" | "max";
  /** «pais»: os nomes das séries são códigos de país a escrever por extenso. */
  rotulos: string;
  series: SerieDiaria[];
}
export interface Evolucao {
  dias: number;
  fuso_min: number;
  /** Os dias de cada valor, `aaaa-mm-dd`, do mais antigo ao de hoje (incompleto). */
  dias_lista: string[];
  retencao: { eventos_dias: number; sistema_dias: number };
  dados_desde: number;
  /** O dia em que cada versão da app arrancou pela primeira vez (os gráficos marcam-no). */
  versoes?: { dia: string; versao: string }[];
  /** «historico»: lido do histórico permanente (mais de 90 dias; um resumo por dia, até ontem). */
  origem?: "historico";
  /** O último dia em que os números ainda misturam pessoas e robôs (`null` = nenhum dia do período). */
  robos_incluidos_ate?: string | null;
  dias_com_dados?: number;
  paineis: PainelDiario[];
}

export interface ComentarioDoDono {
  id: string;
  /** O país de onde veio, código de duas letras (`??` = desconhecido). Nunca o endereço IP: não se guarda. */
  pais: string;
  texto: string;
  estado: EstadoComentario;
  /** Se quem escreveu autorizou a citação fora da página «Comentários» (sem resposta: não). */
  citar: boolean;
  /** O tipo de organização que indicou (`opiniao.ORGANIZACOES`), ou vazio. */
  organizacao: string;
}

/** O que o dono faz com cada comentário: «escondido» tira-o da página pública sem o apagar. */
export type EstadoComentario = "novo" | "lido" | "favorito" | "escondido";

export interface ComentariosDoDono {
  total: number;
  por_ler: number;
  escondidos: number;
  itens: ComentarioDoDono[];
}

export class NaoAutenticado extends Error {}
export class ErroEntrada extends Error {
  constructor(
    readonly estado: number,
    mensagem: string,
  ) {
    super(mensagem);
  }
}

async function ver<T>(url: string): Promise<T> {
  const r = await fetch(url, { credentials: "same-origin", cache: "no-store" });
  if (r.status === 404) throw new NaoAutenticado();
  if (!r.ok) throw new Error(`${r.status} ${r.statusText}`);
  return (await r.json()) as T;
}

export interface ItemSeo {
  chave: string;
  tipo: "titulo" | "descricao" | "texto";
  rotulo: string;
  padrao: string;
  valor: string | null;
}
export interface VistaSeo {
  lingua: string;
  linguas: string[];
  persistente: boolean;
  erro: boolean;
  limites: { titulo: number; descricao: [number, number]; max: number };
  itens: ItemSeo[];
}

async function pedirJson(url: string, metodo: string, corpo?: unknown): Promise<Response> {
  const r = await fetch(url, {
    method: metodo,
    headers: corpo === undefined ? undefined : { "Content-Type": "application/json" },
    body: corpo === undefined ? undefined : JSON.stringify(corpo),
    credentials: "same-origin",
  });
  if (r.status === 404) throw new NaoAutenticado();
  if (!r.ok) {
    let detalhe = `${r.status} ${r.statusText}`;
    try {
      const d = (await r.json()) as { detail?: string };
      if (typeof d.detail === "string") detalhe = d.detail;
    } catch {
      /* sem JSON */
    }
    throw new ErroEntrada(r.status, detalhe);
  }
  return r;
}

export interface RelatorioEstado {
  ativo: boolean;
  tem_chave: boolean;
  destinos: string[];
  fuso: string;
  persistente: boolean;
  ultimo: { dia: string; enviado: number } | null;
  erro: string;
  erro_em: number | null;
  /** Os resumos semanal (segunda-feira) e mensal (dia 1) estão ligados. */
  periodicos: boolean;
  ultimo_semana: { dia: string; enviado: number } | null;
  ultimo_mes: { dia: string; enviado: number } | null;
  alertas: {
    ativo: boolean;
    espera_h: number;
    regras: { chave: string; texto: string }[];
    /** Quando se avisou de cada condição pela última vez (segundos desde 1970), ou null. */
    ultimos: Record<string, number | null>;
    erro: string;
  };
}

export interface RelatorioPrevia {
  assunto: string;
  html: string;
  texto: string;
  dia: string;
  alertas: number;
}

export interface QuotasEstado {
  render: {
    mes: string;
    gastas: number;
    limite: number;
    pct: number;
    /** Horas até ao fim do mês ao ritmo atual (null até haver um dia de dados). */
    projecao: number | null;
    horas_do_mes: number;
    decorridas: number;
    persistente: boolean;
    /** Só há amostras desde este instante (o mês já ia a meio): o que é anterior não se contou. */
    dados_desde: number | null;
  };
  neon: { total_mb: number; limite_mb: number; pct: number; tabelas: { nome: string; mb: number }[] } | null;
  avisos: string[];
}

export interface ChaveApi {
  id: string;
  nome: string;
  prefixo: string;
  criada: number;
  ativa: boolean;
  quota_dia: number;
  usados_hoje: number;
  lotes_hoje: number;
}

export interface ChaveCriada {
  id: string;
  nome: string;
  prefixo: string;
  quota_dia: number;
  /** A chave em claro: só aparece aqui, uma única vez. */
  chave: string;
}

/** A resposta a aprovar um pedido público: a chave levanta-a quem a pediu. Só um pedido antigo (sem código de levantamento) a traz aqui. */
export interface PedidoAprovado extends Partial<Pick<ChaveCriada, "id" | "prefixo" | "chave">> {
  nome: string;
  quota_dia: number;
  por_levantar: boolean;
}

export interface PedidoChaveApi {
  id: string;
  nome: string;
  /** Segundos desde 1970. */
  criado: number;
}

export interface ObjetivoDoDono {
  chave: string;
  rotulo: string;
  /** A meta por dia (pelo menos), ou null se não há. */
  meta: number | null;
  ontem: number;
  media7: number;
  dias_cumpridos: number;
  dias: number;
  atingido: boolean | null;
  pct: number | null;
}

export interface ObjetivosEstado {
  /** O último dia completo (`aaaa-mm-dd`), o que se avalia. */
  dia: string;
  kpis: ObjetivoDoDono[];
}

export interface AuditoriaItem {
  /** Segundos desde 1970. */
  ts: number;
  acao: string;
  /** A ação em português (ou o código, se não tiver tradução). */
  texto: string;
  papel: "admin" | "leitura" | string;
  detalhe: string;
}

export interface AuditoriaEstado {
  total: number;
  retencao_dias: number;
  persistente: boolean;
  itens: AuditoriaItem[];
}

export interface CopiaEstado {
  /** Ligada: há destino (BACKUP_S3_*) e base Postgres. */
  ativa: boolean;
  tem_s3: boolean;
  tem_bd: boolean;
  bucket: string;
  tabelas: string[];
  posicoes: number;
  ultimo: { dia: string; enviado: number } | null;
  ultimo_tamanho: number;
  erro: string;
  erro_em: number | null;
}

export interface CopiaFeita {
  chave: string;
  bytes: number;
  linhas: Record<string, number>;
}

export type TipoRelatorio = "dia" | "semana" | "mes";

const consultaRelatorio = (dia: string, tipo: TipoRelatorio) =>
  `tipo=${tipo}${dia ? `&dia=${encodeURIComponent(dia)}` : ""}`;

export const adminApi = {
  copia: () => ver<CopiaEstado>("/api/admin/copia"),
  async copiaFazer(): Promise<CopiaFeita> {
    return (await (await pedirJson("/api/admin/copia/fazer", "POST")).json()) as CopiaFeita;
  },
  auditoria: () => ver<AuditoriaEstado>("/api/admin/auditoria"),
  objetivos: () => ver<ObjetivosEstado>("/api/admin/objetivos"),
  async definirObjetivo(chave: string, meta: number | null): Promise<void> {
    await pedirJson("/api/admin/objetivos", "PUT", { chave, meta });
  },
  quotas: () => ver<QuotasEstado>("/api/admin/quotas"),
  chaves: () => ver<ChaveApi[]>("/api/admin/chaves"),
  async chaveCriar(nome: string, quota_dia: number): Promise<ChaveCriada> {
    return (await (await pedirJson("/api/admin/chaves", "POST", { nome, quota_dia })).json()) as ChaveCriada;
  },
  async chaveRevogar(id: string): Promise<void> {
    await pedirJson(`/api/admin/chaves/${encodeURIComponent(id)}`, "DELETE");
  },
  pedidosChave: () => ver<PedidoChaveApi[]>("/api/admin/pedidos-chave"),
  async pedidoChaveAprovar(id: string, quota_dia: number): Promise<PedidoAprovado> {
    return (await (
      await pedirJson(`/api/admin/pedidos-chave/${encodeURIComponent(id)}/aprovar`, "POST", { quota_dia })
    ).json()) as PedidoAprovado;
  },
  async pedidoChaveRecusar(id: string): Promise<void> {
    await pedirJson(`/api/admin/pedidos-chave/${encodeURIComponent(id)}/recusar`, "POST");
  },
  relatorio: () => ver<RelatorioEstado>("/api/admin/relatorio"),
  relatorioPrevia: (dia: string, tipo: TipoRelatorio = "dia") =>
    ver<RelatorioPrevia>(`/api/admin/relatorio/previa?${consultaRelatorio(dia, tipo)}`),
  async alertaTeste(): Promise<void> {
    await pedirJson("/api/admin/relatorio/alerta-teste", "POST");
  },
  async relatorioEnviar(dia: string, tipo: TipoRelatorio = "dia"): Promise<void> {
    await pedirJson(`/api/admin/relatorio/enviar?${consultaRelatorio(dia, tipo)}`, "POST");
  },
  seoVer: (lingua: string) => ver<VistaSeo>(`/api/admin/seo?lingua=${encodeURIComponent(lingua)}`),
  async seoGuardar(chave: string, lingua: string, valor: string): Promise<string> {
    const r = await pedirJson("/api/admin/seo", "PUT", { chave, lingua, valor });
    return ((await r.json()) as { valor: string }).valor;
  },
  async seoRepor(chave: string, lingua: string): Promise<void> {
    await pedirJson(
      `/api/admin/seo?chave=${encodeURIComponent(chave)}&lingua=${encodeURIComponent(lingua)}`,
      "DELETE",
    );
  },
  /** Os comentários como o dono os vê: só o país, o texto, o estado e se os pode citar (`estado` filtra por um deles). */
  comentarios: (estado: EstadoComentario | "" = "") =>
    ver<ComentariosDoDono>(`/api/admin/comentarios${estado ? `?estado=${estado}` : ""}`),
  async comentarioEstado(id: string, estado: EstadoComentario): Promise<void> {
    await pedirJson(`/api/admin/comentarios/${encodeURIComponent(id)}`, "PATCH", { estado });
  },
  async comentariosLidos(): Promise<void> {
    await pedirJson("/api/admin/comentarios/lidos", "POST");
  },
  async comentarioNaoCitar(id: string): Promise<void> {
    await pedirJson(`/api/admin/comentarios/${encodeURIComponent(id)}/nao-citar`, "POST");
  },
  async apagarComentario(id: string): Promise<void> {
    await pedirJson(`/api/admin/comentarios/${encodeURIComponent(id)}`, "DELETE");
  },
  estado: () => ver<Estado>("/api/admin/estado"),
  erros: (intervalo: string) =>
    ver<LivroErros>(`/api/admin/erros?intervalo=${encodeURIComponent(intervalo)}`),
  /** Tudo o que está na base, dia a dia; os dias são os do fuso deste browser. */
  evolucao: (dias: number) =>
    ver<Evolucao>(`/api/admin/evolucao?dias=${dias}&fuso=${-new Date().getTimezoneOffset()}`),
  dados: (intervalo: string) => ver<Dados>(`/api/admin/dados?intervalo=${encodeURIComponent(intervalo)}`),
  async entrar(token: string): Promise<void> {
    const r = await fetch("/api/admin/entrar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ token }),
      credentials: "same-origin",
    });
    if (r.ok) return;
    let detalhe = "Não foi possível entrar.";
    try {
      const d = (await r.json()) as { detail?: string };
      if (typeof d.detail === "string") detalhe = d.detail;
    } catch {
      /* sem JSON */
    }
    throw new ErroEntrada(r.status, detalhe);
  },
  async sair(): Promise<void> {
    await fetch("/api/admin/sair", { method: "POST", credentials: "same-origin" });
  },
};
