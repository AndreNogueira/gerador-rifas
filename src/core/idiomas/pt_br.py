"""Português do Brasil: NÃO é uma tradução escrita à mão. Os textos saem do `pt` por `core.ptbr.derivar` (ver o docstring desse módulo e `docs/PLANO_PTBR.md`);
aqui só ficam o nome da língua e as correções por chave (`OVERRIDES`) para o que o glossário não resolve."""

NOME = "Português (Brasil)"
OVERRIDES: dict[str, str] = {
    # também o <title> de «/»: tem de ser diferente do de Portugal (issue #219) e caber em 65 caracteres
    "web_lp_nome": "Bilhetes de rifa numerados para imprimir",
    "web_lp_passo3_b": "Pronto para imprimir e cortar, com até 30 000 números de uma vez.",
    "web_lp_caso_escolas": "Para o passeio escolar, o material da sala ou a festa de Natal.",
    "web_lp_caso_clubes": "Para o equipamento, as viagens ou a próxima temporada.",
    # a licença de uma rifa não se pede à prefeitura (issue #303; as fontes estão em `web/guias/pt_br.py`)
    "web_aviso_licenca": "No Brasil, as rifas são reguladas por lei federal e, em regra, dependem de autorização prévia. Confira as regras no site do Ministério da Fazenda antes de vender.",
    # a lei federal prevê a Loteria Federal nas rifas autorizadas (issue #304)
    "web_sorteio_lista_ligacao": "Este link está incompleto ou foi alterado, por isso nenhum resultado é mostrado. Peça-o outra vez, inteiro.",
    "web_sorteio_legal": "Esta página não dá valor legal a uma rifa nem substitui uma autorização. No Brasil, as rifas dependem, em regra, de autorização prévia e, nas autorizadas, a lei federal prevê o sorteio pela Loteria Federal. Confira as regras no site do Ministério da Fazenda antes de vender bilhetes.",
}
