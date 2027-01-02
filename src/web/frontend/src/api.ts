// Cliente da API FastAPI (src/web). Os tipos espelham os modelos Pydantic de src/web/modelos.py.
// Todos os textos que o utilizador le vem do servidor ja traduzidos, na lingua do cabecalho X-Lingua.
export interface Lingua {
  codigo: string;
  nome: string;
}
export interface Linguas {
  por_defeito: string;
  linguas: Lingua[];
}
export interface Textos {
  lingua: string;
  textos: Record<string, string>;
}
export interface Saude {
  estado: string;
  versao: string;
}

export type Cor = "suave" | "ok" | "aviso" | "erro";

export interface Ficheiro {
  nome: string;
  estado: "vazio" | "precisa" | "ok" | "erro";
  texto: string;
  detalhe: string;
}
export interface InfoTemplate {
  n_campos: number;
  primeiro: string;
  ultimo: string;
  digitos: number;
  tem_folha: boolean;
  /** O modelo tem um sítio para o código de barras (desenhos da galeria e etiquetas numeradas). */
  tem_barras?: boolean;
  /** Onde começar a pôr o texto de cada bilhete (x e y, em %); vazio = não se percebe onde acaba cada bilhete. */
  textos?: number[];
}
export interface PreviaInfo {
  n: number;
  titulo: string;
  url: string;
  /** O logótipo ou o QR por cima de um número ("" = nada): só avisa, pode gerar-se na mesma. */
  aviso: string;
}
export interface EntregaInfo {
  tipo: "pdf" | "zip";
  nome: string;
  ficheiros: string[];
  total: number;
  url: string;
}
export type EstadoTrabalho = "livre" | "a_gerar" | "a_cancelar" | "ok" | "erros" | "cancelado" | "falhou";
export interface Trabalho {
  estado: EstadoTrabalho;
  texto: string;
  cor: Cor;
  feitas: number;
  total: number;
  registo: string[];
  proximo: number;
  erro: string;
  entrega: EntregaInfo | null;
}
export interface Sessao {
  sessao: string;
  template: Ficheiro;
  algarismos: Ficheiro;
  info: InfoTemplate | null;
  pronto: boolean;
  tem_modelo: boolean;
  modelo_url: string;
  previa: PreviaInfo | null;
  avisos: string[];
  /** O nome do logótipo carregado ("" = nenhum). */
  logotipo: string;
  /** Segundos até a sessão expirar por inatividade (issue #238). */
  expira_em: number;
  trabalho: Trabalho;
}

/** O que o utilizador escreveu nos cartoes 3 e 4 e no painel da folha. */
export interface Campos {
  nome: string;
  inicio: string;
  fim: string;
  digitos: string;
  modo: "varios" | "unico";
  max_ficheiro: string;
  papel: string;
  margem: string;
  porfolha: string;
  /** Prefixo («A-») ou séries («A-, B-, C-»); vazio = sem prefixo. */
  prefixos: string;
  /** Números ou intervalos que nunca se imprimem («13, 100-110»). */
  saltar: string;
  /** De quanto em quanto se conta a partir do primeiro número («2»: 0001, 0003, 0005…). */
  passo: string;
  /** Texto depois dos algarismos («-A»), igual em todas as séries. */
  sufixo: string;
  /** O texto do verso de cada bilhete; vazio = sem verso. */
  verso: string;
  /** «1» = uma cor para cada série. */
  cor_serie: string;
  /** «1» = por pilha: cada posição da folha com números seguidos de folha em folha; vazio = folha a folha. */
  por_pilha: string;
  /** «1» = marcas de corte nas margens da folha (só templates de uma rifa). */
  marcas: string;
  /** Um id de `formulario.PICOTADAS`; vazio = folha para cortar. */
  picotada: string;
  /** Correção da impressora em mm, para a direita e para baixo (só com folha picotada). */
  desvio_x: string;
  desvio_y: string;
  /** Onde fica o logótipo em cada rifa: se | sd | ie | id. */
  logo_posicao: string;
  /** Altura do logótipo em % da rifa (10 a 40). */
  logo_tamanho: string;
  /** «#RRGGBB»: a cor dos números; vazio = a do template. */
  cor_numeros: string;
  /** «1» = um QR de verificação em cada rifa (só templates de uma rifa e com a chave configurada no servidor). */
  qr: string;
  qr_posicao: string;
  qr_tamanho: string;
  /** O identificador da rifa que vai no código do QR («K7QM-2XWP», `identificador.ts`); vazio = sem identificador. */
  qr_id: string;
  /** «1» = um código de barras Code 128 com o número (só modelos com sítio para ele: `InfoTemplate.tem_barras`). */
  barras: string;
  /** «1» = o endereço do site no rodapé de cada rifa (só templates de uma rifa). */
  assinatura: string;
  /** O preço de cada bilhete, como a pessoa o escreveu: só para a conta do resumo. */
  preco: string;
}
/** O código do servidor de «Os meus guardados» (guardados.ts): só opções, nunca ficheiros nem o texto do verso (pode ter contactos) - espelha web.modelos.GuardadoCampos. */
export interface GuardadoCampos {
  nome: string;
  inicio: string;
  fim: string;
  digitos: string;
  modo: "varios" | "unico";
  por_ficheiro: string;
  papel: string;
  margem: string;
  prefixos: string;
  saltar: string;
  cor_serie: string;
  cor_numeros: string;
  por_pilha?: string;
  passo?: string;
  sufixo?: string;
  nome_saida: string;
  porfolha?: string;
  marcas?: string;
  picotada?: string;
  logo_posicao?: string;
  logo_tamanho?: string;
  qr?: string;
  qr_posicao?: string;
  qr_tamanho?: string;
  qr_id?: string;
  barras?: string;
  assinatura?: string;
  preco?: string;
}
export interface GuardadoCodigo {
  codigo: string;
}
export interface GuardadoObtido {
  nome: string;
  opcoes: Record<string, string>;
}
export interface FolhaInfo {
  ativa: boolean;
  texto: string;
  aviso: boolean;
  erro: boolean;
  n: number;
  maximo: number;
  /** o campo a corrigir («margem» ou «porfolha»), quando `erro` */
  campo?: string;
}
export interface Calculo {
  folha: FolhaInfo | null;
  /** o nome da rifa perde letras na página do QR (#555) */
  qr_aviso?: string;
  /** `campo`: o que tem de ser corrigido (o texto diz porquê); vazio = nenhum. */
  resumo: { texto: string; aviso: boolean; max_ativo: boolean; campo: keyof Campos | "" };
  /** Quanto se angaria se todos os bilhetes forem vendidos (`texto`), porque não se percebeu o preço (`erro`), e um preço de `exemplo`. */
  receita: { texto: string; erro: string; exemplo: string };
  /** #507: a lista tem mais ou menos linhas do que os bilhetes; `ate` = o «Até» com que cada linha dá um bilhete. */
  lista?: { texto: string; ate: string } | null;
  confirmar: string;
}

