"""Os JSON da API (modelos Pydantic) e o erro HTTP com texto pronto a mostrar. O frontend (src/api.ts) espelha estes tipos.

Todos os textos que o utilizador le vem ja traduzidos na lingua do pedido (cabecalho `X-Lingua`), a partir dos textos do `core`.
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from core import textos_bilhete
from core.guardados import MAX_NOME as _MAX_NOME_GUARDADO


class ErroApi(Exception):
    """Erro com texto traduzido para o utilizador. `tipo`: «aviso» (ele pode corrigir) ou «erro»."""

    def __init__(self, estado: int, texto: str, tipo: Literal["aviso", "erro"] = "erro"):
        super().__init__(texto)
        self.estado, self.texto, self.tipo = estado, texto, tipo


class Erro(BaseModel):
    detail: str
    tipo: Literal["aviso", "erro"] = "erro"


# ------------------------------------------------------------------ sessao
class Ficheiro(BaseModel):
    """O estado de um dos dois ficheiros carregados (template, algarismos)."""
    nome: str = ""
    estado: Literal["vazio", "precisa", "ok", "erro"] = "vazio"
    texto: str = ""
    detalhe: str = ""              # com estado «erro»: a mensagem completa (o `texto` e so a 1.a linha)


class InfoTemplate(BaseModel):
    n_campos: int                  # bilhetes por pagina
    primeiro: str
    ultimo: str
    digitos: int                   # algarismos do desenho (0001 -> 4): o valor sugerido
    tem_folha: bool                # template de uma so rifa: aparece o painel da folha
    tem_barras: bool = False       # o modelo tem um sitio para o codigo de barras (galeria e etiquetas numeradas)
    textos: list[int] = []         # onde comecar a por o texto de cada bilhete: x e y, em %; vazio se nao se percebe onde acaba cada um


class PreviaInfo(BaseModel):
    n: int                         # muda a cada pre-visualizacao (evita a cache do visor)
    titulo: str
    url: str
    aviso: str = ""                # o logotipo ou o QR por cima de um numero: avisa-se, mas pode gerar-se


class EntregaInfo(BaseModel):
    tipo: Literal["pdf", "zip"]
    nome: str
    ficheiros: list[str]
    total: int
    url: str


class TrabalhoEstado(BaseModel):
    estado: Literal["livre", "a_gerar", "a_cancelar", "ok", "erros", "cancelado", "falhou"] = "livre"
    texto: str = ""                # a linha de estado ja traduzida
    cor: Literal["suave", "ok", "aviso", "erro"] = "suave"
    feitas: int = 0
    total: int = 0
    registo: list[str] = []        # linhas novas do registo desde `desde`
    proximo: int = 0               # passar como `desde` no pedido seguinte
    erro: str = ""                 # com estado «falhou»: a mensagem
    entrega: EntregaInfo | None = None


class Sessao(BaseModel):
    sessao: str
    template: Ficheiro
    algarismos: Ficheiro
    info: InfoTemplate | None = None
    pronto: bool = False           # template e algarismos validos: pode pre-visualizar e gerar
    tem_modelo: bool = False       # ha template para mostrar no visor
    modelo_url: str = ""
    previa: PreviaInfo | None = None
    avisos: list[str] = []         # avisos da analise do template (letras diferentes, DPI baixo...)
    logotipo: str = ""             # o nome do logotipo carregado ("" = nenhum)
    expira_em: int = 0             # segundos até a sessão expirar por inatividade (JOB_TTL_MIN)
    trabalho: TrabalhoEstado


# ------------------------------------------------------------------ formulario
class Campos(BaseModel):
    """O que o utilizador escreveu nos cartoes 3 e 4 e no painel da folha (texto, como na app Windows)."""
    nome: str = Field("", max_length=200)
    inicio: str = Field("1", max_length=20)
    fim: str = Field("1000", max_length=20)
    digitos: str = Field("4", max_length=20)
    modo: Literal["varios", "unico"] = "varios"
    max_ficheiro: str = Field("300", max_length=20)
    papel: str = Field("A4", max_length=20)
    margem: str = Field("5", max_length=20)
    porfolha: str = Field("", max_length=20)
    prefixos: str = Field("", max_length=120)      # «A-» ou «A-, B-, C-» (series); vazio = sem prefixo
    saltar: str = Field("", max_length=300)        # «13, 100-110»: numeros que nunca se imprimem
    cor_serie: str = Field("", max_length=1)       # «1» = uma cor para cada serie
    por_pilha: str = Field("", max_length=1)       # «1» = cada posicao da folha com numeros seguidos de folha em folha; vazio = folha a folha
    passo: str = Field("1", max_length=20)         # de quanto em quanto se conta (2: 0001, 0003, 0005...)
    sufixo: str = Field("", max_length=20)         # «-A»: texto depois dos algarismos, o mesmo em todas as series
    verso: str = Field("", max_length=600)         # o texto do verso de cada bilhete (core.verso); e da pessoa: nunca em registos nem metricas
    marcas: str = Field("", max_length=1)          # «1» = marcas de corte nas margens da folha (so templates de uma rifa)
    picotada: str = Field("", max_length=20)       # um id de core.picotadas.FORMATOS; vazio = folha para cortar
    desvio_x: str = Field("", max_length=8)        # correcao da impressora em mm (so com folha picotada)
    desvio_y: str = Field("", max_length=8)
    logo_posicao: str = Field("", max_length=2)    # onde fica o logotipo em cada rifa: se | sd | ie | id; vazio = um sitio livre (core.lugares)
    logo_tamanho: str = Field("25", max_length=3)  # altura do logotipo em % da rifa (10 a 40)
    cor_numeros: str = Field("", max_length=7)     # «#RRGGBB»: a cor dos numeros (vazio = a do template)
    qr: str = Field("", max_length=1)              # «1» = um QR de verificacao em cada rifa (so em modo folha)
    qr_posicao: str = Field("", max_length=2)      # como `logo_posicao`
    qr_tamanho: str = Field("28", max_length=3)    # lado do QR em % da altura da rifa (20 a 40)
    qr_id: str = Field("", max_length=20)          # o identificador da rifa que vai no codigo do QR («K7QM-2XWP»); vazio = sem identificador
    barras: str = Field("", max_length=1)          # «1» = um codigo de barras com o numero (so modelos com sitio para ele: `InfoTemplate.tem_barras`)
    assinatura: str = Field("", max_length=1)      # «1» = o endereco do site no rodape de cada rifa (so em modo folha)
    preco: str = Field("", max_length=20)          # o preco de cada bilhete, so para a conta do resumo: nao se imprime nem vai para as metricas


class CamposCalculo(Campos):
    """#507: o calculo so precisa de saber quantas linhas tem a lista; os textos nao vem aqui."""
    textos_n: int = Field(0, ge=0, le=10_000_000)


