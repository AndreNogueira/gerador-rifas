"""Termos, privacidade e contacto em português (a língua original; as outras são traduções destes textos, ver `legal/__init__.py`).

Escrito **sem apoio jurídico** e por isso provisório: tem de ser revisto por um advogado e por um contabilista antes de o serviço cobrar
(docs/PLANO_PRODUTO.md §5). Nenhum dado pessoal está aqui: o nome do responsável e o e-mail vêm das variáveis de ambiente `RESPONSAVEL`
e `CONTACTO_EMAIL`. Os `{marcadores}` são preenchidos por `textos_legais.pagina`: {responsavel}, {contacto}, {contacto_pagina}, {max_numeros},
{validade}, {atualizado}. Cada tradução tem de ter as mesmas páginas, secções, parágrafos e marcadores (um teste verifica-o).
"""
FRASES = {
    "responsavel_com": "O serviço é gerido por {nome}.",
    "responsavel_sem": "O serviço é gerido pelo seu autor, a pessoa que o disponibiliza em linha.",
    "contacto_com": "Pode contactar-nos em {email}.",
    "contacto_sem": "De momento não há um contacto público.",
    "contacto_pagina_com": "Para dúvidas, erros ou sugestões, escreva para {email}. Representa uma associação, uma câmara ou uma gráfica? Escreva-nos também.",
    "contacto_pagina_sem": "De momento não há um contacto público. Pode deixar um comentário no site; os comentários são públicos, por isso não escreva lá dados de contacto.",
    "atualizado": "1 de janeiro de 2027",
}

AVISO = "Versão provisória, por rever com apoio jurídico. Se algo aqui for diferente do que o serviço faz, o que vale é pedir-nos que o corrijamos."