/** #507: um texto em cada bilhete. São nomes de pessoas: nunca vão em `Campos` (que se guarda e se partilha) nem ficam no browser depois de recarregar. */
export interface PedidoTextos {
  /** O número da linha na folha de cálculo e o texto. */
  textos: [number, string][];
  textos_x: number;
  textos_y: number;
  textos_tamanho: number;
}

/** O vale de fichas (`core/vales.py`): o desenho da galeria, os textos, o nome da moeda (singular e plural) e quantas unidades vale cada vale. */
export interface PedidoVale {
  desenho: string;
  titulo: string;
  organizacao: string;
  moeda: string;
  moeda_plural: string;
  quantidade: number;
  nota: string;
}

/** O corpo de `POST /api/etiquetas/previa.png` e `/api/sessoes/{id}/etiquetas` (B8, `core/etiquetas.py::Numerada`). */
export interface PedidoNumeradas {
  /** Um dos formatos sugeridos («65x35»…) ou «livre» (com a largura e a altura em mm). */
  formato: string;
  largura_mm: number;
  altura_mm: number;
  estilo: "moldura" | "faixa" | "simples";
  titulo: string;
  texto: string;
  cor: string;
  /** Deixar por baixo do número o sítio do código de barras. */
  barras?: boolean;
}

/** A pré-visualização de uma etiqueta numerada e quantas cabem numa A4 (cabeçalho `X-Por-Folha`). */
export interface PreviaNumeradas {
  imagem: Blob;
  porFolha: number;
  /** Há sítio para o código de barras nesta etiqueta (cabeçalho `X-Barras`). */
  cabemBarras: boolean;
}

/** Um dia do calendário de atividades (`core/calendario_atividades.py`): um dia da semana (0 = segunda … 6 = domingo) ou uma data `aaaa-mm-dd`.
 * `conta = false` marca um feriado ou interrupção dentro de uma série de datas: aparece em branco, sem atividades. */
export interface DiaCalendario {
  semana: number;
  data: string;
  titulo: string;
  conta: boolean;
}
/** Uma atividade: `dias` são os índices de `PedidoCalendario.dias` em que acontece. Em vez de `inicio`/`fim`, pode ter só `periodo`
 * (`"manha"` ou `"tarde"`, como um horário de interrupção letiva) — as duas coisas são alternativas. */
export interface AtividadeCalendario {
  nome: string;
  inicio: string;
  fim: string;
  local: string;
  dias: number[];
  destaque: boolean;
  periodo: string;
}
/** O corpo de `POST /api/calendario/{previa.png,pdf}`: nada se guarda, os textos só entram no ficheiro que se desenha. */
export interface PedidoCalendario {
  dias: DiaCalendario[];
  atividades: AtividadeCalendario[];
  titulo: string;
  subtitulo: string;
  rodape: string;
  desenho: string;
  cores: string[];
  formato: string;
  orientacao: string;
  disposicao: string;
  mostrar_fim: boolean;
  mostrar_local: boolean;
  domingo_primeiro: boolean;
}

/** O corpo de `POST /api/cartela/{previa.png,pdf}` (`core/cartela.py`): nada se guarda, os textos só entram na folha que se desenha. */
export interface PedidoCartela {
  titulo: string;
  premio: string;
  preco: string;
  data: string;
  inicio: 0 | 1;
}

