ARTIGOS = {
    "passos": {
        "titulo": "Como fazer bilhetes de rifa numerados em 4 passos",
        "resumo": "Guia completo do gerador: carregar o modelo, escolher os números, gerar o PDF, controlar as vendas e sortear o vencedor, sem criar conta.",
        "seccoes": [
            {"titulo": "Antes de começar", "paragrafos": [
                "Uma rifa junta três trabalhos: fazer os bilhetes, saber quem ficou com cada número e sortear sem discussões. Este artigo segue essa ordem, com um exemplo que pode copiar: uma associação que quer 1000 bilhetes para a festa de verão.",
                "Precisa de um computador ou de um telemóvel com browser. Não precisa de conta. Em Portugal, a licença de uma rifa pede-se à câmara municipal; noutros países as regras são outras. Confirme antes de vender o primeiro bilhete.",
                "Se vai usar o seu próprio desenho, prepare dois ficheiros: o modelo do bilhete em PDF e um segundo ficheiro com os algarismos de 0 a 9 na mesma letra. Se não tem desenho nenhum, há {desenhos} prontos no site.",
            ]},
            {"titulo": "Passo 1: o modelo do bilhete", "paragrafos": [
                "Abra a página {criar:para criar as rifas}. No Canva, ou noutro programa, escreva o número de exemplo 0001 no talão e na parte principal do bilhete, e descarregue em PDF. O número tem de ser texto, não uma imagem. Só se usa a primeira página.",
                "Pode entregar um bilhete só ou uma folha já montada com 0001, 0002, 0003 e assim por diante. Quando o modelo tem um único bilhete, o gerador enche a folha com cópias, o máximo que couber, e mostra os campos {t:lay_papel}, {t:lay_margem} e {t:lay_por_folha}. Se couberem mais de 24, avisa que ficam pequenos e difíceis de recortar.",
                "Sem desenho, tem duas saídas no mesmo passo: a galeria de {modelos:modelos prontos} ou o {editor}. Nos dois casos os algarismos ficam tratados e salta o passo 2.",
            ]},
            {"titulo": "Passo 2: a letra dos números", "paragrafos": [
                "O gerador escreve os números com a mesma letra do seu desenho, por isso precisa de ver os dez algarismos. O melhor é um PDF com o texto 0123456789, na mesma letra e peso, porque o resultado fica nítido em qualquer tamanho. Também aceita PNG ou JPG, com os algarismos numa linha e um pequeno espaço entre eles. Cada ficheiro pode ter até {upload_mb} MB.",
                "Depois de carregar os dois ficheiros, a análise diz quantos bilhetes encontrou por página e que números de exemplo leu. Se não encontrar o 0001, volte ao desenho e confirme que o número é texto.",
            ]},
            {"titulo": "Passo 3: os números", "paragrafos": [
                "No exemplo da associação, escreva 1 em {t:de} e 1000 em {t:ate}. O campo {t:algarismos} diz com quantas casas se escreve: com 4, o primeiro sai 0001. Se quiser vender blocos diferentes, escreva um prefixo em {t:web_prefixos}: A- dá A-0001. Com A-, B- cada série repete o intervalo e tem os seus próprios PDFs. Em {t:web_saltar} pode tirar números, por exemplo 13, 100-110.",
                "Se vai cortar as folhas à guilhotina, ligue {t:web_marcas}. Se escrever o preço em {t:web_preco_cada}, o site mostra quanto a rifa rende se vender tudo. Com 1000 bilhetes a 2 euros são 2000 euros, antes de tirar os custos.",
                "Há duas formas de entregar o resultado. {t:modo_varios} parte o trabalho em ficheiros com um máximo de números, que tem de ser múltiplo dos bilhetes por folha. {t:modo_unico} junta tudo num só.",
            ]},
            {"titulo": "Passo 4: gerar e imprimir", "paragrafos": [
                "Escreva o {t:nome_ficheiros}, que é obrigatório. Carregue em {t:previa} para ver a primeira folha com números verdadeiros e confirmar a letra, o tamanho e a posição. Depois carregue em {t:gerar}. Cada PDF é verificado no fim: páginas e números.",
                "Se houver um só ficheiro, descarrega um PDF. Se houver vários, descarrega um ZIP com todos. Os nomes seguem o que escreveu, com o intervalo, por exemplo «Festa de verão - 0001 - 0300.pdf». Ao imprimir, escolha «Tamanho real» ou 100 %, nunca «Ajustar à página», ou os bilhetes mudam de tamanho.",
            ]},
            {"titulo": "Controlar as vendas", "paragrafos": [
                "Numerar é metade do trabalho. {t:web_exportar_csv} dá um ficheiro que abre no Excel ou no Calc, com um bilhete por linha e colunas em branco para o nome, o contacto e o pagamento. {t:web_folha_controlo} dá o mesmo em PDF, para imprimir e preencher à caneta numa banca sem computador.",
                "O botão {t:web_copiar_ligacao} copia um endereço com os números e as opções que escolheu. Não leva o seu modelo nem os algarismos: quem o abrir tem de carregar os ficheiros. Serve para passar as definições a um colega ou para não as voltar a escrever.",
            ]},
            {"titulo": "O sorteio e as outras ferramentas", "paragrafos": [
                "Depois de vender, use a página {sorteio}. Escreve o primeiro e o último número, tira os que ficaram por vender e usa um código público que ninguém controla. Qualquer pessoa repete o cálculo e confirma o resultado.",
                "À volta da rifa há mais ferramentas: a {calculadora} para escolher o preço, o {cartaz} para anunciar, o {precario} para a banca de comida e o {calendario}. O site está em {n_linguas} línguas. Se preferir aprender com imagens, veja o {tutorial:tutorial passo a passo}.",
            ]},
            {"titulo": "Lista para o dia em que vai imprimir", "paragrafos": ["Antes de mandar tudo para a impressora, gaste cinco minutos nisto:"], "lista": [
                "Licença ou comunicação confirmada, se for precisa.",
                "Data do sorteio, prémios e contacto visíveis no bilhete.",
                "Pré-visualização vista, com os algarismos na letra certa.",
                "Uma folha de teste impressa a 100 % e medida com uma régua.",
                "Lista CSV ou folha de controlo descarregada.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Desenhar uma rifa sem instalar programas",
        "resumo": "Não tem Canva? Desenhe o bilhete no editor do site: textos, formas, talão e número. Comece em branco ou de um exemplo e gere o PDF numerado.",
        "seccoes": [
            {"titulo": "Quando o editor é a melhor escolha", "paragrafos": [
                "O {editor} serve para quem precisa de um bilhete daqui a uns dias e não quer aprender um programa de design. Desenha no browser, com o rato ou o dedo, e o resultado entra direto no gerador como modelo.",
                "Se já tem um desenho no Canva de que gosta, não precisa do editor: exporte em PDF e carregue-o. Se quer apenas escrever o título e os prémios num desenho feito, a galeria de {modelos:modelos prontos} é mais rápida. O editor fica entre as duas: liberdade para pôr cada coisa onde quer, sem instalar nada.",
            ]},
            {"titulo": "Começar em branco ou de um exemplo", "paragrafos": [
                "O botão {t:web_editor_modelo} põe no ecrã um bilhete completo: nome da associação e local, título, dois prémios, a data do sorteio, o número no sítio e um talão para quem vende. São textos de exemplo para substituir. Para a maioria das rifas é mais fácil mudar este do que começar do zero.",
                "Se preferir começar em branco, há poucas peças, e chegam:",
            ], "lista": [
                "{t:web_editor_texto}, com tamanho, cor, negrito e alinhamento.",
                "{t:web_editor_retangulo}, para molduras e faixas de cor.",
                "{t:web_editor_linha}, por exemplo para marcar onde se separa o talão.",
                "{t:web_editor_numero}, o número de exemplo que o gerador vai substituir.",
                "{t:web_editor_imagem}, para o logótipo, em PNG ou JPG até 1 MB.",
            ]},
            {"titulo": "O número e o talão", "paragrafos": [
                "Há uma regra que não convém esquecer. O número 0001 aparece uma vez, ou duas se tiver talão. Com talão, a mesma numeração sai nos dois lados: um fica com quem vende e o outro vai com quem compra. No dia do sorteio é isso que resolve as dúvidas.",
                "Os outros textos não podem ter sequências como 0123, porque o gerador confundia-as com o número do bilhete. As datas não são problema. Num telefone, um grupo solto que comece por zero, como o 000 de «912 000 123», é recusado: escreva o número sem espaços.",
            ]},
            {"titulo": "Arrumar as peças", "paragrafos": [
                "Arraste cada elemento para o sítio. Se algo ficou escondido atrás de um retângulo, use {t:web_editor_frente}. Para repetir uma linha de prémio, use {t:web_editor_duplicar} e mude só o texto. Se se enganar, há {t:web_editor_desfazer} e {t:web_editor_refazer}. Também pode escolher a cor do fundo, rodar um texto 90 graus (útil no talão) e mudar o tamanho do bilhete.",
                "Um conselho prático: poucas cores e letra grande. Um bilhete de rifa lê-se na mão, muitas vezes à pressa. Ponha o prémio principal em destaque, a data bem visível e o número com espaço à volta.",
            ]},
            {"titulo": "Passar ao gerador", "paragrafos": [
                "Quando estiver pronto, carregue em {t:web_galeria_usar}. O desenho passa a ser o seu modelo, os algarismos ficam prontos e só falta {criar:escolher os números}. Daí para a frente é igual a qualquer outra rifa: intervalo, prefixo se quiser, marcas de corte, pré-visualização e PDF.",
                "Por exemplo, uma turma quer 200 bilhetes. Desenha o bilhete com talão, escolhe de 1 até 200, confirma a folha na pré-visualização e gera. Se couberem 5 bilhetes por folha, imprime 40 folhas. Se couberem 8, imprime 25.",
                "Antes de imprimir tudo, imprima a primeira folha a 100 %, corte um bilhete e veja se o tamanho agrada e se o texto pequeno se lê. É o momento de voltar ao editor, não depois de cortar as 40.",
            ]},
            {"titulo": "O que convém escrever num bilhete", "paragrafos": [
                "O editor não obriga a nada, por isso vale a pena ter uma lista à mão antes de desenhar. Na parte que o comprador leva, ponha o nome de quem organiza, o título da rifa, o preço, os prémios, a data, a hora e o local do sorteio, e o número. Se a licença tiver um número, escreva-o também; pergunte a quem a passa o que o bilhete tem de trazer.",
                "No talão, o essencial é o número e espaço em branco para escrever à caneta o nome e o contacto de quem comprou. Desenhe duas linhas compridas para isso. Deixe uma margem entre os textos e a beira do bilhete, para que um corte um pouco torto não leve letras.",
            ]},
            {"titulo": "Guardar o desenho para outra altura", "paragrafos": [
                "Quando o serviço o permite, o botão {t:web_editor_partilhar} copia uma ligação para o desenho. Fica guardado 90 dias, sem as imagens, e quem tiver a ligação pode abri-lo, por isso não escreva lá dados pessoais. É uma boa forma de pedir a um colega que reveja os textos.",
                "Depois de gerar os bilhetes, veja também o {graficas:guia de impressão em gráfica} se a tiragem for grande: há cuidados com as margens e o corte que poupam uma reimpressão.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Modelos de rifa prontos para quem não usa o Canva",
        "resumo": "Há {desenhos} desenhos de rifa com talão no próprio gerador. Escolha um, escreva título, prémios e data, e saia com o PDF numerado para imprimir.",
        "seccoes": [
            {"titulo": "Um desenho pronto, sem exportar nada", "paragrafos": [
                "Fazer um bilhete do zero leva tempo, e acertar o talão ainda mais. Por isso o gerador traz {desenhos} desenhos originais, já com talão e com o número no sítio certo. Não precisa de Canva, de exportar PDFs nem do ficheiro dos algarismos: a galeria trata disso.",
                "Há desenhos para o Natal, a Páscoa, o Carnaval, os Santos Populares, o magusto, a vindima e o verão, outros para escolas, bombeiros e futebol, e alguns mais neutros, como Gala ou Minimalista. Pode vê-los todos na página de {modelos:modelos de rifa}.",
            ]},
            {"titulo": "Abrir a galeria e escolher", "paragrafos": [
                "Na página {criar:para criar as rifas}, carregue em {t:web_galeria}. Percorra os desenhos e escolha o que combina com a ocasião. Pense também na impressora: fundos claros gastam menos tinta, e a preto e branco um desenho com muito contraste aguenta melhor.",
            ]},
            {"titulo": "Preencher os seus dados", "paragrafos": [
                "Cada desenho pede poucas coisas:",
            ], "lista": [
                "{t:web_galeria_titulo}: por exemplo, «Rifa de Natal».",
                "{t:web_galeria_organizacao}: a associação, a turma ou a paróquia.",
                "{t:web_galeria_premios}: de 3 a 10 caixas, conforme o que escolher em {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: escolhida no calendário ou escrita à mão.",
                "O preço do bilhete e o número da autorização, se os quiser impressos.",
            ]},
            {"titulo": "Data, prémios e letras", "paragrafos": [
                "A data pode sair no formato da sua língua, com um texto antes, como «Sorteio a». Os prémios ficam todos com a mesma letra, que encolhe quando são muitos ou compridos, por isso escreva curto: «Cabaz de Natal» lê-se melhor do que uma frase. Os textos podem ir em alfabeto latino, grego ou cirílico, e também em chinês, japonês ou coreano. Em hindi, árabe ou hebraico aparece um aviso, porque os desenhos não têm essas letras.",
                "O número da autorização é opcional e sai em letra pequena. O site não o verifica: pergunte a quem passa a licença o que o bilhete tem de trazer. Em Portugal é a câmara municipal.",
            ]},
            {"titulo": "Quantos bilhetes por folha", "paragrafos": [
                "Em {t:web_galeria_tamanho} há três escolhas. Com 5 por folha A4 cada bilhete mede cerca de 189 por 54 mm, confortável para escrever o nome e o telefone no bilhete. Com 8 ficam perto de 98 por 70 mm e com 10 perto de 98 por 56 mm, o que poupa papel.",
                "Fazendo contas para 500 bilhetes: a 5 por folha são 100 folhas, a 8 são 63 e a 10 são 50. Numa rifa pequena a diferença é pouca; numa grande, vale a pena pensar nisso.",
                "Há um pormenor quando escolhe 8 por folha. O máximo de números por ficheiro tem de ser múltiplo de 8, e o valor habitual, 300, não é. O site avisa e sugere 296.",
            ]},
            {"titulo": "Do desenho ao PDF", "paragrafos": [
                "Veja a pré-visualização e, quando estiver certo, carregue em {t:web_galeria_usar}. O desenho fica como modelo, exatamente como se tivesse carregado um PDF seu. A partir daí escolhe {t:de} e {t:ate}, um prefixo se vender por blocos, {t:web_marcas} se for cortar, o nome dos ficheiros e {t:gerar}.",
                "Se deixar os campos vazios, o site pergunta se quer usar o texto de exemplo. Leia bem essa pergunta: ninguém quer imprimir 500 bilhetes com prémios inventados.",
                "Ao imprimir, escolha «Tamanho real» ou 100 %. Para bilhetes que vão andar em bolsos, um papel de 160 g/m² aguenta melhor do que o papel normal; confirme o que a sua impressora aceita.",
            ]},
            {"titulo": "Um exemplo do princípio ao fim", "paragrafos": [
                "A comissão de uma festa de bairro quer vender 400 bilhetes a 1 euro, com um cabaz, um presunto e uma garrafa de vinho como prémios. Abre a galeria, escolhe Arraial, escreve o título e o nome da comissão, os três prémios, a data do último dia da festa e o preço. Fica com 5 bilhetes por folha.",
                "Depois de carregar no botão que usa o desenho, pede os números de 1 a 400, liga as marcas de corte e dá aos ficheiros o nome «Arraial». Saem 80 folhas em dois PDFs, o primeiro com 300 números e o segundo com 100, num ZIP. Imprime, corta uma folha de cada vez e distribui blocos de 20 bilhetes por cada vendedor, anotando na folha de controlo quem ficou com que bloco.",
            ]},
            {"titulo": "Se a galeria não chegar", "paragrafos": [
                "Os desenhos prontos deixam mudar o texto, a cor dos números e juntar o logótipo, mas não mover as peças. Se precisa disso, use o {editor} e desenhe o seu bilhete, ou faça-o no programa de que gosta e carregue o PDF.",
                "Quando os bilhetes estiverem feitos, um {cartaz} com os mesmos prémios e a mesma data ajuda a vender.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numerar milhares de rifas sem duplicar páginas",
        "resumo": "Como numerar 5000 bilhetes ou mais: ficheiros separados, contas às folhas, séries para vendedores, corte, controlo de vendas e gráfica.",
        "seccoes": [
            {"titulo": "O problema das rifas grandes", "paragrafos": [
                "Com cinquenta bilhetes, escrever os números à mão ainda passa. Com 5000, duplicar páginas num programa de design e mudar número a número leva horas, e basta uma distração para haver dois bilhetes iguais. No dia do sorteio, dois donos para o mesmo número é o pior que pode acontecer.",
                "O gerador faz o contrário: desenha o bilhete uma vez e escreve cada número no sítio. Aceita até {max_numeros} números por pedido.",
            ]},
            {"titulo": "Preparar o pedido", "paragrafos": [
                "Na página {criar:para criar as rifas}, carregue o modelo em PDF e o ficheiro dos algarismos, ou escolha um desenho da galeria. Depois escreva 1 em {t:de} e 5000 em {t:ate}. Confirme o campo {t:algarismos}: com 4, o primeiro sai 0001 e o último 5000. Se quiser todos com cinco casas, escreva 5.",
                "Antes de gerar, o resumo por baixo dos campos diz quantos números, quantos PDFs e quantas folhas vão sair. É o sítio certo para apanhar um zero a mais.",
            ]},
            {"titulo": "Quantas folhas e quantos ficheiros", "paragrafos": [
                "O número de folhas depende de quantos bilhetes cabem em cada uma. Para 5000 bilhetes:",
            ], "lista": [
                "5 por folha: 1000 folhas.",
                "8 por folha: 625 folhas.",
                "10 por folha: 500 folhas.",
            ]},
            {"titulo": "Porque saem vários PDFs", "paragrafos": [
                "Por omissão está escolhido {t:modo_varios}, com um máximo de 300 números por ficheiro. Com 5000 bilhetes e 5 por folha saem 17 ficheiros: dezasseis com 300 números e o último com os 200 finais, de 4801 a 5000. A numeração continua de um ficheiro para o outro, e descarrega-se tudo num ZIP.",
                "Os ficheiros pequenos são úteis: entrega um a cada voluntário, repete só o que encravou na impressora e abre cada um sem esperar. Se a gráfica preferir um único documento, escolha {t:modo_unico}. O máximo por ficheiro tem de ser múltiplo dos bilhetes por folha; se não for, o site diz e sugere um valor.",
                "Sobre o tempo: nas nossas medições, no alojamento atual, 5000 números ficaram prontos em cerca de dez segundos. Pode demorar mais, porque o servidor faz uma geração de cada vez e pode haver alguém à frente.",
            ]},
            {"titulo": "Séries para vários vendedores", "paragrafos": [
                "Em {t:web_prefixos}, escreva por exemplo A-, B-, C-. Cada série repete o intervalo e tem os seus próprios PDFs: A-0001, B-0001, C-0001. Atenção às contas: três séries de 1 a 1000 são 3000 bilhetes. O prefixo aceita letras, espaço, ponto, hífen e barra, até 6 caracteres, sem algarismos.",
                "Se preferir uma numeração única, não use prefixo e distribua intervalos: 1 a 100 para uma pessoa, 101 a 200 para outra. Fica mais fácil sortear depois.",
            ]},
            {"titulo": "Cortar sem baralhar", "paragrafos": [
                "Ligue {t:web_marcas} se o modelo é de um só bilhete: o gerador afasta os bilhetes e desenha traços curtos nas margens para a guilhotina. Precisa de pelo menos 3 mm de margem.",
                "Os números seguem a ordem de leitura de cada folha: a primeira tem 0001 a 0005, a segunda 0006 a 0010. Se cortar um maço inteiro de uma vez, cada monte fica com números de cinco em cinco. Para ter blocos seguidos, corte uma folha de cada vez, ou conte com o tempo de juntar os montes por ordem.",
            ]},
            {"titulo": "Uma folha de teste poupa uma resma", "paragrafos": [
                "Antes de imprimir centenas de folhas, imprima a primeira e a última. Meça um bilhete, corte-o, leia o número no talão e na parte principal e veja se a impressora não cortou nada junto à beira. Confirme também que o último ficheiro acaba no número que pediu.",
                "Guarde o ZIP até ao sorteio. Se um maço se molhar ou se perder, imprime de novo apenas o ficheiro desse intervalo, sem gerar tudo outra vez e sem criar números repetidos.",
            ]},
            {"titulo": "Controlar e mandar para a gráfica", "paragrafos": [
                "Descarregue a lista com {t:web_exportar_csv} e a {t:web_folha_controlo}, que leva 36 bilhetes por página. Com séries e números saltados, ambas seguem o mesmo pedido.",
                "Se for para uma gráfica, o botão {t:web_ficha_descarregar} cria um resumo da encomenda para preencher e enviar com os PDFs. A numeração já vai incluída: avise para não voltarem a numerar. Peça uma prova e confirme que imprimem a 100 %.",
                "Quem gera muitos conjuntos a partir de um programa pode usar a {api:API pública}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Rifas com o logótipo e as cores do seu clube",
        "resumo": "Ponha o logótipo em cada bilhete, mude a cor dos números e distinga séries por cor. Funciona com modelos do Canva, da galeria ou do editor.",
        "seccoes": [
            {"titulo": "Porque vale a pena", "paragrafos": [
                "Numa terra pequena pode haver três rifas a circular na mesma semana. Um bilhete com o emblema do clube e as cores da casa reconhece-se antes de se ler o número, e dá mais confiança a quem compra.",
                "Não precisa de refazer o desenho para isso. O gerador põe a cor e o logótipo por cima do modelo que já tem, sem mexer na posição dos números. O modelo pode vir do Canva, da galeria ou do {editor}.",
            ]},
            {"titulo": "A cor dos números", "paragrafos": [
                "No passo dos números há o campo {t:web_cor_numeros}. Escolha uma cor e todos os números saem nessa cor em vez da original. Funciona com qualquer modelo, também com folhas já montadas.",
                "Escolha uma cor escura. Amarelo ou cor de laranja clara sobre fundo branco leem-se mal, sobretudo à noite numa festa. Se a cor do clube é clara, use-a no desenho e deixe os números escuros.",
            ]},
            {"titulo": "O logótipo", "paragrafos": [
                "O campo {t:web_logotipo} aparece quando o modelo é de um só bilhete, repetido na folha. É o caso dos desenhos da galeria, do editor e de muitos modelos do Canva. Aceita PNG ou JPG até 2 MB, e o PNG mantém a transparência, por isso um emblema sem fundo fica melhor.",
                "Em {t:web_logo_posicao}, a opção {t:web_precario_auto} procura um sítio onde o emblema não tape o número; se preferir, escolha um canto. Acerte a dimensão em {t:web_logo_tamanho}, entre 10 % e 40 % da altura do bilhete. O logótipo sai em todos os bilhetes, não só no primeiro.",
                "Se o seu PDF já tem vários bilhetes por página, o campo não aparece. Nesse caso ponha o emblema no desenho antes de exportar, ou exporte um bilhete só e deixe o gerador montar a folha.",
            ]},
            {"titulo": "Cores por série", "paragrafos": [
                "Se vende blocos diferentes, escreva os prefixos em {t:web_prefixos}, por exemplo A-, B-, e ligue {t:web_cor_serie}. Cada série fica com a sua cor no prefixo e nos algarismos. Nesse caso a cor da série ganha à cor dos números.",
                "É útil para separar bilhetes de adulto e de criança, duas secções do clube ou dois sorteios no mesmo dia. Quem está na banca vê logo de que série é o talão que tem na mão.",
            ]},
            {"titulo": "Ver antes de imprimir", "paragrafos": [
                "Carregue em {t:previa} depois de cada mudança. Confirme que o emblema não tapa o número, o preço nem a data. Se tapar um número, o site avisa; mude de canto ou diminua o tamanho. Uma imagem pequena esticada fica desfocada no papel, por isso use o ficheiro original e não uma captura tirada de uma rede social.",
                "Se for imprimir a preto e branco, imagine o resultado: duas cores diferentes podem dar o mesmo cinzento. Nesse caso confie no prefixo, não na cor, para distinguir as séries.",
            ]},
            {"titulo": "Três exemplos", "paragrafos": [
                "Um clube de futebol com camisola azul usa um desenho claro da galeria, números em azul-escuro e o emblema no canto superior direito. São 800 bilhetes, 160 folhas a 5 por folha, todos com a mesma cara.",
                "Uma escola vende bilhetes para a festa e para o passeio de finalistas. Usa o mesmo modelo, prefixos F- e P-, cor por série e o logótipo da associação de pais. Na banca ninguém troca os blocos, e o dinheiro de cada um conta-se à parte.",
                "Uma paróquia já tem o desenho feito no Canva, com o vitral da igreja. Não quer mudar nada no desenho: escolhe apenas um vermelho escuro para os números, igual ao do título, e gera.",
            ]},
            {"titulo": "O que fica guardado", "paragrafos": [
                "O logótipo serve para gerar e segue as regras dos outros ficheiros da sessão: sai do servidor com {t:limpar} ou depois de {min} minutos sem atividade. A ligação copiada leva a cor escolhida, mas nunca o logótipo.",
                "Há ainda uma caixa opcional, {t:web_assinatura}, desligada por omissão. Se preferir um bilhete só com o nome do clube, deixe-a assim.",
                "Para anunciar a rifa com a mesma imagem, faça um {cartaz} e use o emblema também aí, para que as pessoas o reconheçam logo. Depois, {criar:gere os bilhetes}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Que preço pôr na rifa? Faça as contas antes",
        "resumo": "Calcule receita, lucro e bilhetes necessários para cobrir os custos antes de imprimir, com exemplos e uma margem para os que ficam por vender.",
        "seccoes": [
            {"titulo": "A pergunta que se salta", "paragrafos": [
                "Escolhe-se um prémio, diz-se «vendemos a 2 euros» e imprimem-se os bilhetes. Só no fim se descobre que era preciso vender quase todos para pagar o prémio. A {calculadora} responde antes: quantos bilhetes tem de vender para não perder dinheiro e quanto sobra se correr bem.",
                "Tudo é calculado no seu browser. Nenhum destes valores é enviado ao servidor, e pode escolher a moeda.",
            ]},
            {"titulo": "O que preencher", "paragrafos": [
                "São cinco campos:",
            ], "lista": [
                "{t:web_calc_custo_premios}: o que vai pagar pelos prémios. Prémios oferecidos contam zero.",
                "{t:web_calc_outros_custos}: impressão, papel, licença, aluguer da banca.",
                "{t:web_calc_preco_bilhete}: o preço que está a pensar pedir.",
                "{t:web_calc_n_bilhetes}: quantos vai pôr à venda.",
                "{t:web_calc_percentagem}: que parte acredita vender.",
            ]},
            {"titulo": "Um exemplo com contas", "paragrafos": [
                "Uma associação gasta 250 euros em prémios e 50 euros em impressão e licença. Pensa em 500 bilhetes a 2 euros. Os custos são 300 euros. Vendendo tudo, a receita é 1000 euros e o lucro 700. Para cobrir os custos bastam 150 bilhetes.",
                "Agora a versão cautelosa. Se vender 70 %, são 350 bilhetes, 700 euros de receita e 400 de lucro. É este número que convém usar para prometer alguma coisa, como o equipamento novo ou o passeio. O resto é bónus.",
            ]},
            {"titulo": "Quando as contas não fecham", "paragrafos": [
                "Outra ideia: prémios de 600 euros, 50 de outros custos e 500 bilhetes a 1 euro. Vendendo tudo entram 500 euros e saem 650. A calculadora avisa que há prejuízo, em vez de deixar o número negativo passar despercebido. Para cobrir os custos seriam precisos 650 bilhetes, mais do que os que há.",
                "Há três saídas: subir o preço para 2 euros (bastam 325 bilhetes), baixar o custo dos prémios ou pedir a comerciantes da terra que os ofereçam. Experimente cada uma; os resultados mudam enquanto escreve.",
            ]},
            {"titulo": "Escolher o preço", "paragrafos": [
                "O preço certo é o que as pessoas pagam sem pensar muito naquele sítio. Um euro vende depressa, mas exige muita gente. Cinco euros pedem um prémio que se veja. Pense também no troco: preços redondos poupam confusões numa banca.",
                "Quanto ao número de bilhetes, conte vendedores e tempo. Dez pessoas que vendam 40 bilhetes cada são 400, não 2000. Imprimir a mais custa papel e dá mais números sem dono no sorteio.",
            ]},
            {"titulo": "Os custos que ficam esquecidos", "paragrafos": [
                "As contas falham quase sempre por baixo. Além dos prémios, pense no papel e nos tinteiros ou na fatura da gráfica, na licença ou comunicação, quando exigida, e em qualquer taxa de pagamento que use. Some tudo em {t:web_calc_outros_custos}.",
                "Um prémio oferecido não custa dinheiro, mas convém combinar quem o entrega e até quando. Se a oferta falhar, é a associação que tem de o comprar, por isso faça uma segunda conta com esse valor incluído.",
                "Compare também cenários antes de decidir. Com os custos de 300 euros do exemplo, 500 bilhetes a 1 euro vendidos a 70 % deixam 50 euros. A 2 euros, com a mesma percentagem, deixam 400. Se acha que a 2 euros só vende metade, ficam 200, ainda assim quatro vezes mais.",
            ]},
            {"titulo": "Depois de vender: conferir o dinheiro", "paragrafos": [
                "Na mesma página, a secção {t:web_reconciliar_titulo} compara o dinheiro entregue com o esperado. Escreva o preço, quantos bilhetes a pessoa vendeu e quanto entregou. Se vendeu 40 a 2 euros, esperam-se 80; se entregou 76, faltam 4.",
                "Fazer isto vendedor a vendedor, no momento da entrega, evita procurar a diferença no fim, quando já ninguém se lembra.",
            ]},
            {"titulo": "Da calculadora aos bilhetes", "paragrafos": [
                "Quando os números fizerem sentido, o botão de criar bilhetes leva-o ao {criar:gerador} com o intervalo já pronto. Lá, se preencher {t:web_preco_cada}, volta a ver o que a rifa rende.",
                "A calculadora não inclui impostos nem sabe as regras da sua terra. Se a rifa for grande, fale com quem faz as contas da associação e confirme a licença.",
                "Guarde os valores que usou num papel, junto da ata ou das contas. No ano seguinte sabe quanto gastou, quantos bilhetes pôs à venda e quantos vendeu de facto, e a percentagem deixa de ser um palpite. Se no primeiro ano vendeu 310 de 500, comece o segundo com 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Código QR de verificação em cada bilhete de rifa",
        "resumo": "O que o QR do gerador confirma quando se lê, o que não confirma, como ligá-lo e o que fazer para evitar discussões à porta e no sorteio.",
        "seccoes": [
            {"titulo": "O que é", "paragrafos": [
                "O gerador pode pôr um código QR num canto de cada bilhete. Cada código é diferente e está assinado: junta a rifa, a série e o número. Quem o lê com a câmara do telemóvel abre uma página simples que mostra a que rifa e a que número corresponde, e se o código é válido.",
                "Se alguém inventar um número ou alterar o conteúdo do código, a assinatura não bate certo e a página diz que o código é inválido ou foi alterado. Não é preciso aplicação nenhuma nem equipamento especial.",
            ]},
            {"titulo": "O que não confirma", "paragrafos": [
                "Convém ser claro com toda a gente. A página não diz que o bilhete foi pago nem que ganhou: isso continua a ser com quem organiza. Um bilhete copiado ou refeito por outra pessoa mostra o mesmo código, por isso o QR não serve para decidir sozinho quem tem razão.",
                "Em caso de dúvida, o que resolve é o talão e a lista de vendas: quem ficou com aquele número, quando pagou e a quem. O QR é uma ajuda para confirmar os dados do bilhete, não substitui esse registo.",
            ]},
            {"titulo": "Como ligar", "paragrafos": [
                "Na página {criar:para criar as rifas}, escolha o modelo e os números como habitualmente. Se o modelo é de um só bilhete repetido na folha, aparece a caixa {t:web_qr} entre as opções. Ligue-a. Em {t:web_qr_posicao}, a opção {t:web_precario_auto} foge dos números; também pode escolher um canto e mudar {t:web_qr_tamanho}. Veja sempre a pré-visualização, para o código não tapar nada importante.",
                "Há um limite próprio: até {max_qr} números por pedido com QR, menos do que os {max_numeros} sem ele. Se a caixa não aparecer, ou o modelo já tem vários bilhetes por página, ou a opção não está ativa no serviço.",
            ]},
            {"titulo": "O identificador da rifa", "paragrafos": [
                "Ao ligar o QR, o campo {t:web_qr_id} é preenchido com oito caracteres. Aparece na página que o código abre e distingue a sua rifa de outras com o mesmo nome: há muitas «Rifas de Natal».",
                "Divulgue-o no cartaz ou nas redes da associação, para quem compra poder comparar. Se for igual, só mostra que a rifa é a mesma, não que o bilhete é verdadeiro. Guarde-o também para si: para reimprimir a mesma rifa tem de usar o mesmo identificador.",
            ]},
            {"titulo": "Testar antes de imprimir tudo", "paragrafos": [
                "Imprima uma folha a 100 % e leia dois ou três códigos com telemóveis diferentes. Se custar a ler, aumente o tamanho do QR ou mude-o para uma zona com fundo claro. Papel brilhante e pouca luz dificultam a leitura.",
                "Confirme que o número na página é o mesmo que está impresso no bilhete. É um teste de um minuto e apanha, por exemplo, uma folha antiga misturada com as novas.",
            ]},
            {"titulo": "Como usar no dia", "paragrafos": [
                "Numa porta com muita gente, leia o código dos bilhetes que levantam dúvidas, não de todos. Compare três coisas: o nome da rifa, o identificador e o número. Depois procure o número na sua folha de controlo.",
                "Quando entregar um prémio, peça o bilhete, confira o talão correspondente e só depois o QR. Para o sorteio em si, há a {sorteio:página do sorteio}. Se dois bilhetes aparecerem com o mesmo número, decida pelo registo de venda, não por quem mostra o código primeiro.",
            ]},
            {"titulo": "Reimprimir sem confusões", "paragrafos": [
                "Às vezes falta um bloco, ou a impressora estragou uma folha. Gere outra vez só o intervalo em falta, com o mesmo nome de ficheiros, os mesmos prefixos e o mesmo identificador. Assim a página que o código abre continua a dizer o mesmo que a dos bilhetes já distribuídos.",
                "Destrua as folhas estragadas. Dois bilhetes iguais à solta são a discussão que se queria evitar, com ou sem QR.",
            ]},
            {"titulo": "Precisa mesmo de QR?", "paragrafos": [
                "Para uma rifa de turma com 100 bilhetes vendidos a colegas e familiares, o talão chega e sobra. O QR faz mais sentido quando os bilhetes passam por muitas mãos, se vendem a desconhecidos ou têm um prémio de valor, e quando há quem os confirme à porta.",
                "Se usar QR, explique aos vendedores o que ele faz e o que não faz. Uma frase chega: confirma os dados do bilhete, não o pagamento. Assim ninguém promete ao comprador mais do que isso.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Sorteio de rifa que qualquer pessoa pode conferir",
        "resumo": "Como sortear os números de uma rifa de forma repetível: código público do drand, números por vender, vários prémios e a ligação para conferir.",
        "seccoes": [
            {"titulo": "Porque há desconfianças", "paragrafos": [
                "Alguém tira um papel de um saco, ganha o primo do tesoureiro, e há quem não acredite. Mesmo quando tudo foi honesto, quem não estava lá não tem forma de saber. A solução não é pedir confiança: é fazer um sorteio que se possa repetir.",
                "A página {sorteio} funciona assim. O resultado depende só de quatro coisas: o intervalo de números, os números deixados de fora, quantos se sorteiam e um código público do sorteio. Com os mesmos dados saem sempre os mesmos números, em qualquer telemóvel. O cálculo é feito no browser.",
            ]},
            {"titulo": "O código público do sorteio", "paragrafos": [
                "Quem escolhesse o código à vontade podia experimentar vários até sair o que queria. Por isso o código só se deve conhecer depois de fechadas as vendas, e ninguém o pode controlar.",
                "A nossa sugestão é o drand, uma fonte pública de números ao acaso que publica um valor novo a intervalos regulares. O botão {t:web_sorteio_drand} escreve algo que começa por «drand:», com o número da ronda e o respetivo valor. Usar o botão liga o seu browser a um serviço externo, que recebe o seu endereço IP.",
                "O importante é anunciar antes: «o sorteio usa o drand no sábado às 21h, depois de fechar as vendas». Se escrever um código à mão, tem de ser algo que ninguém controle.",
            ]},
            {"titulo": "Passo a passo", "paragrafos": ["No exemplo, venderam-se os números de 1 a 500, menos alguns, e há três prémios."], "lista": [
                "Escreva 1 em {t:de} e 500 em {t:ate}.",
                "Em {t:web_sorteio_quantos}, escreva 3.",
                "Em {t:web_saltar}, escreva os que ficaram por vender, por exemplo 13, 100-110.",
                "Mostre essa lista aos participantes antes de obter o código.",
                "À hora anunciada, carregue em {t:web_sorteio_drand}.",
                "Carregue em {t:web_sorteio_sortear} e leia os números pela ordem em que saem.",
            ]},
            {"titulo": "Um prémio de cada vez", "paragrafos": [
                "Se quiser fazer suspense e sortear cada prémio num momento diferente, ligue {t:web_sorteio_premios}. Cada prémio fica com o seu código e confere-se à parte. O botão {t:web_sorteio_ler_voz} lê o número, o que ajuda numa sala com barulho.",
                "Se a rifa tem séries, como A- e B-, combine antes se há um sorteio por série. A página sorteia números, não letras.",
            ]},
            {"titulo": "Um exemplo de anúncio", "paragrafos": [
                "Ponha no cartaz e nas redes uma frase como esta: «Vendas até sábado às 20h. Sorteio às 21h, na sede, com o código do drand obtido nessa hora. Os números por vender ficam de fora e a lista é afixada antes.» Fica tudo combinado antes de haver um vencedor, que é o que dá força ao resultado.",
            ]},
            {"titulo": "O que este sorteio não faz", "paragrafos": [
                "Uma página que sorteia números não dá valor legal a uma rifa nem substitui uma autorização. Em Portugal, a licença pede-se à câmara municipal, que pode exigir outra forma de sortear ou um júri. Combine o método com ela antes de vender.",
                "Também não sabe quem comprou o quê. Entram números, saem números. A lista de quem pagou continua a ser a sua, na folha de controlo ou no CSV. Antes de entregar um prémio, confira o talão com o número.",
            ]},
            {"titulo": "Partilhar e conferir", "paragrafos": [
                "Depois de sortear, copie ou partilhe a ligação com {t:web_sorteio_partilhar}. Quem a abrir vê os mesmos dados e o mesmo resultado, mesmo que não tenha estado na sala. Publique também o intervalo, a lista dos números saltados e o código.",
                "Quem quiser ir mais longe pode confirmar no drand o valor daquela ronda e repetir o cálculo com o método descrito na própria página, sem precisar deste site.",
                "Para a cerimónia, pode ainda descarregar um {t:web_cartao_titulo}, com o prémio e o número sorteado, para mostrar no palco.",
            ]},
            {"titulo": "O que dizer na sala", "paragrafos": [
                "Explique o sorteio em três frases antes de carregar no botão: os números vendidos são estes, o código vem de uma fonte que ninguém da organização controla, e qualquer pessoa pode repetir o sorteio em casa com a ligação. Depois projete o ecrã ou mostre o telemóvel a quem está perto.",
                "Não repita o sorteio porque o vencedor não está presente. O combinado é o que saiu. Escreva nas regras, antes de vender, o que acontece a um prémio que ninguém levanta e até quando se pode levantar. Ainda não tem bilhetes? {criar:Crie-os aqui}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Gerador de rifas sem conta: o que fica guardado",
        "resumo": "Não há registo nem palavra-passe. Saiba o que acontece ao modelo, aos PDFs e ao que fica no browser, e como apagar tudo quando terminar.",
        "seccoes": [
            {"titulo": "Sem registo", "paragrafos": [
                "Para fazer rifas não devia ser preciso entregar um e-mail. No gerador não há contas nem palavras-passe: abre a página, carrega os ficheiros, escolhe os números e descarrega. Uma escola, uma associação ou uma gráfica usam-no da mesma forma.",
                "Sem conta há uma consequência que convém saber: não existe um arquivo seu no site. O PDF que descarregou é a sua cópia. Guarde-o.",
            ]},
            {"titulo": "O que acontece aos seus ficheiros", "paragrafos": [
                "O modelo e os algarismos vão para uma sessão temporária no servidor, porque é lá que os PDFs são feitos. São apagados depois de {min} minutos sem atividade, ou logo que carregue em {t:limpar}. O site avisa quando a sessão está perto de expirar e deixa continuar.",
                "Se fechar a página sem querer e voltar pouco depois no mesmo browser, a sessão pode ser retomada. Passado o prazo, carregue os ficheiros outra vez.",
            ]},
            {"titulo": "Limpar tudo", "paragrafos": [
                "O botão {t:limpar} apaga o modelo, os algarismos e os ficheiros gerados e repõe os campos. Apaga também a cópia dos algarismos guardada no browser. Use-o quando trabalhar num computador partilhado, como o da junta, da biblioteca ou da escola.",
                "Descarregue primeiro os PDFs. Depois de limpar, não há como recuperar.",
            ]},
            {"titulo": "O que fica no seu browser", "paragrafos": [
                "Para não repetir o trabalho, o browser lembra a língua, o tema, os últimos valores do formulário e pode guardar o ficheiro dos algarismos. Nada disso vai para uma conta.",
                "Se carregar em {t:web_guardados_guardar}, o modelo, os algarismos e as opções ficam com um nome na secção {t:web_guardados_titulo}, só nesse browser. Para passar para outro aparelho pode pedir um código: vão apenas o nome e as opções, nunca os ficheiros, e o código dura 90 dias.",
                "Há duas ligações que também guardam alguma coisa. {t:web_copiar_ligacao} mete os números e as opções no próprio endereço. A partilha de um desenho do {editor}, quando existe, guarda-o 90 dias sem as imagens.",
            ]},
            {"titulo": "O que o site conta", "paragrafos": [
                "Para saber se o serviço é usado, registam-se contagens: visitas, gerações, descargas, a língua, o tema, o tipo de ecrã e o código do país. A política diz que não se guardam endereços IP nem nomes de ficheiros nem o conteúdo deles. O endereço IP é usado em memória, por instantes, para limitar pedidos e travar abusos, e o fornecedor de alojamento pode registá-lo nos seus registos técnicos.",
                "A {privacidade:política de privacidade} é o texto que vale. Leia-a, sobretudo se representa uma escola ou uma entidade com regras próprias sobre dados.",
                "Nos artigos do blog, a imagem do vídeo vem deste site. O leitor do YouTube só abre depois de carregar nela, e a partir daí o seu browser fala com o YouTube.",
            ]},
            {"titulo": "Trabalhar a várias mãos", "paragrafos": [
                "Sem contas, a partilha faz-se com ficheiros. Quem prepara a rifa envia o PDF a quem imprime, e a lista CSV a quem regista as vendas. Para outra pessoa repetir o trabalho, junte o modelo, o ficheiro dos algarismos e a ligação copiada, que traz os números e as opções.",
                "Cada separador do browser tem a sua sessão, por isso pode preparar duas rifas diferentes lado a lado sem que uma substitua a outra.",
            ]},
            {"titulo": "Os limites", "paragrafos": [
                "Gratuito e sem conta não quer dizer sem limites. Cada ficheiro pode ter até {upload_mb} MB, cada pedido até {max_numeros} números, há um máximo de pedidos por minuto e o servidor faz uma geração de cada vez. Para o uso normal de uma rifa quase nunca se nota.",
                "Se os dados dos compradores o preocupam, repare que o gerador não os pede. A lista de nomes e contactos é sua: fica no CSV ou na folha de papel. Trate-a com cuidado, recolha só o que precisa e destrua-a quando já não fizer falta.",
                "Quando estiver pronto, {criar:comece por aqui}. Se ficar com dúvidas, há as {faq:perguntas frequentes}.",
            ]},
            {"titulo": "Uma rotina para um computador de todos", "paragrafos": [
                "Numa sede de associação, o mesmo computador serve várias pessoas. Uma rotina curta evita que o trabalho de uma apareça à seguinte:",
            ], "lista": [
                "Gere os PDFs e descarregue o ZIP.",
                "Copie os ficheiros para uma pen ou envie-os a quem os vai imprimir.",
                "Carregue em {t:limpar}.",
                "Apague o ZIP da pasta de transferências, que é do computador e não do site.",
            ]},
        ],
    },
}