TEXTOS = {
    "termos": {
        "titulo": "Termos de utilização",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "O que é este serviço",
             "paragrafos": ["O Gerador de Rifas cria bilhetes numerados e outros materiais para festas e angariações, como preçários, vales, etiquetas, cartazes e calendários. Tem também uma página para sortear números. Não vende bilhetes, não recebe o dinheiro da rifa e não guarda listas de participantes. O sorteio não tem, por si só, valor legal.",
                            "{responsavel}"]},
            {"titulo": "Quem organiza a rifa é responsável por ela",
             "paragrafos": ["As rifas, as tômbolas e os sorteios estão sujeitos a regras legais (por exemplo, licenças da câmara municipal e regras para "
                            "associações) que variam consoante o caso. Quem organiza a rifa é o único responsável por cumprir a lei, por cobrar e por "
                            "entregar os prémios. Este serviço não dá aconselhamento jurídico."]},
            {"titulo": "Uso permitido",
             "paragrafos": ["O serviço é gratuito e para uso razoável. Não pode ser usado para gerar bilhetes de fraudes, nem para sobrecarregar o servidor: "
                            "há limites de tamanho dos ficheiros, de números por pedido ({max_numeros}) e de pedidos por minuto, "
                            "e uma geração de cada vez."]},
            {"titulo": "Os seus ficheiros",
             "paragrafos": ["O modelo e os algarismos servem só para gerar as suas rifas e são apagados do servidor passados {validade} "
                            "minutos sem atividade, ou quando carrega em «Limpar tudo». Não os usamos para mais nada. Continuam a ser seus: só tem de "
                            "ter o direito de usar o que carrega (imagens, letras, logótipos)."]},
            {"titulo": "Sem garantias",
             "paragrafos": ["O serviço é fornecido «como está», sem garantia de que esteja sempre disponível ou livre de erros. Confira sempre os PDFs "
                            "antes de imprimir (o serviço verifica os números gerados, mas a conferência final é sua). Na medida permitida pela lei, não "
                            "respondemos por perdas ligadas ao uso do serviço."]},
            {"titulo": "Alterações",
             "paragrafos": ["Estes termos podem mudar; a data da última atualização é {atualizado}. Se um dia o serviço passar a ser pago, "
                            "isso será dito de forma clara antes de cobrar."]},
            {"titulo": "Contacto", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Política de privacidade",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Resumo",
             "paragrafos": ["Não há contas, nem anúncios, nem ferramentas de seguimento de terceiros. Os seus ficheiros são apagados do servidor em "
                            "{validade} minutos. As estatísticas de utilização são só números agregados."]},
            {"titulo": "Que dados tratamos",
             "paragrafos": ["Os ficheiros que carrega (modelo e algarismos) são tratados só para gerar as rifas, ficam numa pasta temporária do servidor e "
                            "são apagados passados {validade} minutos sem atividade ou quando carrega em «Limpar tudo»."
                            " Os textos que escreve para os bilhetes, como o do verso, servem só para fazer os PDFs e são apagados com eles; não entram nas estatísticas nem nos registos, e o do verso também não segue no código para outro aparelho."
                            " Se puser um texto diferente em cada bilhete (nomes de convidados, por exemplo), a coluna escolhida é enviada ao servidor só para fazer a pré-visualização e o PDF. É tratada em memória e não fica guardada depois de receber a resposta: nem em disco, nem nos registos, nas estatísticas ou nas mensagens de erro.",
                            "Para saber como o serviço é usado, registamos contagens: quantas visitas, gerações e descargas, a língua e o tema escolhidos e o "
                            "tipo de ecrã. Registamos também o país da visita (só o código, por exemplo «PT»), que a rede do alojamento deduz do endereço IP; o IP em si não o guardamos. Nunca registamos endereços IP, nomes de ficheiros, o conteúdo dos ficheiros nem o programa de navegação completo.",
                            "O endereço IP é usado apenas em memória, durante instantes, para limitar o número de pedidos por minuto, e não é guardado por nós. "
                            "O fornecedor de alojamento (Render, em Frankfurt, na União Europeia) pode registar endereços IP nos seus registos técnicos.",
                            "Nos crachás, certificados e marcadores de mesa, a lista de nomes e os textos são enviados ao servidor só para fazer o PDF e não são guardados. Nas contagens entra apenas o desenho escolhido e quantos nomes foram, por intervalos."]},
            {"titulo": "No seu browser",
             "paragrafos": ["Guardamos no seu browser (armazenamento local) as suas preferências: a língua, o tema visual, o modo claro ou escuro e os "
                            "últimos valores do formulário. Para não repetir o trabalho de um ano para o outro, o ficheiro dos algarismos também pode ficar "
                            "guardado no seu browser (nunca no nosso servidor); «Limpar tudo» apaga-o. Não usamos cookies de publicidade nem de seguimento.",
                            "Os sorteios que fizer na página do sorteio (data, título, números sorteados e ligação) ficam numa lista no seu browser, só neste aparelho e sem nomes de compradores; pode apagar cada um ou todos na própria página.",
                            "Os vídeos do blog estão no YouTube, da Google. O leitor só abre quando carrega no vídeo; a partir daí, o YouTube recebe o seu "
                            "endereço IP e aplica as suas próprias regras de privacidade."]},
            {"titulo": "«Os meus guardados»",
             "paragrafos": ["O botão «Guardar para a próxima vez» guarda o modelo, os algarismos e as opções, com o nome que escolher, só no seu "
                            "próprio browser; nunca chegam ao nosso servidor, e pode apagá-los a qualquer momento na mesma janela.",
                            "Se pedir um código para usar o mesmo guardado noutro aparelho, só as opções e o nome que lhe deu (nunca ficheiros) ficam no servidor, durante 90 "
                            "dias; passado esse prazo o código deixa de funcionar sozinho."]},
            {"titulo": "Base legal e conservação",
             "paragrafos": ["Tratamos estes dados por interesse legítimo em prestar o serviço e o manter seguro (RGPD, artigo 6.º, n.º 1, alínea f). "
                            "Os ficheiros duram minutos; as contagens agregadas não identificam ninguém."]},
            {"titulo": "Quadro de números",
             "paragrafos": ["Na página «Quadro de números», os números ocupados, os nomes que escrever e o nome da rifa ficam guardados só no seu browser (armazenamento local), até carregar em «Apagar tudo» ou limpar os dados deste site; alguns browsers apagam-nos sozinhos ao fim de algum tempo sem visitas. Não os enviamos para o nosso servidor nem entram nas estatísticas.",
                            "Os nomes só saem da página quando os levar: no ficheiro ou na lista que guardar, ou na imagem, se escolher mostrá-los. Para o sorteio passam só números. São dados de outras pessoas: cabe a quem organiza a rifa guardá-los só enquanto precisar e mostrá-los só a quem deve."]},
            {"titulo": "Cartões de bingo",
             "paragrafos": ["Na página «Cartões de bingo», as palavras e o nome da festa são enviados ao servidor só para fazer o PDF e não são guardados lá. Nas contagens entra apenas o tipo de bingo e quantos cartões foram, por intervalos. As escolhas, as palavras e o que já saiu no sorteio ficam no seu browser (armazenamento local), para o jogo não se perder, até carregar em «Recomeçar» ou limpar os dados deste site."]},
            {"titulo": "Folhas de organização",
             "paragrafos": ["Nas folhas de organização (presenças, tarefas e quem leva o quê), o que escrever é enviado ao servidor só para fazer o PDF e não é guardado. Nas contagens entra apenas a folha escolhida e se saiu em branco."]},
            {"titulo": "Mapa de mesas",
             "paragrafos": ["Na página «Mapa de mesas», os nomes que colar, o nome do jantar e as mesas ficam guardados só no seu browser (armazenamento local), até carregar em «Apagar tudo» ou limpar os dados deste site. Não os enviamos para o nosso servidor nem entram nas estatísticas. Os nomes só saem daí se os imprimir. São dados de outras pessoas: guarde-os só enquanto precisar."]},
            {"titulo": "Os seus direitos",
             "paragrafos": ["Tem direito de acesso, retificação, apagamento, oposição e de apresentar queixa à Comissão Nacional de Proteção de Dados (cnpd.pt). "
                            "Como não guardamos dados que o identifiquem, na prática há pouco a aceder ou apagar; se tiver dúvidas, fale connosco."]},
            {"titulo": "Quem responde", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Atualização", "paragrafos": ["Última atualização: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Contacto",
        "aviso": "",
        "seccoes": [
            {"titulo": "Fale connosco",
             "paragrafos": ["{contacto_pagina}",
                            "Se encontrar um erro, diga-nos o que fez e o que esperava; não envie o seu modelo com dados pessoais."]},
        ],
    },
}