class CamposTextos(Campos):
    """#507: o pedido com um texto em cada bilhete. Sao dados pessoais: so existem durante o pedido, nunca em disco, registos, metricas nem erros."""
    textos: list[tuple[int, str]] = Field(min_length=1, max_length=20_000)       # (n.o da linha na folha de calculo, texto)
    textos_x: float = Field(50, ge=0, le=100, allow_inf_nan=False)
    textos_y: float = Field(50, ge=0, le=100, allow_inf_nan=False)
    textos_tamanho: float = Field(textos_bilhete.TAMANHO, ge=textos_bilhete.TAMANHO_MIN, le=textos_bilhete.TAMANHO_MAX, allow_inf_nan=False)


class FolhaInfo(BaseModel):
    ativa: bool = True
    texto: str = ""
    aviso: bool = False
    erro: bool = False
    n: int = 0                     # rifas por folha escolhidas
    campo: str = ""                # o campo a corrigir («margem» ou «porfolha»), quando `erro`
    maximo: int = 0


class Resumo(BaseModel):
    texto: str
    aviso: bool = False
    max_ativo: bool = True         # o campo «maximo por ficheiro» so conta no modo «varios»
    campo: str = ""                # o campo de `Campos` que tem de ser corrigido («inicio», «fim»...); vazio = nenhum


class Receita(BaseModel):
    """Quanto se angaria se todos os bilhetes forem vendidos."""
    texto: str = ""                # vazio sem preco (ou com um numero por corrigir)
    erro: str = ""                 # o preco nao se percebe
    exemplo: str = ""              # um preco como se escreve na lingua do pedido


class ListaInfo(BaseModel):
    """#507: a lista tem mais ou menos linhas do que os bilhetes que se vao imprimir."""
    texto: str
    ate: str                       # o «Ate» com que cada linha da um bilhete


class Calculo(BaseModel):
    folha: FolhaInfo | None = None   # None: o template nao e de uma so rifa
    resumo: Resumo
    receita: Receita = Receita()
    lista: ListaInfo | None = None
    qr_aviso: str = ""             # o nome da rifa perde letras na pagina do QR (#555)
    confirmar: str = ""            # texto a confirmar antes de gerar (muitas rifas por folha, linhas a mais ou a menos), vazio se nao e preciso


