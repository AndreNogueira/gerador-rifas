"""O pt-br deriva do pt (`core/ptbr.py`). Aqui só as secções que falam da licença: no Brasil não se pede à prefeitura (issue #303)."""
SECCOES = {
    ("passos", 0): {
        "titulo": "Antes de começar",
        "paragrafos": [
            "Uma rifa junta três trabalhos: fazer os bilhetes, saber quem ficou com cada número e sortear sem discussões. Este artigo segue essa ordem, com um exemplo que pode copiar: uma associação que quer 1000 bilhetes para a festa de verão.",
            "Precisa de um computador ou de um celular com navegador. Não precisa de conta. No Brasil, uma rifa ou um sorteio pode exigir autorização prévia: a referência é a página do Ministério da Fazenda (Secretaria de Prêmios e Apostas). Confirme antes de vender o primeiro bilhete.",
            "Se vai usar o seu próprio desenho, prepare dois arquivos: o modelo do bilhete em PDF e um segundo arquivo com os algarismos de 0 a 9 na mesma letra. Se não tem desenho nenhum, há {desenhos} prontos no site.",
        ],
    },
    ("galeria", 3): {
        "titulo": "Data, prêmios e letras",
        "paragrafos": [
            "A data pode sair no formato do seu idioma, com um texto antes, como «Sorteio em». Os prêmios ficam todos com a mesma letra, que encolhe quando são muitos ou compridos, por isso escreva curto: «Cesta de Natal» lê-se melhor do que uma frase. Os textos podem ir em alfabeto latino, grego ou cirílico, e também em chinês, japonês ou coreano. Em hindi, árabe ou hebraico aparece um aviso, porque os desenhos não têm essas letras.",
            "O número da autorização é opcional e sai em letra pequena. O site não o verifica: confirme no Ministério da Fazenda, quando a autorização prévia for necessária, o que o bilhete tem de trazer.",
        ],
    },
    ("sorteio", 5): {
        "titulo": "O que este sorteio não faz",
        "paragrafos": [
            "Uma página que sorteia números não dá valor legal a uma rifa nem substitui uma autorização. No Brasil, a lei federal prevê a extração da Loteria Federal nas rifas autorizadas, e a autorização é prévia: a referência é o Ministério da Fazenda (Secretaria de Prêmios e Apostas). Confirme as regras antes de vender bilhetes.",
            "Este sorteio também não sabe quem comprou o quê. Entram números, saem números. A lista de quem pagou continua a ser a sua, na folha de controle ou no CSV. Em caso de prêmio, confira o canhoto com o número antes de entregar.",
        ],
    },
}