/** O corpo de `POST /api/crachas/{previa.png,pdf}` (`core/crachas.py`): os nomes só entram no ficheiro que se desenha, nada se guarda. */
export interface PedidoCrachas {
  tipo: "cracha" | "certificado" | "mesa";
  nomes: string;
  evento: string;
  texto: string;
  frase: string;
  data: string;
}

/** O corpo de `POST /api/bingo/{previa.png,pdf}` (`core/bingo.py`). Os cartões saem só do `codigo`; nada se guarda no servidor. */
export interface PedidoBingo {
  tipo: "75" | "90" | "palavras";
  palavras: string;
  tamanho: number;
  quantos: number;
  por_folha: number;
  evento: string;
  codigo: string;
}

/** O corpo de `POST /api/organizacao/{previa.png,pdf}` (`core/organizacao.py`): o que se escreve só entra no ficheiro que se desenha, nada se guarda. */
export interface PedidoOrganizacao {
  tipo: "presencas" | "tarefas" | "leva";
  evento: string;
  data: string;
  linhas: string[][];
  em_branco: boolean;
}

/** O catálogo do cartaz (`GET /api/cartaz/catalogo`): os desenhos (e as suas três cores), os formatos, os lugares do logótipo e os limites de cada campo. */
export interface CartazCatalogo {
  desenhos: { id: string; nome: string; cores: string[] }[];
  formatos: string[];
  logo_lugares: string[];
  limites: {
    titulo: number;
    subtitulo: number;
    data_hora: number;
    local: number;
    linha: number;
    linhas: number;
    hora: number;
    atividade: number;
    programa: number;
    legenda_link: number;
    link: number;
  };
}
/** Uma linha do programa estruturado do cartaz (`core.cartaz.ItemPrograma`): a hora (texto livre curto) e a atividade. */
export interface ItemProgramaCartaz {
  hora: string;
  atividade: string;
}
/** O corpo de `POST /api/cartaz/{previa.png,pdf,png,agenda.ics}` (B10, `core/cartaz.py`): nada se guarda, os textos só entram no ficheiro que se desenha. */
export interface PedidoCartaz {
  titulo: string;
  subtitulo: string;
  data_hora: string;
  local: string;
  programa: ItemProgramaCartaz[];
  linhas: string[];
  desenho: string;
  formato: string;
  /** As cores que a pessoa mudou (principal, destaque, papel; vazio = a do desenho). */
  cores: string[];
  /** O logótipo (`data:image/…`, já reduzido): só vai no pedido. */
  logotipo?: string;
  logo_lugar?: string;
  link: string;
  link_legenda: string;
  /** A imagem de fundo própria (`data:image/…`, já reduzida): como o logótipo, nunca se guarda, só vai no pedido. */
  fundo?: string;
  /** Só para o ficheiro da agenda (#517): AAAA-MM-DD e HH:MM. Não se desenham no cartaz. */
  data?: string;
  hora_inicio?: string;
  hora_fim?: string;
}
/** O pedido do `.ics`: o cartaz e os minutos a leste de UTC no começo e no fim (`agenda.ts`). */
export interface PedidoAgenda extends PedidoCartaz {
  desvio_inicio: number;
  desvio_fim: number;
}

export interface DadosGaleria {
  desenho: string;
  titulo: string;
  organizacao: string;
  premios: string[];
  data: string;
  preco: string;
  autorizacao: string;
  tamanho: string;
}

export interface EntradaChangelog {
  versao: string;
  data: string;
  seccoes: { titulo: string; itens: string[] }[];
  /** O resumo curto da versão (opcional), com ligações internas `[rótulo](/caminho)`. */
  resumo?: string[];
}

