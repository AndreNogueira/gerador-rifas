"""Glossário do livro de erros (`observabilidade.py`) para o painel: o que cada assinatura costuma ser, em português simples,
e se o dono pode ignorá-la ou tem de olhar para o código. Não guarda nada de novo: só interpreta `tipo`/`estado`/`excecao`/`onde`,
que já são código e números (nunca uma mensagem, um IP ou um valor de pedido — essa regra é do `observabilidade.py`).

Assinaturas conhecidas (ver `Observabilidade.erro`/`.evento`/`.excecao`):
 - tipo="http": uma resposta 5xx (`ErroApi`); `estado` é o código HTTP.
 - tipo="geracao": uma geração que terminou em «falhou»/«erros»; `onde` leva a etiqueta da causa
   (`rotas._motivo_da_falha`: "tempo", "motor", uma chave `err_*` do motor, ou a classe de uma excepção).
 - tipo="excecao": uma excepção que ninguém tratou, apanhada no middleware (`app.py`); `excecao` é a classe, `onde` o sítio.
 - tipo="motor_reiniciado": o processo do motor foi morto e recriado (`trabalhos.Motor.reiniciar`).
"""
from __future__ import annotations

_HTTP: dict[int, tuple[str, bool | str]] = {
    500: ("Erro inesperado a meio de um pedido (upload, pré-visualização, geração ou outra rota pesada): "
          "o utilizador viu um código (X-Request-ID) que dá para procurar nos registos do Render.", "depende"),
    502: ("Falhou a enviar um comentário/problema para o GitHub (token em falta, GitHub em baixo ou limite da API atingido).", True),
    503: ("O servidor estava ocupado (só corre uma geração de cada vez) ou um serviço auxiliar (GitHub, base de dados) "
          "não respondeu. Normal sob carga; preocupante se persistir.", "depende"),
    504: ("Um serviço externo (base de dados, GitHub, Resend) demorou demasiado a responder.", "depende"),
}

# tipo="geracao": chave pelo "onde" (a etiqueta da causa, ver rotas._motivo_da_falha)
_GERACAO: dict[str, tuple[str, bool | str]] = {
    "tempo": ("A geração excedeu o tempo limite (pedido grande ou servidor sob carga). "
              "Pontual: ignorar; frequente: rever MAX_NUMEROS ou JOB_MAX_MIN.", "depende"),
    "motor": ("O processo do motor foi morto a meio da geração (memória insuficiente); o servidor recria-o sozinho. "
              "Pontual: ignorar; frequente: rever a memória do serviço ou MAX_NUMEROS.", "depende"),
}

# tipo="excecao": chave pela classe (`excecao`); excepções genéricas do Python que podem vir de muitos sítios
_EXCECAO: dict[str, tuple[str, bool | str]] = {
    "BrokenProcessPool": ("O processo do motor morreu a meio de um pedido curto (análise/pré-visualização). "
                          "O servidor recria-o sozinho; raro é inofensivo, frequente pede atenção.", "depende"),
    "TimeoutError": ("Um pedido ao motor ou a um serviço externo excedeu o tempo limite.", "depende"),
    "ConnectionError": ("Falha de ligação a um serviço externo (base de dados, GitHub, Resend, S3).", "depende"),
    "MemoryError": ("O servidor ficou sem memória a meio de um pedido.", False),
    "OSError": ("Falha de sistema (disco, ficheiro ou rede) — ver o sítio no código para saber qual.", "depende"),
}

_OUTROS: dict[str, tuple[str, bool | str]] = {
    "motor_reiniciado": ("O processo do motor foi reiniciado (memória insuficiente, tempo excedido ou cancelamento tardio). "
                         "O servidor recupera-se sozinho; muitos num curto espaço de tempo merecem atenção.", "depende"),
}

_SEM_CATALOGO = ("Erro não catalogado — ver o sítio no código.", "depende")


def explicar(tipo: str, estado: int, excecao: str, onde: str) -> dict:
    """A explicação em português e se é ignorável, para uma assinatura do livro de erros."""
    if tipo == "http" and estado in _HTTP:
        explicacao, ignoravel = _HTTP[estado]
    elif tipo == "geracao" and onde in _GERACAO:
        explicacao, ignoravel = _GERACAO[onde]
    elif tipo == "geracao" and onde.startswith("err_"):
        explicacao, ignoravel = "O utilizador enganou-se numa regra do motor (ver core, a chave acima); não é uma falha do servidor.", True
    elif tipo == "excecao" and excecao in _EXCECAO:
        explicacao, ignoravel = _EXCECAO[excecao]
    elif tipo in _OUTROS:
        explicacao, ignoravel = _OUTROS[tipo]
    else:
        explicacao, ignoravel = _SEM_CATALOGO
    return {"explicacao": explicacao, "ignoravel": ignoravel}
