"""O que os guias dizem de outra forma no Brasil (issue #303). O resto de cada guia deriva-se do `pt` (`core/ptbr.py`).

Em Portugal a licença de uma rifa pede-se à câmara municipal; no Brasil não é à prefeitura. Fontes lidas em 2026-12-25:
- Lei 5.768/1971, art. 4.º (planalto.gov.br/ccivil_03/leis/l5768compilado.htm): os sorteios de organizações da sociedade civil para
  arrecadar recursos dependem de autorização prévia federal;
- Ministério da Fazenda (`faq.FONTE_LICENCA_BR`): o sorteio com venda de bilhetes só é permitido a entidades beneficentes.
Sem revisão jurídica: os textos remetem para a fonte oficial e não dizem a ninguém o que pode ou não fazer no seu caso."""
from __future__ import annotations

import re

_REGRA = "no Brasil, as rifas são reguladas por lei federal e, em regra, dependem de autorização prévia"
_FAZENDA = "Segundo o Ministério da Fazenda, o sorteio com venda de bilhetes só é permitido a entidades beneficentes."
LICENCA = f"Antes de vender, confira as regras no site do Ministério da Fazenda: {_REGRA}. {_FAZENDA}"

# (guia, n.º do passo, onde começa a parte do texto derivado que se troca até ao fim, o texto do Brasil)
_TROCAS = (
    ("escolas", 1, "Antes de vender, ", LICENCA),
    ("associacoes", 1, "Confirme nos estatutos ", f"Confirme no estatuto que a associação pode promover este tipo de rifa. {LICENCA}"),
    ("clubes", 1, "Antes de vender, ", LICENCA),
    ("bombeiros", 1, "Antes de vender, ", LICENCA),
    ("festas", 1, "Antes de vender, ", f"{LICENCA} Confira também se um grupo sem associação pode pedir a autorização."),
    ("igrejas", 1, "Antes de vender, ", LICENCA),
    ("sorteio", 1, "Confirme na ", f"{LICENCA} A responsabilidade é de quem organiza."),
    ("comparacao", 3, "A rifa precisa de ", f"A rifa precisa de prêmios e de bilhetes numerados, sem nunca repetir um número. {LICENCA}"),
)

METODO = {
    "titulo": "O que juntar ao pedido de autorização",
    "intro": ("Se o sorteio for feito por computador, quem dá a autorização pode pedir a descrição do método. Pergunte antes se um sorteio por "
              "computador é aceito e o que tem de entregar. Esta folha descreve o método, não garante a autorização. Pode imprimi-la pelo navegador."),
}


def adaptar(dados: dict[str, dict]) -> None:
    """Põe os textos do Brasil em `dados[guia]["pt-br"]`. Falha logo ao arrancar se o `pt` mudar e a frase a trocar deixar de se encontrar."""
    for guia, passo, inicio, texto in _TROCAS:
        passos = list(dados[guia]["pt-br"]["passos"])
        titulo, derivado = passos[passo - 1]
        novo, n = re.subn(rf"{re.escape(inicio)}.*\Z", lambda _: texto, derivado, flags=re.S)
        if n != 1:
            raise ValueError(f"guias/pt_br.py: «{inicio}» não está no passo {passo} do guia «{guia}»")
        passos[passo - 1] = (titulo, novo)
        dados[guia]["pt-br"]["passos"] = passos