export interface PaginaDeTexto {
  titulo: string;
  aviso: string;
  seccoes: { titulo: string; paragrafos: string[] }[];
  ligacoes: { para: string; texto: string }[];
}
export interface MetodoDoSorteio {
  titulo: string;
  intro: string;
  dados: string;
  linguagem: string;
  passos: string[];
  exemplo: string;
  codigo: string;
  ligacao: string;
}
export interface GuiaDeTexto {
  titulo: string;
  intro: string;
  /** O texto leva marcadores `{id}` ou `{id:rótulo}` para as `ligacoes`. */
  passos: { titulo: string; texto: string }[];
  ligacoes?: Record<string, { nome: string; caminho: string }>;
  dicas: string[];
  fim: string;
  /** Só no guia do sorteio: a descrição do método para juntar ao pedido de autorização (#310). */
  metodo?: MetodoDoSorteio | null;
  data_modificacao: string;
  frase_limite: string;
  /** Só no guia «quantos»: quantos bilhetes cabem numa folha A4 (valores do motor). */
  tabela?: {
    pergunta: string;
    cabecalho: string[];
    linhas: string[][];
    exemplo: string;
    nota: string;
  } | null;
}
/** Um guia «como fazer» na lista (o índice e as ligações entre guias): o título e o resumo na língua escolhida. */
export interface GuiaNaLista {
  nome: string;
  caminho: string;
  titulo: string;
  resumo: string;
}
/** Um artigo do blog (B9) na lista (o índice `/blog`): o título e o resumo na língua escolhida. */
export interface ArtigoNaListaBlog {
  nome: string;
  caminho: string;
  titulo: string;
  resumo: string;
}
/** Um artigo do blog (B9) por inteiro: o texto por secções (com os marcadores das `ligacoes`), o vídeo e os guias relacionados. */
export interface ArtigoBlog {
  titulo: string;
  resumo: string;
  seccoes: { titulo: string; paragrafos: string[]; lista: string[] }[];
  video_id: string;
  ligacoes: NonNullable<GuiaDeTexto["ligacoes"]>;
  guias: { caminho: string; titulo: string }[];
}
/** O glossário de termos da rifa na língua escolhida (`GET /api/glossario`). */
export interface GlossarioDeTermos {
  titulo: string;
  intro: string;
  termos: { termo: string; definicao: string }[];
}
/** Uma pergunta frequente (`/perguntas-frequentes`), já na língua escolhida e com os limites do serviço preenchidos. */
export interface PerguntaFrequente {
  pergunta: string;
  resposta: string;
  fonte?: { para: string; texto: string } | null;
  /** Âncora (`/perguntas-frequentes#<id>`), só nas perguntas a que se liga. */
  id?: string;
}
/** O catálogo do preçário na língua escolhida (`GET /api/precario/catalogo`): artigos por categoria (com o código do emoji que é a imagem), ocasiões, desenhos, moedas e países. */
export interface PrecarioCatalogo {
  categorias: {
    id: string;
    nome: string;
    artigos: { id: string; nome: string; emoji: string; icones: string[] }[];
  }[];
  /** Os artigos que a língua não oferece: não se escolhem, mas um combo que já os tem continua. */
  fora?: { id: string; nome: string; emoji: string; categoria: string }[];
  ocasioes: {
    id: string;
    nome: string;
    /** o nome com que o PDF o consegue escrever (em hindi, o inglês) */
    titulo?: string;
    desenho: string;
    artigos: string[];
    meses: number[];
  }[];
  /** os textos com que o calendário de atividades abre, com letra para o PDF */
  textos_pdf?: Record<string, string>;
  sugerida: string;
  /** Os desenhos e as suas três cores (principal, destaque, papel) como `#rrggbb`. */
  desenhos: { id: string; nome: string; cores: string[] }[];
  moedas: { codigo: string; simbolo: string; decimais: number }[];
  paises: Record<string, string>;
  pais: string;
  moeda: string;
  limites: {
    linhas: number;
    titulo: number;
    subtitulo: number;
    rodape: number;
    nome: number;
    moeda_inventada: number;
  };
  formatos: string[];
  logo_lugares: string[];
}
/** O corpo de `POST /api/precario/{previa.png,pdf,imagem.png}`: os preços vão como o utilizador os escreveu (o servidor lê-os na língua do pedido). */
export interface PedidoPrecario {
  linhas: {
    artigo: string;
    nome: string;
    preco: string;
    preco2?: string;
    foto?: string;
    combo?: string[];
    categoria: string;
    emoji: string;
  }[];
  titulo: string;
  subtitulo: string;
  rodape: string;
  desenho: string;
  formato: string;
  orientacao: string;
  colunas: number;
  imagens: boolean;
  tamanhos?: boolean;
  rotulos?: string[];
  /** As cores que a pessoa mudou (principal, destaque, papel; vazio = a do desenho). */
  cores?: string[];
  /** O logótipo (`data:image/…`, já reduzido): só vai no pedido. */
  logotipo?: string;
  logo_lugar?: string;
  moeda: { codigo?: string; nome?: string; antes?: boolean; decimais?: number };
}
/** O corpo de `POST /api/precario/etiquetas.pdf` e `…/etiquetas-previa.png`: o preçário, a zona de levantamento de cada secção e as cópias de cada artigo. */
export interface PedidoEtiquetas {
  precario: PedidoPrecario;
  zonas: Record<string, string>;
  copias: number;
  preco: boolean;
}
/** O corpo de `POST /api/cartao-vencedor.pdf` (B11.4): o prémio, o número sorteado, o desenho da galeria e, para o QR de
 * verificação, o nome do evento (vazio = sem QR). */
export interface PedidoCartaoVencedor {
  premio: string;
  numero: string;
  desenho?: string;
  evento?: string;
  identificador?: string;
}
export interface ComentarioPublico {
  id: string;
  /** Segundos desde 1970. */
  criado: number;
  anonimo: boolean;
  /** O nome que a pessoa escolheu mostrar (vazio: anónimo, ou o `visitante`). */
  nome: string;
  /** Sem nome e sem anonimato: o número de «Visitante n.º …» (0 = não se aplica). */
  visitante: number;
  texto: string;
}
/** O que se envia ao deixar um comentário. `site` é o campo-isco. */
export interface NovoComentario {
  texto: string;
  anonimo: boolean;
  nome: string;
  /** A autorização para o citar fora da página «Comentários», e o tipo de organização que só vai com ela. */
  citar: boolean;
  organizacao: string;
  site: string;
}

