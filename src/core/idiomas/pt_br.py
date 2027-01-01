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
    # #513: no Brasil o cartão de bingo é a «cartela»
    # #515: as folhas de organização da festa
    "web_org_ex_banca": "Barraca das rifas",
    "web_org_ex_licenca": "Conferir as autorizações",
    "web_org_ex_limpar": "Limpar o local",
    "web_org_ex_sumos": "Sucos",
    "web_bingo_titulo": "Cartelas de bingo",
    "web_bingo_h1": "Cartelas de bingo para imprimir e sorteador",
    "web_bingo_intro": "Imprima cartelas todas diferentes, com números ou com palavras. No dia da festa, sorteie os números nesta página e mostre tudo em tela cheia, com voz.",
    "web_bingo_aviso": "Esta ferramenta não usa valores em dinheiro. No Brasil, o bingo a dinheiro é, em regra, proibido: confirme as regras antes de vender cartelas ou dar prêmios.",
    "web_bingo_tamanho": "Tamanho da cartela",
    "web_bingo_quantos": "Quantas cartelas",
    "web_bingo_por_folha": "Cartelas por folha",
    "web_bingo_codigo": "Código das cartelas",
    "web_bingo_codigo_dica": "Vai impresso em cada cartela. O mesmo código dá sempre as mesmas cartelas: se fizer o sorteio em outro aparelho, digite o código lá para conferir quem ganhou.",
    "web_bingo_codigo_novo": "Fazer cartelas diferentes",
    "web_bingo_total": "Cartelas: {n} · Páginas: {paginas}",
    "web_bingo_cartao": "Cartela n.º {n}",
    "web_bingo_tirar": "Sortear o próximo",
    "web_bingo_novo_confirmar": "O que já saiu neste jogo será apagado e não dá para recuperar. As cartelas continuam valendo. Quer começar outro jogo?",
    "web_bingo_bloqueado": "Há um jogo em andamento. Para mudar o tipo, o tamanho ou as palavras, comece um novo jogo.",
    "web_bingo_conferir": "Conferir uma cartela",
    "web_bingo_numero": "Número da cartela",
    "web_bingo_completo": "Cartela completa!",
    "web_bingo_faltam": "Por sair nesta cartela: {n}",
    "err_bingo_poucas": "As palavras não bastam para tantas cartelas diferentes deste tamanho. Palavras: {n}. Cartelas possíveis: {max}. Junte palavras ou escolha uma cartela menor.",
    "err_bingo_codigo": "Este código não corresponde a estas cartelas. Confira o código, o tipo e, se for com palavras, o tamanho e a lista usada na impressão.",
    "tut_f_bingo_t": "Cartelas de bingo e sorteador",
    "tut_f_bingo_b": "Escolha 75 números, 90 números ou suas palavras e baixe cartelas todas diferentes em um só PDF. Cada uma leva o seu número e um código. No site, sorteie os números em tela cheia, com voz, e digite o número da cartela para conferir quem ganhou. Sem valores em dinheiro. {onde}",
    # no Brasil uma folha de cálculo é uma planilha (issue #507)
    "web_textos_dica": "Nomes, mesas ou lugares, de uma planilha salva em CSV. Cada linha gera um bilhete.",
    "err_textos_letra": "Há textos com caracteres que não podem ser impressos. Linhas da planilha: {linhas}. Corrija-os e abra a lista de novo.",
    "err_textos_comprido": "Há textos que não cabem nesta posição do bilhete, nem com a menor letra. Linhas da planilha: {linhas}. Encurte-os ou mude a posição.",
    "tut_f_textos_b": "Vai fazer convites ou ingressos com nome? Salve a planilha em CSV, abra-a em «Um texto diferente em cada bilhete» e escolha a coluna: a primeira linha vai para o primeiro bilhete, a segunda para o segundo, e assim por diante. Diga onde fica o texto e o tamanho máximo da letra, e confira na pré-visualização. Os textos compridos encolhem. Se sobrarem linhas ou bilhetes, ou se um texto não couber ou tiver uma letra que não pode ser impressa, você é avisado antes de gerar. {onde}",
}