class Desempenho(BaseModel):
    """O desempenho que o browser mediu (Core Web Vitals), uma vez por separador, para as metricas do painel: tres numeros, nada que identifique o visitante."""
    lcp: int = Field(ge=0, le=60000)              # tempo ate ao maior elemento da pagina aparecer, em ms
    cls: int = Field(ge=0, le=10000)              # mudancas de posicao do conteudo (CLS) vezes 1000
    inp: int = Field(ge=0, le=10000)              # a resposta mais lenta a um clique ou tecla, em ms (0 = nao houve interacao)


CLASSES_DE_ERRO = ("AbortError", "AggregateError", "Error", "EvalError", "InvalidStateError", "NotAllowedError", "NotFoundError", "QuotaExceededError", "RangeError",
                   "ReferenceError", "SecurityError", "SyntaxError", "TypeError", "URIError")      # a mesma lista de `frontend/src/erroCliente.ts`


class ErroCliente(BaseModel):
    """O site falhou no browser de alguem: so codigos fechados. Um campo a mais (uma mensagem, uma pilha) recusa o pedido inteiro."""
    model_config = ConfigDict(extra="forbid")
    tipo: Literal["erro", "promessa", "carregamento"]
    pagina: str = Field(max_length=80)            # o caminho de uma pagina do site; o que nao existir conta como «outra» (`rotas.register_client_error`)
    classe: Literal["", "outra", *CLASSES_DE_ERRO] = ""


class Ecra(BaseModel):
    """O que o browser diz do seu ecra (para as metricas do painel de administracao)."""
    ecra_l: int = Field(ge=100, le=20000)         # largura e altura do ECRA em px CSS
    ecra_a: int = Field(ge=100, le=20000)
    janela_l: int = Field(ge=50, le=20000)        # largura e altura da JANELA (viewport)
    janela_a: int = Field(ge=50, le=20000)
    dpr: float = Field(ge=0.5, le=8)              # densidade de pixeis (2 e 3 nos telemoveis recentes)
    toque: bool = False
    modelo: str = Field(default="", max_length=80)  # `navigator.userAgentData` (so o Chrome o da); vazio se nao se sabe
    origem: str = Field(default="", max_length=253)   # SO o nome do servidor de onde o visitante veio (`document.referrer`): nunca o endereco completo; vira uma categoria
    campanha: str = Field(default="", max_length=40)  # o `utm_source` do endereco, se tiver (so letras, algarismos, «_» e «-»)


# ------------------------------------------------------------------ "os meus guardados" (docs/PLANO_GUARDADOS.md)
class GuardadoCampos(BaseModel):
    """As opcoes de um guardado (nunca ficheiros): o mesmo formato de `Campos`, mais o nome do guardado em si
    (`nome`) e do ficheiro de saida (`nome_saida`, o campo `nome` de `Campos`)."""
    nome: str = Field("", max_length=_MAX_NOME_GUARDADO)
    inicio: str = Field("1", max_length=20)
    fim: str = Field("1000", max_length=20)
    digitos: str = Field("4", max_length=20)
    modo: Literal["varios", "unico"] = "varios"
    por_ficheiro: str = Field("300", max_length=20)
    papel: str = Field("A4", max_length=20)
    margem: str = Field("5", max_length=20)
    prefixos: str = Field("", max_length=120)
    saltar: str = Field("", max_length=300)
    cor_serie: str = Field("", max_length=1)
    cor_numeros: str = Field("", max_length=7)
    nome_saida: str = Field("", max_length=200)
    porfolha: str | None = Field(None, max_length=20)      # daqui para baixo, None = um guardado antigo, que ainda nao tinha o campo
    marcas: str | None = Field(None, max_length=1)
    picotada: str | None = Field(None, max_length=20)       # o desvio nao se guarda: e da impressora de cada aparelho
    logo_posicao: str | None = Field(None, max_length=2)
    logo_tamanho: str | None = Field(None, max_length=3)
    qr: str | None = Field(None, max_length=1)
    qr_posicao: str | None = Field(None, max_length=2)
    qr_tamanho: str | None = Field(None, max_length=3)
    qr_id: str | None = Field(None, max_length=20)
    barras: str | None = Field(None, max_length=1)
    assinatura: str | None = Field(None, max_length=1)
    preco: str | None = Field(None, max_length=20)
    por_pilha: str | None = Field(None, max_length=1)      # sem ele, folha a folha (`guardados.ts`)
    passo: str | None = Field(None, max_length=20)         # sem ele, de 1 em 1
    sufixo: str | None = Field(None, max_length=20)        # sem ele, nenhum
    # o texto do verso NAO entra: pode ter contactos e este modelo e o que fica 90 dias no servidor


class GuardadoCodigo(BaseModel):
    codigo: str


class GuardadoObtido(BaseModel):
    nome: str
    opcoes: dict[str, str]