export interface ListaComentarios {
  total: number;
  itens: ComentarioPublico[];
  /** Vazio = não há mais comentários; senão passa-se em `antes` para pedir os seguintes. */
  seguinte: string;
}

export interface Publico {
  donativo_url: string;
  contacto: boolean;
  /** O servidor tem a chave que assina os QR dos bilhetes. */
  qr: boolean;
  /** Identificador da AdSense (ca-pub-…): vazio = sem anúncios. */
  anuncios_cliente: string;
  /** Bloco de anúncios: vazio = o script carrega-se mas não se mostra nenhum bloco. */
  anuncios_slot: string;
  /** O editor pode partilhar desenhos por ligação (o servidor tem base de dados). */
  partilha_editor: boolean;
  /** «Reportar problema» está ligado ao GitHub do projeto. */
  problemas: boolean;
  /** Nome de quem gere o serviço (o mesmo dos Termos/Privacidade); vazio = não mostrar quem o faz em «Acerca de». */
  responsavel: string;
  /** Quantos números, no máximo, num pedido de geração (`MAX_NUMEROS`). */
  max_numeros: number;
}

export interface Imagem {
  url: string;
  largura: number | null;
}
export interface Topico {
  menu: string;
  titulo: string;
  texto: string;
  imagens: Imagem[];
  video?: string; // o vídeo da funcionalidade (só os tópicos das funcionalidades o têm)
}
export interface Tutorial {
  topicos: Topico[];
  video: string;
}

/** Erro devolvido pelo servidor, com texto pronto a mostrar. `tipo`: «aviso» (o utilizador pode corrigir) ou «erro». */
export class ErroApi extends Error {
  constructor(
    readonly estado: number,
    mensagem: string,
    readonly tipo: "aviso" | "erro" = "erro",
  ) {
    super(mensagem);
  }
}

/** Não houve resposta do nosso servidor: sem rede, a reiniciar, ou respondeu outro por ele (um 502 do proxy, sem o nosso JSON). */
export class ErroRede extends Error {}

let linguaAtual = "";
export function definirLingua(lingua: string): void {
  linguaAtual = lingua;
}

// O tema visual escolhido: só vai ao servidor (cabeçalho X-Visual) para a estatística de que temas se usam; nunca muda nada.
let visualAtual = "";
export function definirVisual(visual: string): void {
  visualAtual = visual;
}

interface Opcoes {
  /** Devolve o corpo como Blob (descarregar um ficheiro) em vez de JSON. */
  bruto?: boolean;
  json?: unknown;
  ficheiro?: File;
  sinal?: AbortSignal;
  /** Chamado com a resposta (já certa) antes de ler o corpo: para quem precisa de um cabeçalho (p.ex. `X-Por-Folha`). */
  aoResponder?: (r: Response) => void;
}

async function pedir<T>(metodo: string, url: string, opcoes: Opcoes = {}): Promise<T> {
  const cabecalhos: Record<string, string> = {};
  if (linguaAtual) cabecalhos["X-Lingua"] = linguaAtual;
  if (visualAtual) cabecalhos["X-Visual"] = visualAtual;
  let corpo: BodyInit | undefined;
  if (opcoes.json !== undefined) {
    cabecalhos["Content-Type"] = "application/json";
    corpo = JSON.stringify(opcoes.json);
  } else if (opcoes.ficheiro) {
    cabecalhos["Content-Type"] = "application/octet-stream";
    cabecalhos["X-Nome"] = encodeURIComponent(opcoes.ficheiro.name);
    corpo = opcoes.ficheiro; // o corpo vai em bruto (sem multipart): o servidor corta-o ao tamanho maximo
  }
  let r: Response;
  try {
    r = await fetch(url, { method: metodo, headers: cabecalhos, body: corpo, signal: opcoes.sinal });
  } catch (e) {
    if (e instanceof DOMException && e.name === "AbortError") throw e;
    throw new ErroRede();
  }
  if (!r.ok) {
    let detalhe = "";
    let tipo: "aviso" | "erro" = "erro";
    try {
      const d = (await r.json()) as { detail?: unknown; tipo?: "aviso" | "erro" };
      if (typeof d.detail === "string") detalhe = d.detail;
      if (d.tipo === "aviso" || d.tipo === "erro") tipo = d.tipo;
    } catch {
      /* resposta sem JSON (p.ex. um erro do proxy) */
    }
    if (!detalhe) throw new ErroRede(); // sem texto do servidor não há nada de útil para mostrar («Bad Gateway», ou vazio em HTTP/2)
    throw new ErroApi(r.status, detalhe, tipo);
  }
  opcoes.aoResponder?.(r);
  if (r.status === 204) return undefined as T;
  try {
    return (opcoes.bruto ? await r.blob() : await r.json()) as T;
  } catch (e) {
    if (e instanceof DOMException && e.name === "AbortError") throw e;
    throw new ErroRede(); // a ligação caiu a meio do corpo
  }
}

const nomeDaDescarga = (r: Response): string =>
  decodeURIComponent(/filename\*=UTF-8''([^;]+)/.exec(r.headers.get("Content-Disposition") ?? "")?.[1] ?? "");

/** O template ou os algarismos que a sessão tem, com o nome que lá têm; `null` se ela não tem nenhum que sirva. */
async function ficheiroDaSessao(id: string, qual: "template" | "algarismos"): Promise<File | null> {
  let nome = qual as string;
  const b = await pedir<Blob | undefined>("GET", `${s(id)}/ficheiro/${qual}`, {
    bruto: true,
    aoResponder: (r) => {
      nome = nomeDaDescarga(r) || nome;
    },
  });
  return b ? new File([await b.arrayBuffer()], nome, { type: b.type }) : null;
}

// O catálogo do preçário pedido antes de a página existir (enquanto o ficheiro `Precario-*.js` ainda vem a caminho): `precarioCatalogo` usa-o
// uma vez, se for do mesmo mês e da mesma língua.
let adiantado: { chave: string; pedido: Promise<PrecarioCatalogo> } | null = null;
const pedirCatalogo = (mes: number) => pedir<PrecarioCatalogo>("GET", `/api/precario/catalogo?mes=${mes}`);
export const mesAtual = () => new Date().getMonth() + 1;

export function adiantarCatalogo(): void {
  const mes = mesAtual();
  const pedido = pedirCatalogo(mes);
  pedido.catch(() => undefined); // a falha trata-a quem o usar
  adiantado = { chave: `${linguaAtual}|${mes}`, pedido };
}

const s = (id: string) => `/api/sessoes/${encodeURIComponent(id)}`;

export const api = {
  saude: () => pedir<Saude>("GET", "/health"),
  linguas: () => pedir<Linguas>("GET", "/api/linguas"),
  textos: (lingua: string) => pedir<Textos>("GET", `/api/textos/${encodeURIComponent(lingua)}`),
  tutorial: () => pedir<Tutorial>("GET", "/api/tutorial"),
  /** O PNG de um desenho da galeria com estes textos (`t`, `o`, os prémios, de 3 a 10, em `p` repetido, `d`, o preço em `v` e o n.º da autorização em `a`). */
  galeriaPrevia: (
    p: {
      desenho: string;
      t: string;
      o: string;
      p: string[];
      d: string;
      v: string;
      a: string;
      tamanho: string;
    },
    sinal?: AbortSignal,
  ) => {
    const q = new URLSearchParams({
      desenho: p.desenho,
      t: p.t,
      o: p.o,
      d: p.d,
      v: p.v,
      a: p.a,
      tamanho: p.tamanho,
    });
    for (const premio of p.p) q.append("p", premio);
    return pedir<Blob>("GET", `/api/galeria/previa.png?${q.toString()}`, { bruto: true, sinal });
  },
  logotipo: (id: string, ficheiro: File) => pedir<Sessao>("PUT", `${s(id)}/logotipo`, { ficheiro }),
  removerLogotipo: (id: string) => pedir<Sessao>("DELETE", `${s(id)}/logotipo`),
  usarGaleria: (id: string, dados: DadosGaleria) =>
    pedir<Sessao>("POST", `${s(id)}/galeria`, { json: dados }),
  /** «Usar este template» do editor: o servidor desenha o PDF do desenho e cria o template e os algarismos na sessão. */
  /** Partilha o desenho (sem imagens) por ligação: devolve o id de `/editor?d=<id>`. Só existe com base de dados (`Publico.partilha_editor`). */
  partilharEditor: (desenho: unknown) =>
    pedir<{ id: string }>("POST", "/api/editor/partilhar", { json: desenho }),
  desenhoPartilhado: (id: string) =>
    pedir<{ desenho: unknown; sem_imagens: boolean }>(
      "GET",
      `/api/editor/partilha/${encodeURIComponent(id)}`,
    ),
  /** Partilha o preçário por ligação (`/precario?p=<id>`). Só existe com base de dados (`Publico.partilha_editor`). */
  partilharPrecario: (p: PedidoPrecario) =>
    pedir<{ id: string }>("POST", "/api/precario/partilhar", { json: p }),
  /** O preçário partilhado: o formato de `core.precario.para_dict` (preços em milésimos). */
  precarioPartilhado: (id: string) =>
    pedir<{ precario: unknown }>("GET", `/api/precario/partilha/${encodeURIComponent(id)}`),
  /** O PNG do vale com estes textos (só se desenha). */
  valesPrevia: (p: PedidoVale, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/vales/previa.png", { json: p, bruto: true, sinal }),
  /** «Criar vales numerados»: o servidor desenha o template do vale e os algarismos na sessão. */
  usarVales: (id: string, p: PedidoVale) => pedir<Sessao>("POST", `${s(id)}/vales`, { json: p }),
  etiquetasPrevia: async (p: PedidoNumeradas, sinal?: AbortSignal): Promise<PreviaNumeradas> => {
    let porFolha = 0;
    let cabemBarras = false;
    const imagem = await pedir<Blob>("POST", "/api/etiquetas/previa.png", {
      json: p,
      bruto: true,
      sinal,
      aoResponder: (r) => {
        porFolha = Number.parseInt(r.headers.get("X-Por-Folha") ?? "0", 10) || 0;
        cabemBarras = r.headers.get("X-Barras") === "1";
      },
    });
    return { imagem, porFolha, cabemBarras };
  },
  /** «Usar estas etiquetas»: o servidor desenha o template da etiqueta e os algarismos na sessão. */
  usarEtiquetas: (id: string, p: PedidoNumeradas) => pedir<Sessao>("POST", `${s(id)}/etiquetas`, { json: p }),
  usarEditor: (id: string, desenho: unknown) => pedir<Sessao>("POST", `${s(id)}/editor`, { json: desenho }),
  /** B11.6: a ficha de encomenda para a gráfica (quantidade, páginas, tamanho, cor, acabamento) do pedido na sessão. */
  /** #505: a página de teste da folha picotada escolhida, com o desvio escrito. */
  folhaDeTestePdf: (id: string, campos: Campos) =>
    pedir<Blob>("POST", `${s(id)}/folha-de-teste.pdf`, { json: campos, bruto: true }),
  fichaEncomendaPdf: (id: string, campos: Campos) =>
    pedir<Blob>("POST", `${s(id)}/ficha-encomenda.pdf`, { json: campos, bruto: true }),
  /** A lista de bilhetes em CSV e a folha de controlo em PDF do pedido que está no formulário. */
  listaCsv: (campos: Campos) => pedir<Blob>("POST", "/api/exportar/lista.csv", { json: campos, bruto: true }),
  folhaDeControlo: (campos: Campos) =>
    pedir<Blob>("POST", "/api/exportar/controlo.pdf", { json: campos, bruto: true }),
  /** A folha de entrega dos blocos aos vendedores (PDF); o servidor valida os bilhetes por bloco. */
  folhaDeEntrega: (campos: Campos, porBloco: string) =>
    pedir<Blob>("POST", "/api/exportar/entrega.pdf", {
      json: { ...campos, por_bloco: porBloco },
      bruto: true,
    }),
  precarioCatalogo: (mes: number) => {
    const feito = adiantado?.chave === `${linguaAtual}|${mes}` ? adiantado.pedido : null;
    adiantado = null; // só uma vez: a seguir (outra língua, nova tentativa) pede-se mesmo
    return feito ?? pedirCatalogo(mes);
  },
  precarioPrevia: (p: PedidoPrecario, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/precario/previa.png", { json: p, bruto: true, sinal }),
  precarioPdf: (p: PedidoPrecario) => pedir<Blob>("POST", "/api/precario/pdf", { json: p, bruto: true }),
  precarioImagem: (p: PedidoPrecario) =>
    pedir<Blob>("POST", "/api/precario/imagem.png", { json: p, bruto: true }),
  precarioEtiquetasPdf: (p: PedidoEtiquetas) =>
    pedir<Blob>("POST", "/api/precario/etiquetas.pdf", { json: p, bruto: true }),
  precarioEtiquetasPrevia: (p: PedidoEtiquetas) =>
    pedir<Blob>("POST", "/api/precario/etiquetas-previa.png", { json: p, bruto: true }),
  calendarioPrevia: (p: PedidoCalendario, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/calendario/previa.png", { json: p, bruto: true, sinal }),
  cartaoVencedorPdf: (p: PedidoCartaoVencedor) =>
    pedir<Blob>("POST", "/api/cartao-vencedor.pdf", { json: p, bruto: true }),
  calendarioPdf: (p: PedidoCalendario) =>
    pedir<Blob>("POST", "/api/calendario/pdf", { json: p, bruto: true }),
  crachasPrevia: (p: PedidoCrachas, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/crachas/previa.png", { json: p, bruto: true, sinal }),
  crachasPdf: (p: PedidoCrachas) => pedir<Blob>("POST", "/api/crachas/pdf", { json: p, bruto: true }),
  bingoPrevia: (p: PedidoBingo, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/bingo/previa.png", { json: p, bruto: true, sinal }),
  bingoPdf: (p: PedidoBingo) => pedir<Blob>("POST", "/api/bingo/pdf", { json: p, bruto: true }),
  organizacaoPrevia: (p: PedidoOrganizacao, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/organizacao/previa.png", { json: p, bruto: true, sinal }),
  organizacaoPdf: (p: PedidoOrganizacao) =>
    pedir<Blob>("POST", "/api/organizacao/pdf", { json: p, bruto: true }),
  cartelaPrevia: (p: PedidoCartela, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/cartela/previa.png", { json: p, bruto: true, sinal }),
  cartelaPdf: (p: PedidoCartela) => pedir<Blob>("POST", "/api/cartela/pdf", { json: p, bruto: true }),
  cartazCatalogo: () => pedir<CartazCatalogo>("GET", "/api/cartaz/catalogo"),
  cartazPrevia: (p: PedidoCartaz, sinal?: AbortSignal) =>
    pedir<Blob>("POST", "/api/cartaz/previa.png", { json: p, bruto: true, sinal }),
  cartazPdf: (p: PedidoCartaz) => pedir<Blob>("POST", "/api/cartaz/pdf", { json: p, bruto: true }),
  cartazPng: (p: PedidoCartaz, forma?: "quadrada" | "vertical") =>
    pedir<Blob>("POST", forma ? `/api/cartaz/png?forma=${forma}` : "/api/cartaz/png", {
      json: p,
      bruto: true,
    }),
  cartazAgenda: (p: PedidoAgenda) => pedir<Blob>("POST", "/api/cartaz/agenda.ics", { json: p, bruto: true }),
  publico: () => pedir<Publico>("GET", "/api/publico"),
  comentarios: (antes = "") =>
    pedir<ListaComentarios>("GET", `/api/comentarios${antes ? `?antes=${encodeURIComponent(antes)}` : ""}`),
  comentar: (c: NovoComentario) => pedir<{ ok: boolean }>("POST", "/api/comentarios", { json: c }),
  reportarProblema: (p: {
    resumo: string;
    descricao: string;
    passos: string;
    tecnica: string;
    pagina: string;
    site: string;
  }) => pedir<{ numero: number }>("POST", "/api/problemas", { json: p }),
  guia: (nome: string) => pedir<GuiaDeTexto>("GET", `/api/guia/${encodeURIComponent(nome)}`),
  guias: () => pedir<{ guias: GuiaNaLista[]; frase_limite?: string }>("GET", "/api/guias"),
  blog: () => pedir<{ artigos: ArtigoNaListaBlog[] }>("GET", "/api/blog"),
  artigoBlog: (nome: string) => pedir<ArtigoBlog>("GET", `/api/blog/${encodeURIComponent(nome)}`),
  glossario: () => pedir<GlossarioDeTermos>("GET", "/api/glossario"),
  faq: () => pedir<{ perguntas: PerguntaFrequente[] }>("GET", "/api/faq"),
  titulos: () => pedir<{ titulos: Record<string, string> }>("GET", "/api/titulos"),
  pagina: (nome: string) => pedir<PaginaDeTexto>("GET", `/api/pagina/${encodeURIComponent(nome)}`),
  changelog: () => pedir<{ entradas: EntradaChangelog[] }>("GET", "/api/changelog"),
  criarSessao: () => pedir<Sessao>("POST", "/api/sessoes"),
  sessao: (id: string, desde = 0) => pedir<Sessao>("GET", `${s(id)}?desde=${desde}`),
  apagarSessao: (id: string) => pedir<void>("DELETE", s(id)),
  template: (id: string, ficheiro: File) => pedir<Sessao>("PUT", `${s(id)}/template`, { ficheiro }),
  algarismos: (id: string, ficheiro: File) => pedir<Sessao>("PUT", `${s(id)}/algarismos`, { ficheiro }),
  /** `linhas`: quantas tem a lista de textos (#507), se há uma; os textos não vão. */
  calcular: (id: string, campos: Campos, sinal?: AbortSignal, linhas = 0) =>
    pedir<Calculo>("POST", `${s(id)}/calcular`, {
      json: linhas ? { ...campos, textos_n: linhas } : campos,
      sinal,
    }),
  previa: (id: string, campos: Campos) => pedir<Sessao>("POST", `${s(id)}/previa`, { json: campos }),
  gerar: (id: string, campos: Campos) => pedir<Sessao>("POST", `${s(id)}/gerar`, { json: campos }),
  /** #507: a pré-visualização e os PDFs com um texto em cada bilhete vêm na própria resposta: o servidor não guarda nada. */
  previaTextos: async (id: string, campos: Campos, p: PedidoTextos): Promise<PreviaInfo> => {
    const r = await pedir<PreviaInfo>("POST", `${s(id)}/textos/previa`, { json: { ...campos, ...p } });
    const bytes = Uint8Array.from(atob(r.url.slice(r.url.indexOf(",") + 1)), (c) => c.charCodeAt(0));
    return { ...r, url: URL.createObjectURL(new Blob([bytes], { type: "image/png" })) };
  },
  gerarTextos: async (id: string, campos: Campos, p: PedidoTextos): Promise<EntregaInfo> => {
    let nome = "";
    const b = await pedir<Blob>("POST", `${s(id)}/textos/gerar`, {
      json: { ...campos, ...p },
      bruto: true,
      aoResponder: (r) => {
        nome = nomeDaDescarga(r);
      },
    });
    const tipo = nome.endsWith(".zip") ? "zip" : "pdf";
    return { tipo, nome, ficheiros: [nome], total: 1, url: URL.createObjectURL(b) };
  },
  ficheiroDaSessao,
  trabalho: (id: string, desde: number) => pedir<Trabalho>("GET", `${s(id)}/trabalho?desde=${desde}`),
  cancelar: (id: string) => pedir<Trabalho>("POST", `${s(id)}/cancelar`),
  /** Gera um código novo com estas opções (nunca ficheiros). 422 se o nome é inválido. */
  criarCodigoGuardado: (g: GuardadoCampos) =>
    pedir<GuardadoCodigo>("POST", "/api/guardados/codigo", { json: g }),
  /** As opções de um código de outro aparelho. 404 se o código é inválido ou já passou o prazo (90 dias). */
  obterCodigoGuardado: (codigo: string) =>
    pedir<GuardadoObtido>("GET", `/api/guardados/codigo/${encodeURIComponent(codigo)}`),
};
