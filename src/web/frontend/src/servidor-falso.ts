// Um servidor falso (em memória) para os testes: responde às rotas de src/web com os mesmos JSON, sem rede.
import { vi } from "vitest";
import type { Campos, NovoComentario, Sessao, Trabalho } from "./api";

/** Os `<title>` do servidor (`/api/titulos`, ver `seo.titulos`): só os caminhos que os testes visitam. */
export const TITULOS: Record<string, Record<string, string>> = {
  pt: {
    ...Object.fromEntries(
      (
        [
          ["/tutorial", "Tutorial — Passo a passo"],
          ["/sobre", "Acerca de — Gratuito e privado"],
          ["/sorteio", "Sorteio"],
          ["/changelog", "Changelog"],
          ["/comentarios", "Comentários"],
          ["/cartaz", "Cartaz da festa"],
          ["/cartela-de-rifa", "Cartela de rifa de 100 números para imprimir"],
          ["/quadro-de-numeros", "Quadro de números da rifa: livres e ocupados"],
          ["/calendario-de-atividades", "Calendário de atividades"],
          ["/perguntas-frequentes", "Perguntas frequentes"],
          ["/glossario-de-rifas", "Glossário de termos da rifa"],
          ["/termos", "Página termos"],
          ["/blog", "Blog"],
          ["/como-usar-o-gerador-de-rifas", "Como fazer bilhetes de rifa numerados em 4 passos"],
          ["/como-fazer", "Como fazer uma rifa: guias passo a passo"],
          ["/rifas-para-escolas", "Como fazer uma rifa para a escola"],
        ] as const
      ).map(([caminho, nome]) => [caminho, `${nome} | Gerador de Rifas`]),
    ),
    "/": "Bilhetes de rifa numerados, prontos a imprimir | Gerador de Rifas",
    "/criar": "Gerador de Rifas: bilhetes numerados em PDF do seu Canva",
  },
  en: { "/criar": "Raffle Generator: numbered raffle tickets as PDF from Canva" },
};

export const TEXTOS: Record<string, Record<string, string>> = {
  pt: {
    app_nome: "Gerador de Rifas",
    m_idioma: "Idioma",
    mi_tema: "Tema",
    mi_tema_claro: "Claro",
    mi_tema_escuro: "Escuro",
    web_tema_auto: "Automático",
    web_visual: "Estilo",
    web_termos: "Termos",
    web_privacidade: "Privacidade",
    web_contacto: "Contacto",
    web_donativo: "Donativo",
    web_donativo_chamada: "Foi útil? Ajude a pagar o alojamento com um donativo.",
    web_topo: "Voltar ao topo",
    web_algarismos_lembrados: "Reutilizámos os algarismos da última vez ({nome}).",
    web_prefixos: "Prefixo ou séries",
    web_prefixos_dica: "Texto antes dos algarismos.",
    web_saltar: "Saltar números",
    web_sufixo: "Sufixo",
    web_sufixo_dica: "Texto depois dos algarismos (0001-A), igual em todas as séries.",
    web_passo: "De quanto em quanto",
    web_passo_dica: "De 2 em 2: 0001, 0003, 0005…",
    web_verso: "Texto do verso",
    web_verso_dica: "Regras, levantamento dos prémios ou contactos, impressos atrás de cada bilhete.",
    web_verso_imprimir: "Imprima dos dois lados e escolha «virar pela margem comprida».",
    web_textos: "Um texto diferente em cada bilhete",
    web_textos_dica:
      "Nomes, mesas ou lugares, de uma folha de cálculo gravada em CSV. Cada linha dá um bilhete.",
    web_textos_privacidade:
      "Só a coluna escolhida vai ao servidor, para fazer o PDF, e não fica guardada. Se recarregar a página, abra a lista outra vez.",
    web_textos_coluna: "Coluna com o texto",
    web_textos_cabecalho: "A primeira linha tem os títulos",
    web_textos_x: "Posição, da esquerda para a direita",
    web_textos_y: "Posição, de cima para baixo",
    web_textos_tamanho: "Tamanho máximo da letra",
    web_textos_lidas: "Linhas na lista: {n}",
    web_textos_sem: "Sem texto nesta coluna: {n}",
    web_textos_retirar: "Retirar a lista",
    web_textos_ajustar: "Mudar «Até» para {n}",
    web_textos_a_mais:
      "A lista tem mais linhas do que bilhetes. Linhas: {linhas}. Bilhetes: {bilhetes}. Linhas que ficam de fora: {n}.",
    web_textos_a_menos:
      "A lista tem menos linhas do que bilhetes. Linhas: {linhas}. Bilhetes: {bilhetes}. Bilhetes que saem sem texto: {n}.",
    err_textos_muitos: "Com uma lista, no máximo {max} bilhetes de cada vez.",
    err_textos_letra:
      "Há textos com carateres que não se conseguem imprimir. Linhas da folha de cálculo: {linhas}. Corrija-os e abra a lista outra vez.",
    err_textos_comprido:
      "Há textos que não cabem nesta posição do bilhete, nem com a letra mais pequena. Linhas da folha de cálculo: {linhas}. Encurte-os ou mude a posição.",
    err_textos_modelo:
      "Neste modelo não se percebe onde acaba cada bilhete, e os textos podiam ficar fora do sítio. Use um modelo com um só bilhete: a folha enche-se sozinha.",
    aviso_textos_tapam:
      "Há textos por cima do número, do logótipo, do QR ou do código de barras. Mude a posição ou diminua a letra.",
    err_passo: "«De quanto em quanto»: escreva um número inteiro de 1 a {max}.",
    web_preco_cada: "Preço de cada bilhete (opcional)",
    web_cor_serie: "Uma cor para cada série",
    web_ordem: "Ordem dos números",
    web_ordem_folha: "Folha a folha",
    web_ordem_pilha: "Por pilha",
    web_ordem_dica: "Por pilha: corte juntas todas as folhas de cada PDF e cada monte sai já por ordem.",
    web_marcas: "Marcas de corte",
    web_picotada: "Folha já picotada",
    web_picotada_nenhuma: "Não, vou cortar",
    web_picotada_formato: "{w} × {h} mm · {n} por folha {papel}",
    web_picotada_talao: "com talão",
    web_desvio_x: "Desvio para a direita (mm)",
    web_desvio_y: "Desvio para baixo (mm)",
    web_desvio_dica: "Imprima a página de teste e compare-a com a folha picotada.",
    web_folha_teste: "Página de teste",
    web_sorteio: "Sorteio",
    web_modelos_t: "Modelos de rifa para imprimir, já numerados",
    web_modelos_intro:
      "São 25 desenhos originais de rifa com talão. Escolha um, escreva o nome, os prémios e a data, e o gerador numera os bilhetes e faz o PDF para imprimir. Não precisa de conta nem de saber desenhar.",
    web_modelos_natal: "Natal, inverno e magusto",
    web_modelos_verao: "Santos Populares, arraial e verão",
    web_modelos_escola: "Escola, bombeiros e futebol",
    web_modelos_outras: "Outras ocasiões",
    web_modelos_folha_t: "Como fica na folha",
    web_modelos_folha:
      "Cada bilhete tem a rifa e o talão lado a lado, com o mesmo número nos dois: o talão fica com quem vende e a rifa com quem compra. O gerador arruma vários bilhetes por folha, mostra a folha antes de gerar e, se quiser, acrescenta marcas de corte para a guilhotina ou a tesoura. Os números seguem a ordem que escolher e o PDF sai pronto para a impressora de casa ou para a gráfica.",
    web_modelos_passo1: "Carregue no desenho de que gostar: o gerador abre com ele já escolhido.",
    web_modelos_passo2:
      "Escreva o nome da rifa, quem organiza, os prémios e a data, e carregue em «Usar este desenho».",
    web_modelos_passo3: "Diga até que número quer, dê um nome aos ficheiros, gere e descarregue o PDF.",
    web_modelos_canva: "Já tenho um modelo feito no Canva. Posso usá-lo?",
    web_modelos_canva_r:
      "Sim. Exporte o desenho em PDF com o número 0001 nos sítios onde o número deve ficar e carregue-o no gerador em vez de escolher um destes.",
    web_modelos_logo: "Posso pôr o logótipo da associação?",
    web_modelos_logo_r: "Sim. Há um campo para o logótipo, em PNG ou JPG, que sai impresso em cada rifa.",
    web_modelos_papel: "Que papel devo usar?",
    web_modelos_papel_r:
      "O papel A4 normal serve. Se os bilhetes vão andar em bolsos, um papel mais grosso, como o de 160 g/m², aguenta melhor. Confirme o que a sua impressora aceita.",
    web_modelos_alt: "Modelo de rifa «{nome}», com talão",
    web_calc_criar: "Criar {n} bilhetes numerados",
    web_calc_lucro_percentagem: "Lucro a vender {pct}%",
    web_calc_dividir:
      "Cada pedido leva no máximo {max} números. Para {total} bilhetes, divida por vários pedidos ({pedidos}); este botão prepara o primeiro, de 1 a {max}.",
    web_sorteio_criar: "Ainda não tem bilhetes? Crie-os aqui.",
    web_festa_rifa: "A festa também tem rifa? Crie os bilhetes numerados.",
    web_lp_ferramentas_titulo: "Para o resto da festa",
    web_sorteio_h1: "Sorteio online de números de rifa",
    web_sorteio_para_t: "Para que serve",
    web_sorteio_para:
      "Serve para sortear números: os de uma rifa, de uma tombola ou de qualquer lista numerada. Escreva o primeiro e o último número, diga quantos prémios há e o resultado aparece no ecrã. O sorteio faz-se no seu browser, sem conta. Também sorteia nomes: escolha «Nomes» e cole a lista, um por linha.",
    web_sorteio_passos_t: "Como fazer em três passos",
    web_sorteio_passo1:
      "Escreva o primeiro e o último número da rifa e quantos quer sortear. Se houver vários prémios, pode dar um código a cada um.",
    web_sorteio_passo2:
      "Depois de fechar as vendas, obtenha o código público do sorteio no drand ou escreva um código que ninguém controle.",
    web_sorteio_passo3:
      "Carregue em «{sortear}», mostre o resultado e partilhe a ligação: quem a abrir vê o mesmo vencedor.",
    web_sorteio_codigo_t: "O que é o código público do sorteio",
    web_sorteio_codigo:
      "É o texto que decide o resultado: com o mesmo intervalo, a mesma quantidade e o mesmo código saem sempre os mesmos números. Como o método é público, quem escolhesse o código poderia influenciar o resultado. Por isso o código só se deve conhecer depois de fechadas as vendas, e ninguém o pode controlar. O drand é uma fonte pública de números ao acaso que publica um valor novo a intervalos regulares. O botão escreve algo como drand:123456:8f3a…, com o número da ronda e o valor dessa ronda. Anuncie antes a hora ou a ronda que vai usar.",
    web_sorteio_vendidos_t: "Só entram os bilhetes vendidos?",
    web_sorteio_vendidos:
      "Entram todos os números entre o primeiro e o último, menos os que escrever em «{saltar}». Se ficaram bilhetes por vender, escreva-os aí, um a um ou por intervalos (por exemplo 13, 100-110). Se forem muitos, abra antes a lista dos vendidos: só entram esses. Faça essa lista antes de obter o código e mostre-a aos participantes, porque mudar a lista muda o resultado.",
    web_sorteio_legal_t: "O sorteio tem valor legal?",
    web_sorteio_legal:
      "Esta página não dá valor legal a uma rifa nem substitui uma autorização. Em muitos sítios é preciso licença, e a entidade que a dá pode exigir outra forma de sortear ou um júri. Confirme as regras locais antes de vender bilhetes.",
    web_sorteio_conferir_t: "Como conferir um resultado",
    web_sorteio_conferir:
      "Abra a ligação copiada, ou escreva os mesmos números, a mesma quantidade, os mesmos números saltados e o mesmo código, e carregue em «{sortear}». Quem quiser conferir sem este site encontra o método e o código do programa no guia do sorteio verificável.",
    web_sorteio_intro: "Sorteie números de forma verificável.",
    web_sorteio_quantos: "Quantos números sortear",
    web_sorteio_semente: "Código público do sorteio",
    web_sorteio_semente_dica:
      "Um código que ninguém escolhe. Com ele, qualquer pessoa repete o sorteio e confirma o vencedor. Depois de fechar as vendas, à hora que anunciou, carregue no botão para o obter do drand, uma fonte pública de números ao acaso. Em alternativa, escreva à mão um código que ninguém controle.",
    web_sorteio_sortear: "Sortear",
    web_sorteio_resultado: "Números sorteados, pela ordem em que saíram",
    web_sorteio_drand: "Obter o código do drand",
    web_drand_anunciado: "Anunciei uma hora ou uma ronda",
    web_drand_hora: "Data e hora anunciadas",
    web_drand_ronda: "Ou o número da ronda",
    web_drand_dica: "Com a hora, usa-se a primeira ronda que sai a partir dela.",
    web_drand_ainda: "Essa ronda ainda não saiu. Volte a carregar no botão depois de {quando}.",
    web_drand_invalida: "Escreva uma hora ou um número de ronda válidos.",
    web_drand_feito: "Ronda {ronda} do drand, publicada a {quando}.",
    web_sorteio_drand_aviso:
      "O botão do drand liga o seu browser a api.drand.sh, um serviço externo, que recebe o seu endereço IP.",
    web_sorteio_drand_erro: "Não foi possível obter o código do drand. Tente outra vez ou escreva um à mão.",
    web_sorteio_como: "Para verificar, repita o sorteio com os mesmos dados.",
    web_sorteio_ler_voz: "Ler em voz alta",
    web_sorteio_img: "Imagem do resultado",
    web_sorteio_img_formato: "Formato",
    web_sorteio_img_quadrado: "Quadrado",
    web_sorteio_img_vertical: "Vertical (histórias)",
    web_sorteio_img_premio: "Mostrar o prémio na imagem",
    web_sorteio_img_premio_linha: "Prémio: {premio}",
    web_sorteio_img_fazer: "Imagem",
    web_sorteio_img_erro: "Não foi possível fazer a imagem.",
    web_sorteio_img_verificar: "Confirme em {endereco}",
    web_sorteio_img_alt: "Imagem com os números sorteados: {numeros}",
    web_feitos_titulo: "Sorteios feitos neste aparelho",
    web_feitos_nota: "Ficam só neste aparelho (os últimos {max}); não vão para o nosso servidor.",
    web_feitos_abrir: "Abrir",
    web_feitos_apagar_todos: "Apagar todos",
    web_feitos_confirmar: "Apagar todos os sorteios guardados neste aparelho?",
    web_nomes_escolha: "O que quer sortear",
    web_nomes_numeros: "Números",
    web_nomes_nomes: "Nomes",
    web_nomes_lista: "Nomes, um por linha",
    web_nomes_dica: "Os nomes ficam neste aparelho: não vão para o nosso servidor nem se guardam.",
    web_nomes_entram: "Nomes que entram no sorteio: {n}",
    web_nomes_repetidos:
      "Nomes repetidos ({n}): {exemplos}. Cada nome entra uma só vez, salvo se marcar a opção abaixo.",
    web_nomes_contam: "Cada repetição conta como mais uma oportunidade",
    web_nomes_quantos: "Quantos nomes sortear",
    web_nomes_erro:
      "Escreva um nome por linha (até {max}) e escolha quantos sortear: de 1 a {quantos}, sem passar do total de nomes.",
    web_nomes_resultado: "Nomes sorteados, pela ordem em que saíram",
    web_nomes_roleta: "Rodar a roleta",
    web_nomes_vencedor: "Nome sorteado",
    web_nomes_todos: "Ver todos os nomes",
    web_nomes_tirar: "Tirar da lista quem já saiu",
    web_nomes_titulo: "Título (opcional)",
    web_nomes_ligacao: "Pôr os nomes na ligação",
    web_nomes_aviso:
      "Atenção: quem receber a ligação vê todos os nomes da lista e pode passá-los a outros. Ponha-os só se essas pessoas estiverem de acordo.",
    web_nomes_sem:
      "Sem os nomes, a ligação mostra só as posições que saíram. Quem a abrir cola a mesma lista para ver os nomes.",
    web_nomes_nao_cabe: "A lista é grande demais para ir na ligação.",
    web_nomes_partilhar: "Nomes sorteados: {nomes}. Confirme aqui:",
    web_nomes_posicoes: "Posições sorteadas na lista: {numeros}",
    web_nomes_pedida:
      "Este sorteio usou uma lista de {n} nomes, que não vêm na ligação. Cole aqui a mesma lista, pela mesma ordem, para ver quem saiu.",
    web_nomes_outra:
      "Esta não é a lista deste sorteio: a impressão digital é diferente. Confirme os nomes e a ordem.",
    web_nomes_como:
      "Cada nome vale a sua posição na lista (1, 2, 3…) e sorteiam-se essas posições como os números de uma rifa. Por isso, a mesma lista, pela mesma ordem, e o mesmo código dão sempre o mesmo resultado.",
    web_site_botao: "Pôr no meu site",
    web_site_feito:
      "Cole este código no seu site. Mostra este sorteio, com os números que saíram e uma ligação para qualquer pessoa o confirmar.",
    web_site_vazio:
      "Cole este código no seu site. Mostra um sorteio por preencher, que cada visitante pode usar. Para mostrar o seu resultado, sorteie primeiro e só depois copie o código.",
    web_site_codigo: "Código HTML para colar",
    web_site_copiar: "Copiar o código HTML",
    web_site_copiado: "Código HTML copiado.",
    web_site_nota: "No seu site, o sorteio não usa cookies nem guarda nada no aparelho de quem o vê.",
    web_site_nao_cabe:
      "A lista é grande demais para ir no código. Este sorteio não se pode mostrar noutro site.",
    web_site_conferir: "Confirmar este sorteio",
    web_palco_abrir: "Mostrar em ecrã inteiro",
    web_palco_titulo: "Título da rifa (opcional)",
    web_palco_premio: "{n}.º prémio de {total}",
    web_palco_vencedor: "Número vencedor",
    web_palco_saltar: "Revelar já",
    web_palco_seguinte: "Próximo prémio",
    web_palco_todos: "Ver todos os números",
    web_palco_por_revelar: "O resultado ainda não aparece nesta página, para ninguém o ver antes da hora.",
    web_palco_mostrar: "Mostrar o resultado aqui",
    web_sorteio_partilhar: "Partilhar resultado",
    web_sorteio_partilhar_texto: "Números sorteados: {numeros}. Confirme aqui:",
    web_sorteio_erro_numeros:
      "Escolha um intervalo válido (até {max} números) e quantos sortear (de 1 a {quantos}).",
    web_sorteio_erro_semente:
      "Falta o código público do sorteio: use o botão do drand ou escreva-o (até {max} caracteres).",
    web_sorteio_premios: "Vários prémios, cada um com o seu código",
    web_sorteio_premio_semente: "Código público do prémio {n}",
    web_sorteio_premio_mais: "Acrescentar prémio",
    web_sorteio_premio_vazio: "Falta o código público de algum prémio (até {max} prémios).",
    web_sorteio_lista: "Só entram os números de uma lista",
    web_sorteio_lista_dica:
      "Abra a lista de bilhetes em CSV ou cole uma coluna de números. A lista lê-se neste aparelho: os nomes e os contactos nunca são enviados nem vão na ligação.",
    web_sorteio_lista_abrir: "Abrir a lista (CSV ou texto)",
    web_sorteio_lista_colar: "Ou cole aqui os números",
    web_sorteio_lista_coluna: "Coluna com os números",
    web_sorteio_lista_coluna_n: "Coluna {n}: {exemplo}",
    web_sorteio_lista_todas_colunas: "Todas as colunas",
    web_sorteio_lista_linhas: "Linhas que entram",
    web_sorteio_lista_linhas_todas: "Todas as linhas ({n})",
    web_sorteio_lista_linhas_com: "Com a coluna «{coluna}» preenchida ({n})",
    web_sorteio_lista_entram: "Números que entram no sorteio: {n}",
    web_sorteio_lista_impressao: "Impressão digital da lista (SHA-256):",
    web_sorteio_lista_repetidos: "Repetidos, contam só uma vez ({n}): {exemplos}",
    web_sorteio_lista_fora: "Fora do intervalo ou em «{saltar}», não entram ({n}): {exemplos}",
    web_sorteio_lista_ilegiveis: "Não são números de rifa, não entram ({n}): {exemplos}",
    web_sorteio_lista_series:
      "A lista tem mais de uma série ({series}) e o sorteio só usa números, que se repetem em cada série. Abra uma lista só com uma série.",
    web_sorteio_lista_formato:
      "Não foi possível ler esta lista. Guarde-a em CSV ou em texto, até {max} MB, e tente outra vez.",
    web_sorteio_lista_vazia:
      "Ainda não há números da lista para sortear. Abra ou cole a lista e escolha a coluna e as linhas que entram.",
    web_sorteio_lista_poucos: "A lista tem menos números ({n}) do que os que quer sortear ({quantos}).",
    web_sorteio_lista_descarregar: "Descarregar só os números",
    web_sorteio_lista_nao_cabe:
      "A lista é grande demais para ir na ligação. Envie também o ficheiro só com os números: quem abrir a ligação precisa dele para ver o resultado.",
    web_sorteio_lista_pedida:
      "Este sorteio usou uma lista de {n} números, que não coube na ligação. Peça a quem organizou o sorteio o ficheiro só com os números e abra-o aqui para ver o resultado.",
    web_sorteio_lista_outra:
      "Esta não é a lista deste sorteio: a impressão digital é diferente. Peça o ficheiro certo.",
    web_sorteio_lista_ligacao:
      "Esta ligação está incompleta ou foi alterada, por isso não se mostra nenhum resultado. Peça-a outra vez, inteira.",
    web_sorteio_lista_ver: "Ver os números que entram",
    web_csv_cabecalho: "Série;Número;Nome;Contacto;Pago",
    err_saltar: "«Saltar»: escreva números ou intervalos separados por vírgulas.",
    web_cor_numeros: "Cor dos números",
    web_qr: "Código QR de verificação em cada bilhete",
    web_qr_posicao: "Posição do QR",
    web_qr_tamanho: "Tamanho do QR",
    web_qr_id: "Identificador da rifa",
    web_qr_id_novo: "Criar outro",
    web_barras: "Código de barras com o número",
    web_barras_dica:
      "Um leitor escreve o número do bilhete por si. Não é o QR: não leva endereço nem prova que o bilhete é verdadeiro.",
    web_qr_id_dica:
      "Distingue a sua rifa de outras com o mesmo nome. Aparece na página que o QR abre: divulgue-o, para quem compra o poder comparar. Guarde-o: para reimprimir a mesma rifa tem de usar o mesmo. Se já imprimiu a rifa sem identificador, deixe este campo vazio.",
    web_assinatura: "Mostrar o endereço do site no rodapé do bilhete",
    web_logotipo: "Logótipo (PNG ou JPG)",
    web_logo_posicao: "Posição do logótipo",
    web_logo_tamanho: "Tamanho do logótipo",
    web_logo_remover: "Remover logótipo",
    web_galeria: "Não tem modelo? Escolha um desenho pronto",
    web_galeria_usar: "Usar este desenho",
    web_galeria_tamanho: "Bilhetes por folha A4",
    resumo_unico_papel:
      "{qtd} {qtd:número|números} · 1 PDF com {paginas} {paginas:folha|folhas} de papel {papel}",
    web_fich_controlo: "Controlo - {nome}",
    web_fich_ficha: "Ficha de encomenda - {nome}",
    web_fich_precario: "precario",
    web_fich_calendario: "calendario",
    web_fich_cartela: "cartela",
    web_fich_cartaz: "cartaz",
    web_fich_quadrada: "quadrada",
    web_fich_vertical: "vertical",
    web_fich_vencedor: "cartao-vencedor",
    web_fich_etiquetas: "etiquetas",
    web_fich_bingo: "bingo",
    web_fich_crachas: "crachas",
    web_fich_certificados: "certificados",
    web_fich_marcadores: "marcadores",
    web_fich_presencas: "presencas",
    web_fich_tarefas: "tarefas",
    web_fich_quem_leva: "quem-leva-o-que",
    web_fich_numeros: "numeros",
    web_fich_quadro: "quadro-de-numeros",
    web_fich_teste: "pagina-de-teste",
    web_cartaz_hora_ex: "21h",
    web_fich_entrega: "Entrega - {nome}",
    web_licencas: "Licenças",
    web_a_seguir: "A seguir",
    web_passo_feito: "Concluído",
    web_falta_modelo: "Falta o modelo.",
    web_falta_algarismos: "Faltam os algarismos.",
    web_mais_opcoes: "Mais opções",
    web_listas_partilha: "Listas e partilha",
    resumo_varios_papel:
      "{qtd} {qtd:número|números} · {ficheiros} {ficheiros:PDF|PDFs} · {paginas} {paginas:folha|folhas} de papel {papel} no total",
    web_galeria_exemplo_aviso:
      "Ainda não escreveu os dados da sua rifa. Se continuar, os bilhetes saem com um título, prémios e uma data de exemplo.",
    web_galeria_exemplo_usar: "Usar o exemplo",
    web_galeria_exemplo_nota: "Texto de exemplo: escreva o seu nos campos abaixo.",
    web_galeria_titulo: "Título",
    web_galeria_organizacao: "Organização ou evento",
    web_galeria_premios: "Prémios",
    web_galeria_n_premios: "Quantos prémios",
    web_galeria_data: "Data do sorteio",
    web_calc_preco_bilhete: "Preço do bilhete",
    web_galeria_autorizacao: "Autorização n.º",
    web_galeria_autorizacao_dica: "Opcional. Não verificamos o número: confirme com quem dá a licença.",
    web_publicidade: "Publicidade",
    web_changelog_windows: "Descarregar a app Windows (.exe)",
    web_como_fazer: "Como fazer",
    m_ajuda: "Ajuda",
    web_menu: "Menu",
    web_menu_criar: "Criar",
    web_menu_aprender: "Aprender",
    web_menu_ferramentas: "Ferramentas",
    web_menu_rifas: "Rifas",
    web_menu_calendario: "Calendário",
    web_menu_blog: "Blog",
    web_blog_canal: "Ver os vídeos no nosso canal do YouTube",
    web_blog_video_abrir: "Reproduzir vídeo: {titulo}",
    web_aviso_licenca:
      "Já confirmou na câmara municipal (ou na entidade que regula) se esta rifa precisa de licença ou comunicação? As regras variam por país e por tipo de rifa.",
    web_cartao_titulo: "Cartão do vencedor",
    web_cartao_premio: "Prémio",
    web_cartao_numero_escolher: "Qual número",
    web_cartao_rotulo_numero: "Número sorteado",
    web_cartao_evento: "Evento (para o QR de verificação)",
    web_cartao_evento_dica:
      "Escreva o nome do evento para o cartão trazer um QR que confirma que o número veio deste serviço.",
    web_cartao_desenho: "Desenho do cartão",
    web_cartao_descarregar: "Descarregar cartão (PDF)",
    web_brevemente: "Brevemente",
    web_menu_no_precario: "Dentro do Preçário",
    web_calendario_titulo: "Calendário de atividades",
    web_calendario_intro:
      "O programa de uma festa, de uma semana de campo de férias ou o horário semanal de um clube, pronto a imprimir e afixar. Escreva cada atividade uma só vez e escolha os dias em que acontece. Nada fica guardado no servidor.",
    web_calendario_dias: "Dias",
    web_calendario_semana_tipo: "Semana tipo (sem datas)",
    web_calendario_com_datas: "Dias com data (um evento)",
    web_calendario_dia: "Dia da semana",
    web_calendario_data: "Data",
    web_calendario_nome_dia: "Nome do dia (opcional)",
    web_calendario_mais_dia: "Acrescentar dia",
    web_calendario_semana_cheia:
      "Os 7 dias da semana já estão no calendário. Para juntar mais dias, escolha «Dias com data».",
    web_calendario_domingo: "A semana começa ao domingo",
    web_calendario_atividades: "Atividades",
    web_calendario_atividade: "Atividade",
    web_calendario_inicio: "Início",
    web_calendario_fim: "Fim (opcional)",
    web_calendario_local: "Local (opcional)",
    web_calendario_destaque: "Em destaque",
    web_calendario_mais_atividade: "Acrescentar atividade",
    web_calendario_remover: "Remover",
    web_calendario_disposicao: "Disposição",
    web_calendario_lista: "Lista (dia a dia)",
    web_calendario_grelha: "Grelha horária",
    web_calendario_mostrar_fim: "Mostrar a hora de fim",
    web_calendario_mostrar_local: "Mostrar o local",
    web_calendario_previa: "Pré-visualização do calendário",
    web_calendario_sobreposicao: "Atenção: «{a}» e «{b}» cruzam-se no mesmo local ({dia}).",
    web_calendario_hora_exata: "Hora exata",
    web_calendario_manha: "Manhã",
    web_calendario_tarde: "Tarde",
    web_calendario_nao_conta: "Não conta (feriado/interrupção)",
    web_crachas_titulo: "Crachás e certificados",
    web_crachas_h1: "Crachás, certificados e marcadores de mesa",
    web_crachas_intro:
      "Cole a lista de nomes, escolha o desenho e descarregue um só PDF em A4, pronto a imprimir.",
    web_crachas_privacidade: "Os nomes são enviados ao servidor só para fazer o PDF e não são guardados.",
    web_crachas_nomes: "Nomes, um por linha",
    web_crachas_total: "Nomes: {n} · Páginas: {paginas}",
    web_crachas_desenho: "Desenho",
    web_crachas_cracha: "Crachás",
    web_crachas_certificado: "Certificados",
    web_crachas_mesa: "Marcadores de mesa",
    web_crachas_evento: "Nome da festa (opcional)",
    web_crachas_linha: "Linha por baixo do nome (opcional)",
    web_crachas_frase: "Frase do certificado",
    web_crachas_doc_certificado: "Certificado",
    web_crachas_frase_padrao: "Pela participação e pelo empenho.",
    web_crachas_assinatura: "Assinatura",
    web_crachas_dica_cracha: "10 crachás de 90 × 55 mm por folha. Imprima a 100 % e corte pelas marcas.",
    web_crachas_dica_mesa: "6 marcadores por folha. Corte pelas marcas e dobre ao meio.",
    web_crachas_dica_certificado: "Um certificado por folha A4 deitada, com espaço em branco para assinar.",
    web_crachas_previa: "Pré-visualização da 1.ª folha",
    web_org_titulo: "Folhas de organização",
    web_org_h1: "Folhas de presenças, tarefas e quem leva o quê",
    web_org_intro:
      "As três listas que se colam na parede numa festa. Preencha no ecrã ou imprima em branco, num PDF em A4.",
    web_org_privacidade: "O que escrever é enviado ao servidor só para fazer o PDF e não é guardado.",
    web_org_modelo: "Folha",
    web_org_presencas: "Presenças",
    web_org_tarefas: "Tarefas",
    web_org_leva: "Quem leva o quê",
    web_org_col_funcao: "Função",
    web_org_col_nome: "Nome",
    web_org_col_hora: "Hora",
    web_org_col_tarefa: "Tarefa",
    web_org_col_quem: "Quem",
    web_org_col_quando: "Até quando",
    web_org_col_feito: "Feito",
    web_org_col_coisa: "O quê",
    web_org_col_quantidade: "Quantidade",
    web_org_col_confirmado: "Confirmado",
    web_org_doc_festa: "Festa",
    web_org_linhas: "Linhas",
    web_org_linha_n: "Linha {n}",
    web_org_mais: "Acrescentar linha",
    web_org_tirar: "Tirar a linha {n}",
    web_org_em_branco: "PDF em branco",
    web_org_ex_bar: "Bar",
    web_org_ex_cozinha: "Cozinha",
    web_org_ex_banca: "Banca das rifas",
    web_org_ex_entrada: "Entrada",
    web_org_ex_som: "Som e luz",
    web_org_ex_licenca: "Pedir a licença à câmara",
    web_org_ex_reservar_som: "Reservar o som",
    web_org_ex_bebidas: "Comprar as bebidas",
    web_org_ex_mesas: "Montar as mesas",
    web_org_ex_limpar: "Limpar o recinto",
    web_org_ex_q_mes: "1 mês antes",
    web_org_ex_q_semanas: "2 semanas antes",
    web_org_ex_q_vespera: "Na véspera",
    web_org_ex_q_dia: "No próprio dia",
    web_org_ex_q_fim: "No fim da festa",
    web_org_ex_bolo: "Bolo de chocolate",
    web_org_ex_sumos: "Sumos",
    web_org_ex_pratos: "Pratos e copos",
    web_org_ex_salgados: "Salgados",
    web_org_ex_toalhas: "Toalhas de mesa",
    err_org_letra:
      "Há letras que o PDF não sabe desenhar (hindi, árabe, hebraico, emojis…). Linhas: {linhas}.",
    err_org_texto: "Um dos textos é comprido demais ou tem letras que o PDF não sabe desenhar.",
    web_bingo_titulo: "Cartões de bingo",
    web_bingo_h1: "Cartões de bingo para imprimir e sorteador",
    web_bingo_intro:
      "Imprima cartões todos diferentes, com números ou com palavras. No dia da festa, tire os números nesta página e mostre-os em ecrã inteiro, com voz.",
    web_bingo_aviso:
      "Esta ferramenta não leva valores em dinheiro. Um bingo a dinheiro, ou com cartões pagos, pode precisar de autorização: confirme primeiro junto das autoridades locais.",
    web_bingo_tipo: "Tipo de bingo",
    web_bingo_75: "75 números (5 × 5)",
    web_bingo_90: "90 números (3 × 9)",
    web_bingo_palavras: "Palavras",
    web_bingo_lista: "Palavras, uma por linha (até {max})",
    web_bingo_tamanho: "Tamanho do cartão",
    web_bingo_quantos: "Quantos cartões",
    web_bingo_por_folha: "Cartões por folha",
    web_bingo_codigo: "Código dos cartões",
    web_bingo_codigo_dica:
      "Vai impresso em cada cartão. O mesmo código dá sempre os mesmos cartões: se fizer o sorteio noutro aparelho, escreva-o lá para conferir quem ganhou.",
    web_bingo_codigo_novo: "Fazer cartões diferentes",
    web_bingo_total: "Cartões: {n} · Páginas: {paginas}",
    web_bingo_cartao: "Cartão n.º {n}",
    web_bingo_privacidade:
      "As palavras e o nome da festa vão ao servidor só para fazer o PDF e não ficam lá guardados.",
    web_bingo_sorteador: "Sorteador",
    web_bingo_guardado:
      "O que já saiu fica guardado neste browser: se a página recarregar, o jogo continua onde estava.",
    web_bingo_por_guardar:
      "Este browser não deixou guardar o jogo. Não feche nem recarregue a página até acabar.",
    web_bingo_tirar: "Tirar o próximo",
    web_bingo_anular: "Anular o último",
    web_bingo_novo: "Novo jogo",
    web_bingo_novo_confirmar:
      "O que já saiu neste jogo apaga-se e não se pode recuperar. Os cartões continuam a servir. Quer começar outro jogo?",
    web_bingo_voz: "Dizer em voz alta o que sai",
    web_bingo_saidos: "Já saíram: {n} de {total}",
    web_bingo_bloqueado:
      "Há um jogo a decorrer. Para mudar o tipo, o tamanho ou as palavras, comece um novo jogo.",
    web_bingo_conferir: "Conferir um cartão",
    web_bingo_numero: "Número do cartão",
    web_bingo_completo: "Cartão completo!",
    web_bingo_linhas: "Linhas completas: {n}",
    web_bingo_faltam: "Por sair neste cartão: {n}",
    err_bingo_quantos: "Escreva um número entre 1 e {max}.",
    err_bingo_palavras: "São no máximo {max} palavras, cada uma com {letras} carateres ou menos.",
    err_bingo_poucas:
      "As palavras não chegam para tantos cartões diferentes deste tamanho. Palavras: {n}. Cartões possíveis: {max}. Junte palavras ou escolha um cartão mais pequeno.",
    err_bingo_codigo:
      "Este código não corresponde a estes cartões. Confirme o código, o tipo e, se for com palavras, o tamanho e a lista tal como foi impressa.",
    err_cartela_texto:
      "«{car}» não é um texto válido para a cartela (comprido demais ou com uma letra que não sabemos escrever).",
    web_grupos_opcao: "Equipas, pares e amigo secreto",
    web_grupos_modo: "Tipo de sorteio",
    web_grupos_equipas: "Equipas",
    web_grupos_pares: "Pares",
    web_grupos_amigo: "Amigo secreto",
    web_grupos_quantas: "Quantas equipas",
    web_grupos_equipa: "Equipa {n}",
    web_grupos_par: "Par {n}",
    web_grupos_impar: "Com um número ímpar de nomes, um dos grupos fica com três.",
    web_grupos_repetidos:
      "Nomes repetidos ({n}): {exemplos}. Cada nome entra uma só vez; se são pessoas diferentes, escreva-os de forma diferente.",
    web_grupos_poucos: "São precisos pelo menos {n} nomes.",
    web_grupos_muitos: "No amigo secreto entram no máximo {max} nomes.",
    web_grupos_erro_equipas: "Escolha entre 2 e {max} equipas.",
    web_grupos_regras: "Quem não pode calhar a quem (opcional)",
    web_grupos_quem: "Quem oferece",
    web_grupos_nao: "Não pode calhar a",
    web_grupos_ambos: "Nem ao contrário",
    web_grupos_juntar_regra: "Juntar regra",
    web_grupos_regra: "{a} não pode calhar a {b}",
    web_grupos_regra_ambos: "{a} e {b} não podem calhar um ao outro",
    web_grupos_tirar_regra: "Tirar a regra: {regra}",
    web_grupos_sem_dar:
      "Não há sorteio possível: com estas regras, {nome} não pode oferecer a ninguém. Tire uma regra.",
    web_grupos_sem_receber:
      "Não há sorteio possível: com estas regras, ninguém pode oferecer a {nome}. Tire uma regra.",
    web_grupos_sem_grupo:
      "Não há sorteio possível: {quem} ({a}) só podem oferecer a {podem} ({b}), e não chega para todos. Tire uma regra.",
    web_grupos_enviar:
      "Sorteio feito. Envie a cada pessoa a sua ligação: aqui não se mostra quem calhou a quem.",
    web_grupos_perde:
      "Envie-as antes de sair: fechar ou recarregar a página apaga-as. Quem abrir a ligação de outra pessoa vê o resultado dela.",
    web_grupos_mensagem: "{nome}, esta é a sua ligação do amigo secreto. Não a reencaminhe.",
    web_grupos_para: "{nome}, esta ligação é só para si.",
    web_grupos_ver: "Ver quem me calhou",
    web_grupos_esconder: "Esconder",
    web_grupos_calhou: "Calhou-lhe:",
    web_grupos_estragada: "A ligação está incompleta ou foi alterada. Peça-a outra vez a quem organiza.",
    web_grupos_novo: "Organizar outro sorteio",
    web_grupos_acaso:
      "Sorteio ao acaso, feito neste aparelho. Não tem código para o repetir: cada vez sai um diferente.",
    web_grupos_copiar: "Copiar o resultado",
    web_grupos_copiado: "Resultado copiado.",
    web_grupos_passar: "Passe o computador a {nome}. Os outros não olham.",
    web_grupos_seguinte: "Seguinte",
    web_grupos_fim: "Já todos viram.",
    web_grupos_ligacao: "Ligação de {nome} copiada.",
    web_mesas_titulo: "Mapa de mesas",
    web_mesas_h1: "Mapa de mesas para o jantar",
    web_mesas_intro:
      "Cole a lista de pessoas, diga quantas mesas e lugares há, arrume cada pessoa e imprima o mapa e a lista.",
    web_mesas_privado: "Os nomes ficam só neste aparelho: não são enviados para o nosso servidor.",
    web_mesas_pessoas_titulo: "Pessoas",
    web_mesas_evento: "Nome do jantar",
    web_mesas_nomes: "Nomes, um por linha",
    web_mesas_juntar: "Juntar à lista",
    web_mesas_fora: "A lista leva até {max} pessoas. Ficaram de fora: {n}.",
    web_mesas_pessoas_n: "Pessoas na lista: {n}.",
    web_mesas_mesas_titulo: "Mesas e lugares",
    web_mesas_quantas: "Número de mesas",
    web_mesas_lugares: "Lugares por mesa",
    web_mesas_limites: "Até {mesas} mesas e {lugares} lugares por mesa.",
    web_mesas_resumo: "Pessoas: {n}. Lugares: {lugares}. Sem mesa: {sem}.",
    web_mesas_faltam: "Faltam lugares: {n}. Junte mesas ou lugares por mesa.",
    web_mesas_cheia: "Mesa {m} com pessoas a mais: {n}.",
    web_mesas_sentar: "Sentar quem falta",
    web_mesas_sentar_dica: "Enche as mesas pela ordem da lista e não mexe em quem já tem mesa.",
    web_mesas_sentados: "Feito. Sem mesa: {n}.",
    web_mesas_levantar: "Tirar todos das mesas",
    web_mesas_arrastar: "Arraste um nome com o rato para outra mesa ou escolha a mesa por baixo do nome.",
    web_mesas_mesa: "Mesa {n}",
    web_mesas_sem_mesa: "Sem mesa",
    web_mesas_mover: "Mesa de {nome}",
    web_mesas_tirar: "Tirar {nome} da lista",
    web_mesas_movido: "{nome}: {destino}.",
    web_mesas_tirado: "{nome} saiu da lista.",
    web_mesas_imprimir_titulo: "Imprimir",
    web_mesas_imprimir_dica:
      "Sai o mapa, mesa a mesa, e numa folha à parte a lista por ordem alfabética com a mesa de cada pessoa.",
    web_mesas_imprimir: "Imprimir mapa e lista",
    web_mesas_lista: "Lista por ordem alfabética",
    web_mesas_apagar_confirmar: "Apagar os nomes e as mesas guardados neste aparelho?",
    web_mesas_por_guardar: "O browser não deixou guardar. Imprima antes de fechar a página.",
    web_mesas_ilegivel: "Não se consegue ler o mapa guardado neste browser. Para recomeçar, apague-o.",
    web_quadro_titulo: "Quadro de números",
    web_quadro_h1: "Quadro de números da rifa: livres e ocupados",
    web_quadro_intro:
      "Toque num número para o marcar como ocupado e, se quiser, escreva o nome de quem ficou com ele. Depois partilhe uma imagem com os números que ainda há.",
    web_quadro_privado:
      "Os nomes ficam só neste aparelho e neste browser: não os enviamos para o nosso servidor. Perdem-se se limpar os dados do browser ou fechar uma janela privada, e alguns browsers apagam-nos sozinhos ao fim de algum tempo sem abrir o site. Guarde o ficheiro de vez em quando.",
    web_quadro_rifa: "Nome da rifa (aparece na imagem)",
    web_quadro_aplicar: "Mudar os números",
    web_quadro_serie:
      "Até {max} números. Se a rifa tem várias séries, faça uma de cada vez e guarde o ficheiro de cada uma.",
    web_quadro_intervalo_erro:
      "Escreva dois números inteiros, o menor primeiro. O quadro leva até {max} números.",
    web_quadro_intervalo_perde:
      "Há números ocupados que ficam de fora ({n}): {exemplos}. Se continuar, saem do quadro com os nomes.",
    web_quadro_mostrar: "Números a mostrar",
    web_quadro_todos: "Todos: {n}",
    web_quadro_livres: "Livres: {n}",
    web_quadro_ocupados: "Ocupados: {n}",
    web_quadro_procurar: "Procurar número ou nome",
    web_quadro_nada: "Nenhum número para mostrar.",
    web_quadro_toque: "Toque num número",
    web_quadro_n_livre: "{n}, livre",
    web_quadro_n_ocupado: "{n}, ocupado",
    web_quadro_ocupado: "Ocupado",
    web_quadro_nome: "Nome (opcional)",
    web_quadro_libertar: "Passar a livre",
    web_quadro_imagem: "Imagem para partilhar",
    web_quadro_com_nomes: "Mostrar também os nomes",
    web_quadro_nomes_aviso:
      "Quem receber a imagem vai ver os nomes. Confirme primeiro que essas pessoas não se importam.",
    web_quadro_fazer_imagem: "Fazer a imagem",
    web_quadro_imagem_erro: "Este browser não conseguiu fazer a imagem. Tente noutro browser.",
    web_quadro_sortear: "Sortear só entre os ocupados ({n})",
    web_quadro_sortear_dica: "Para o sorteio passam só os números ocupados, nunca os nomes.",
    web_quadro_ficheiro: "Guardar e mudar de aparelho",
    web_quadro_ficheiro_dica:
      "Para continuar noutro aparelho, guarde o ficheiro, envie-o para lá e abra-o nesta página. O ficheiro e a lista levam os nomes: envie-os só a quem os pode ver.",
    web_quadro_guardar: "Guardar ficheiro",
    web_quadro_abrir: "Abrir ficheiro",
    web_quadro_csv: "Lista para folha de cálculo (CSV)",
    web_quadro_ficheiro_erro: "Este ficheiro não é de um quadro de números ou está estragado.",
    web_quadro_substituir: "O quadro do ficheiro fica no lugar do que está aqui. Quer continuar?",
    web_quadro_apagar: "Apagar tudo",
    web_quadro_apagar_confirmar:
      "Isto apaga deste browser os números ocupados e os nomes, e não se pode desfazer. Quer continuar?",
    web_quadro_por_guardar:
      "Este browser não deixou guardar o quadro. Guarde o ficheiro antes de fechar a página.",
    web_quadro_ilegivel:
      "O quadro guardado neste browser não se consegue ler. Abra um ficheiro que tenha guardado ou apague tudo para começar de novo.",
    web_cartela_titulo: "Cartela de 100 números",
    web_cartela_h1: "Cartela de rifa de 100 números para imprimir",
    web_cartela_intro:
      "Para uma rifa pequena não precisa de bilhetes: imprima uma folha A4 com 100 quadrados e escreva em cada um o nome de quem ficou com esse número. Nada fica guardado no servidor.",
    web_cartela_preco: "Preço por número",
    web_cartela_dica:
      "Tudo é opcional: o que deixar vazio não se imprime, e sem nada o cimo da folha fica em branco para escrever à mão.",
    web_cartela_sortear: "Fazer o sorteio, de {de} a {ate}",
    web_cartela_previa: "Pré-visualização da cartela",
    err_cartaz_titulo: "Escreva o título do cartaz.",
    web_calc_valor_invalido: "Não percebemos este valor. Escreva, por exemplo, {exemplo}.",
    web_cartaz_titulo: "Cartaz da festa",
    web_cartaz_h1: "Cartaz de festa para imprimir",
    web_cartaz_intro:
      "O anúncio de uma só página que se cola à porta, no placard da junta de freguesia ou da escola: o nome do evento, a data, a hora, o local e um QR opcional para a ligação que quiser. Nada fica guardado no servidor.",
    web_cartaz_subtitulo: "Subtítulo",
    web_cartaz_data_hora: "Data e hora",
    web_cartaz_local: "Local",
    web_cartaz_programa: "Programa (opcional)",
    web_cartaz_hora: "Hora",
    web_cartaz_mais_item: "Acrescentar ao programa",
    web_cartaz_linhas_livres: "Linhas livres (opcional)",
    web_cartaz_mais_linha: "Acrescentar linha",
    web_cartaz_link: "Ligação (para o QR)",
    web_cartaz_link_legenda: "Legenda da ligação",
    web_cartaz_usar_precario: "Usar a ligação do meu preçário",
    web_cartaz_previa: "Pré-visualização do cartaz",
    web_agenda_titulo: "Agenda",
    web_agenda_data: "Dia da festa",
    web_agenda_inicio: "Hora de início",
    web_agenda_fim: "Hora de fim",
    web_agenda_dica:
      "Só para o ficheiro da agenda: no cartaz sai o texto de «Data e hora». Sem hora de início, fica o dia inteiro; sem hora de fim, 3 horas.",
    web_agenda_botao: "Adicionar à agenda",
    err_agenda_data: "Falta o dia da festa: escolha-o em «Dia da festa» para criar o ficheiro da agenda.",
    err_agenda_hora: "Escreva a hora de início, ou apague a hora de fim.",
    web_imagem_telemovel: "Imagem para o telemóvel",
    web_imagem_quadrada: "Imagem quadrada",
    web_imagem_vertical: "Imagem vertical",
    web_cartaz_exemplo_aviso:
      "Ainda não escreveu os dados da sua festa. Se continuar, o cartaz sai com um título, uma data e um local de exemplo.",
    web_cartaz_exemplo_nota: "Texto de exemplo: escreva o seu nos campos do cartaz.",
    web_cartaz_fundo: "Imagem de fundo própria",
    web_cartaz_fundo_escolher: "Escolher imagem de fundo",
    web_cartaz_fundo_tirar: "Tirar imagem de fundo",
    err_cartaz_fundo: "A imagem de fundo tem de ser PNG ou JPG com no máximo {mb} MB.",
    web_cartaz_fundo_dica: "PNG ou JPG. Nunca se guarda: só entra no cartaz que descarregar.",
    web_etiquetas_titulo: "Etiquetas de levantamento",
    web_comentarios: "Comentários",
    web_precario: "Preçário",
    web_precario_titulo: "Gerador de preçários para festas",
    web_precario_intro: "Escolha os artigos, escreva os preços e imprima.",
    web_precario_ocasiao: "Ocasião e tema",
    web_precario_sugerida: "Sugerido para esta época",
    web_precario_artigos: "Artigos",
    web_precario_pesquisar: "Procurar artigos…",
    web_precario_meu_artigo: "Acrescentar um artigo meu",
    web_precario_nome_artigo: "Nome do artigo",
    web_precario_escolhidos: "Preços ({n} {n:artigo|artigos})",
    web_precario_preco: "Preço",
    err_precario_preco: "«{car}» não é um preço válido. Escreva, por exemplo, 1,50.",
    web_precario_tirar: "Tirar",
    web_precario_dica_preco: "Sem preço, fica um traço.",
    web_precario_moeda: "País e moeda",
    web_precario_pais: "País",
    web_precario_moeda_inventada: "Moeda inventada",
    web_precario_inventada_nome: "Nome da moeda",
    web_vales_titulo: "Vales numerados",
    web_vales_intro: "Com uma moeda inventada, faça também os vales.",
    web_vales_singular: "Nome no singular",
    web_vales_quantidade: "Unidades em cada vale (1 a 99)",
    web_vales_cabecalho: "Título do vale",
    web_vales_cabecalho_padrao: "VALE",
    web_vales_nota: "Nota (opcional)",
    web_vales_criar: "Criar vales numerados",
    web_vales_previa: "Pré-visualização do vale",
    web_numeradas_titulo: "Etiquetas numeradas",
    web_numeradas_intro: "Etiquetas do tamanho que quiser, cada uma com o seu número.",
    web_numeradas_outro: "Outro tamanho",
    web_numeradas_largura: "Largura (mm)",
    web_numeradas_altura: "Altura (mm)",
    web_numeradas_moldura: "Moldura",
    web_numeradas_faixa: "Faixa",
    web_numeradas_simples: "Simples",
    web_numeradas_texto: "Linha de baixo",
    web_numeradas_por_folha: "Cabem {n} por folha A4 (margem de 5 mm).",
    web_numeradas_pulseira: "Pulseira de papel",
    web_numeradas_pulseira_dica:
      "A ponta da esquerda fica em branco, para a cola. O número fica na parte que se vê com a pulseira posta. Imprima a 100 %, ligue as marcas de corte, recorte e cole. Com título ou linha de baixo, o logótipo e o QR ficam na parte que se tapa ao fechar.",
    web_numeradas_usar: "Usar estas etiquetas",
    web_precario_inventada_antes: "Escrever antes do número",
    web_precario_inventada_casas: "Casas decimais",
    web_precario_aspeto: "Aspeto",
    web_precario_campo_titulo: "Título",
    web_precario_campo_subtitulo: "Subtítulo",
    web_precario_campo_rodape: "Rodapé",
    web_precario_formato: "Formato",
    web_precario_vertical: "Vertical",
    web_precario_horizontal: "Horizontal",
    web_precario_colunas: "Colunas",
    web_precario_auto: "Automático",
    web_precario_imagens: "Com imagens",
    web_precario_cartoes: "Cartões de mesa (4 por folha A4)",
    web_precario_partilha_ok: "Ligação copiada. O preçário fica guardado 90 dias.",
    web_precario_ligacao_invalida: "Esta ligação já não existe ou o preçário expirou.",
    web_precario_foto: "Foto",
    web_precario_foto_tirar: "Tirar a foto",
    web_precario_fotos_dica: "Pode pôr a sua foto em cada artigo.",
    err_editor_imagem:
      "Não foi possível usar esta imagem. Escolha um PNG ou JPG até {mb} MB e {px} px de lado.",
    err_foto: "Não foi possível usar esta fotografia. Escolha um PNG ou JPG até {mb} MB.",
    web_precario_tamanhos: "Dois tamanhos (dois preços por artigo)",
    web_precario_rotulos: "Nomes dos dois tamanhos",
    web_precario_tamanho_1: "Pequeno",
    web_precario_tamanho_2: "Grande",
    web_precario_previa: "Pré-visualização do preçário",
    web_etiquetas_total:
      "{n} {n:etiqueta|etiquetas} em {folhas} {folhas:folha|folhas} A4, para cortar pelas guias.",
    web_precario_pdf: "Descarregar PDF",
    web_precario_imagem: "Descarregar imagem",
    web_precario_vazio: "Escolha pelo menos um artigo.",
    web_precario_recomecar: "Recomeçar",
    web_confirmar_apagar: "Isto apaga tudo o que pôs nesta página e não se pode desfazer. Quer continuar?",
    web_precario_a_desenhar: "A desenhar…",
    web_precario_preco_categoria: "Preço da categoria",
    web_comofazer_titulo: "Como fazer uma rifa: guias passo a passo",
    web_comofazer_intro: "Guias passo a passo para organizar a sua rifa.",
    web_guias_outros: "Outros guias",
    web_guia_todos: "Todos os guias",
    web_guia_por: "Por {nome}",
    web_guia_atualizado: "Atualizado em {data}",
    web_faq: "Perguntas frequentes",
    web_inicio_modelo:
      "O seu modelo nunca fica guardado: só é usado numa sessão temporária para gerar as rifas e depois é apagado do servidor.",
    web_convite_texto: "Gostou? Diga-nos o que achou.",
    web_convite_botao: "Deixar um comentário",
    web_convite_depois: "Agora não",
    web_cookies_texto:
      "Guardámos a sua escolha (língua, tema e modo claro ou escuro) num cookie deste browser, só para a lembrar na próxima visita. Não serve para mais nada.",
    web_cookies_ok: "OK",
    web_cookies_esquecer: "Esquecer as minhas escolhas",
    web_reportar: "Reportar problema",
    web_rodape_info: "Informação",
    web_op_titulo: "Deixe o seu comentário",
    web_op_intro:
      "Diga-nos o que acha do {app}: o que correu bem, o que falta e o que podemos melhorar. Lemos tudo.",
    web_op_texto: "O seu comentário",
    web_op_anonimo: "Quero ficar anónimo(a)",
    web_op_com_nome: "Mostrar um nome junto ao comentário",
    web_op_nome: "Nome a mostrar",
    web_op_nome_ajuda: "Pode ser um apelido. Se o deixar em branco, aparece «Visitante n.º …».",
    web_op_aviso_pais:
      "Guardamos apenas o país de onde envia o comentário (nunca o endereço IP), e só o responsável do site o vê. Ver a Política de privacidade.",
    web_op_citar: "Podem citar este comentário na página inicial e em mensagens de divulgação",
    web_op_citar_ajuda:
      "Opcional. Citamos o texto exato, com o nome e o tipo de organização que indicar. Guardamos esta escolha, que só o responsável do site vê; a Política de privacidade diz como a retirar.",
    web_op_org: "Tipo de organização (opcional)",
    web_op_org_nenhuma: "Prefiro não dizer",
    web_op_org_escola: "Escola",
    web_op_org_associacao: "Associação",
    web_op_org_clube: "Clube",
    web_op_org_bombeiros: "Bombeiros",
    web_op_org_festa: "Comissão de festas",
    web_op_org_paroquia: "Paróquia",
    web_op_org_outra: "Outra",
    web_op_enviar: "Enviar comentário",
    web_op_obrigado: "Obrigado! O seu comentário já aparece na página de comentários.",
    web_op_curto: "Escreva pelo menos 5 letras.",
    web_erro_envios: "Enviou muitas mensagens seguidas. Tente outra vez daqui a pouco.",
    web_com_intro: "O que as pessoas dizem do {app}. Os comentários anónimos aparecem sem nome.",
    web_com_vazio: "Ainda não há comentários. Seja a primeira pessoa!",
    web_com_anonimo: "Anónimo(a)",
    web_com_visitante: "Visitante n.º {n}",
    web_com_escrever: "Deixar um comentário",
    web_com_mais: "Ver mais comentários",
    web_bug_titulo: "Reportar um problema",
    web_bug_intro:
      "Encontrou um erro? Descreva-o e, ao carregar em «Abrir», criamos um registo diretamente no GitHub do projeto para o corrigirmos.",
    web_bug_resumo: "Resumo do problema",
    web_bug_descricao: "O que aconteceu?",
    web_bug_passos: "Como repetir o problema (opcional)",
    web_bug_tecnica: "Juntar informação técnica (versão, língua, navegador e ecrã)",
    web_muitos_pedidos: "Fez muitos pedidos seguidos. Espere um minuto e tente de novo.",
    web_servidor_cheio: "O site está cheio de momento. Tente de novo daqui a uns minutos.",
    web_base_indisponivel:
      "Neste momento não é possível guardar nem abrir ligações e códigos. Tente de novo daqui a pouco.",
    web_motor_interrompido: "o motor foi interrompido (memória insuficiente?)",
    web_motor_tempo: "tempo excedido ({n} min)",
    web_bug_aviso:
      "O que escrever fica público na Internet (GitHub), visível para qualquer pessoa. Não escreva dados pessoais nem palavras-passe; o seu endereço IP não é enviado.",
    web_bug_abrir: "Abrir",
    web_bug_obrigado: "Obrigado! O problema ficou registado (n.º {n}). Vamos analisá-lo.",
    web_bug_curto: "Preencha o resumo e a descrição (pelo menos 10 letras cada).",
    web_bug_indisponivel: "Esta função ainda não está ativa. Tente mais tarde.",
    web_bug_falhou: "Não foi possível registar o problema agora. Tente outra vez daqui a pouco.",
    web_galeria_data_formato: "Como mostrar a data",
    web_galeria_data_livre: "Escrever à mão",
    web_galeria_data_antes: "Texto antes da data (opcional)",
    web_guia_escolas: "Para escolas",
    web_guia_associacoes: "Para associações",
    web_guia_clubes: "Para clubes",
    web_guia_bombeiros: "Para bombeiros",
    web_guia_festas: "Para festas de bairro",
    web_guia_igrejas: "Para paróquias",
    web_glossario: "Glossário",
    web_partilhar: "Partilhar",
    web_partilhar_texto: "Gerador de Rifas: bilhetes de rifa numerados em PDF, grátis e sem registo.",
    web_partilhar_chamada: "Gostou? Partilhe com quem também faz rifas.",
    web_editor: "Editor de modelos",
    web_editor_desfazer: "Desfazer",
    web_editor_refazer: "Refazer",
    web_editor_duplicar: "Duplicar",
    web_editor_frente: "Para a frente",
    web_editor_tras: "Para trás",
    web_editor_imagem: "Imagem (logótipo)",
    web_editor_partilhar: "Partilhar por ligação",
    web_editor_partilha_ok: "Ligação copiada. O desenho fica guardado 90 dias (sem imagens).",
    web_editor_ligacao_invalida: "Esta ligação já não existe ou o desenho expirou.",
    web_partilha_guardado:
      "Isto veio de uma ligação que abriu. O que estava a preparar ficou guardado neste browser.",
    web_partilha_voltar: "Voltar ao meu",
    web_partilha_ficar: "Ficar com este",
    web_editor_imagem_invalida: "Imagem inválida: use um PNG ou JPG até {mb} MB.",
    web_editor_intro: "Desenhe a sua rifa sem o Canva.",
    web_editor_texto: "Texto",
    web_editor_retangulo: "Retângulo",
    web_editor_linha: "Linha",
    web_editor_numero: "Número 0001",
    web_editor_modelo: "Começar com um modelo",
    web_editor_elementos: "Elementos da rifa",
    web_editor_ex_titulo: "TÍTULO DA RIFA",
    web_editor_ex_local: "Associação · Local do evento",
    web_editor_ex_premio_1: "1.º Prémio: …",
    web_editor_ex_premio_2: "2.º Prémio: …",
    web_editor_ex_sorteio: "Sorteio: dd/mm/aaaa",
    web_editor_ex_numero: "Nº",
    web_editor_cor: "Cor",
    web_editor_contorno: "Contorno",
    web_editor_tamanho: "Tamanho",
    web_editor_negrito: "Negrito",
    web_editor_apagar: "Apagar",
    web_editor_fundo: "Fundo",
    web_editor_pagina: "Tamanho da rifa (largura × altura, pt)",
    web_editor_rodar: "Rodar 90°",
    err_editor_numero: "O desenho tem de ter o número 0001 uma vez, ou duas (talão e parte principal).",
    err_editor_digitos:
      "O texto «{texto}» tem algarismos que o programa confundiria com o número do bilhete.",
    web_exportar_csv: "Exportar lista (CSV)",
    web_folha_controlo: "Folha de controlo (PDF)",
    web_folha_entrega: "Folha de entrega (PDF)",
    web_entrega_por_bloco: "Bilhetes por bloco",
    web_ficha_descarregar: "Ficha de encomenda (PDF)",
    web_msg_comprador_botao: "Mensagem para o comprador (WhatsApp)",
    web_msg_comprador_numero: "Número do bilhete",
    web_msg_comprador_nome: "Nome do comprador (opcional)",
    web_msg_comprador_quando: "Quando é o sorteio",
    web_msg_comprador_quando_exemplo: "ex.: sábado às 20h",
    web_msg_comprador_combinar: "a combinar",
    web_msg_comprador_com_nome:
      "Olá {nome}! O seu bilhete n.º {numero} está confirmado. O sorteio é {quando}. Boa sorte!",
    web_msg_comprador_sem_nome:
      "O seu bilhete n.º {numero} está confirmado. O sorteio é {quando}. Boa sorte!",
    web_msg_comprador_whatsapp: "Abrir no WhatsApp",
    web_msg_comprador_texto_aria: "Texto da mensagem",
    web_comprovativo_botao: "Imagem",
    web_comprovativo_titulo: "Comprovativo do bilhete",
    web_comprovativo_rifa: "Nome da rifa (na imagem)",
    web_comprovativo_aviso: "Este comprovativo não substitui o bilhete em papel.",
    web_comprovativo_privado: "O nome do comprador não entra na imagem.",
    web_copiar_ligacao: "Copiar ligação",
    web_ligacao_copiada: "Ligação copiada.",
    web_changelog_sub: "O que mudou, versão a versão.",
    web_changelog_resumo: "Resumo",
    web_versao: "Versão {versao}",
    tut_ver_video: "Ver o vídeo deste tópico",
    tut_titulo: "Tutorial",
    mi_video: "Vídeo tutorial",
    mi_sobre: "Acerca de…",
    c1_titulo: "Modelo do bilhete (PDF)",
    c1_placeholder: "PDF do Canva",
    c1_vazio: "Escolha o PDF do modelo.",
    web_c1_vazio: "Carregue o PDF do seu modelo ou escolha um desenho pronto.",
    c1_analisar: "A analisar o modelo…",
    c2_titulo: "Letra dos números (0 a 9)",
    c2_titulo_sem_obrigatorio: "Letra dos números (0 a 9)",
    web_c2_galeria: "Se escolher um desenho pronto, este passo fica feito sozinho.",
    c2_placeholder: "PDF, PNG ou JPG",
    c2_analisar: "A analisar os algarismos…",
    c2_precisa: "✖ Escolha um ficheiro com os algarismos 0–9, na mesma letra dos números do modelo.",
    c2_ajuda: "Como criar este ficheiro?",
    c3_titulo: "Números",
    c4_titulo: "Destino",
    err_nome: "Escreva o nome dos ficheiros (passo 4).",
    escolher: "Escolher…",
    de: "De",
    ate: "Até",
    algarismos: "Algarismos",
    modo_varios: "Vários PDFs",
    modo_unico: "Um único PDF",
    max_ficheiro: "Máximo por ficheiro",
    nome_ficheiros: "Nome dos ficheiros",
    nome_placeholder: "Escreva o nome",
    lay_info: "Uma só rifa",
    lay_papel: "Papel",
    lay_margem: "Margem",
    lay_por_folha: "Rifas por folha",
    previa: "Pré-visualizar",
    previa_titulo: "Pré-visualização",
    previa_vazio: "Escolha o modelo.",
    template_titulo: "Modelo",
    gerar: "Gerar PDFs",
    cancelar: "Cancelar",
    limpar: "Limpar tudo",
    mi_expandir: "Expandir",
    mi_reduzir: "Reduzir",
    web_imprimir_100: "Ao imprimir, escolha «Tamanho real» ou 100 %, não «Ajustar à página».",
    web_descarregar: "Descarregar",
    web_ficheiros_gerados: "PDFs gerados",
    web_nova_janela: "Abrir noutra janela",
    web_voltar: "Voltar",
    web_404_titulo: "Página não encontrada",
    web_404_texto: "Esta página não existe, ou a ligação está errada.",
    web_tentar_de_novo: "Tentar de novo",
    web_sessao_expirada: "A sessão expirou.",
    web_erro_rede: "Sem ligação ao servidor.",
    tut_ant: "Anterior",
    tut_seg: "Seguinte",
    video_falta: "Falta {nome}",
    sobre_texto: "{app}\nVersão {versao}\n\nGera PDFs.\n\nUsa X.",
    web_sobre_corpo:
      "**Para quem é.** {app} é para escolas e associações.\n\n**O que faz.** Numera bilhetes e arruma-os na folha.\n\n**Gratuito e privado.** Sem conta nem registo.",
    web_sobre_donativos: "O serviço vive de donativos.",
    web_sobre_publicidade: "O site mostra publicidade para ajudar a pagar o serviço.",
    web_sobre_quem: "**Quem o faz.** {app} é feito por {nome}.",
    web_api_texto:
      "A API pública v1 gera lotes de rifas.\n\nPeça uma chave com POST /signup e levante-a com POST /signup/claim.",
    web_data_escolher: "Escolher a data",
    web_data_anterior: "Mês anterior",
    web_data_seguinte: "Mês seguinte",
    web_data_hoje: "Hoje",
    web_data_limpar: "Limpar",
    web_lp_nome: "Bilhetes de rifa numerados, prontos a imprimir",
    web_lp_texto:
      "Transforme o seu modelo do Canva em bilhetes de rifa numerados, prontos a imprimir em PDF.",
    web_lp_cta: "Criar as minhas rifas",
    web_lp_ver_como: "Ver como funciona",
    web_lp_como_titulo: "Como funciona",
    web_lp_como_subtitulo: "Três passos, sem conta nem instalação.",
    web_lp_passo1_t: "Carregue o modelo",
    web_lp_passo1_b: "O PDF exportado do Canva, ou um dos desenhos prontos da galeria.",
    web_lp_passo2_t: "Escolha os números",
    web_lp_passo2_b: "Escreva o primeiro e o último. A pré-visualização mostra logo como fica a folha.",
    web_lp_passo3_t: "Descarregue o PDF",
    web_lp_passo3_b: "Pronto a imprimir e a cortar.",
    web_lp_destaques_titulo: "Tudo o que precisa para organizar a sua rifa",
    web_lp_fazer_criar_t: "Criar bilhetes",
    web_lp_fazer_criar_b:
      "Escolha um desenho pronto ou carregue o seu, defina os números e descarregue o PDF.",
    web_lp_fazer_vendas_t: "Organizar as vendas",
    web_lp_fazer_vendas_b:
      "Lista em CSV, folha de controlo, folha de entrega aos vendedores e quadro dos números livres.",
    web_lp_fazer_sorteio_t: "Fazer o sorteio",
    web_lp_fazer_sorteio_b:
      "Um sorteio que qualquer pessoa pode repetir e conferir, com números ou nomes, também em ecrã inteiro.",
    web_lp_fazer_impressao_t: "Preparar a impressão",
    web_lp_fazer_impressao_b:
      "Várias rifas por folha, marcas de corte, cartões picotados, texto no verso e ficha para a gráfica.",
    web_lp_vant_gratis: "Gratuito",
    web_lp_vant_registo: "Sem registo",
    web_lp_vant_marca: "Sem marca de água",
    web_lp_vant_linguas: "{n_linguas} línguas",
    web_lp_vant_privacidade: "O seu modelo nunca é guardado",
    web_lp_ferr_precario: "Os preços de comes e bebes, com imagens e moeda própria.",
    web_lp_ferr_cartaz: "O anúncio da festa numa folha, com data, local e código QR.",
    web_lp_ferr_calendario: "O programa da festa ou da semana, por dias e horas.",
    web_lp_ferr_cartela: "Cem números numa só folha, para vender à mão.",
    web_lp_ferr_quadro: "Assinale os números vendidos e partilhe os que faltam.",
    web_lp_ferr_mesas: "Distribua os convidados pelas mesas e imprima o plano.",
    web_lp_ferr_crachas: "Crachás, certificados e marcadores de mesa a partir de uma lista de nomes.",
    web_lp_ferr_org: "Folhas de presenças, de tarefas e de quem leva o quê.",
    web_lp_ferr_bingo: "Cartões todos diferentes e um sorteador para projetar.",
    web_lp_ferr_calculadora: "O preço, os bilhetes a vender e o lucro esperado.",
    web_lp_ferr_sorteio: "Tire os números premiados à vista de todos.",
    web_lp_img_folha: "Folha com cinco bilhetes de rifa numerados de 0001 a 0005",
    web_lp_galeria_titulo: "Não tem modelo? Use um dos nossos",
    web_lp_galeria_texto: "Escolha o desenho e escreva o nome da rifa, os prémios e a data do sorteio.",
    web_lp_galeria_cta: "Escolher um desenho",
    web_lp_caso_escolas: "Para a visita de estudo, o material da sala ou a festa de Natal.",
    web_lp_caso_associacoes: "Para pagar as atividades do ano sem depender só das quotas.",
    web_graficas_t: "Para gráficas",
    web_graficas_b:
      "O cliente traz os bilhetes já numerados num PDF. Veja o que confirmar antes de imprimir, como fazer os blocos e como preparar as rifas por ele.",
    web_lp_casos_titulo: "Para cada tipo de angariação",
    web_lp_casos_subtitulo: "Guias próprios, com os passos e os cuidados de cada caso.",
    web_lp_ver_guia: "Ver guia",
    web_lp_faq_ver_todas: "Ver todas as perguntas frequentes",
    web_lp_cta_final_titulo: "Pronto para criar a sua folha de bilhetes?",
    web_lp_cta_final_texto: "Carregue o modelo e tenha o PDF pronto em poucos minutos.",
    // docs/PLANO_GUARDADOS.md: "Os meus guardados" (template, algarismos e opções com nome, sem contas)
    err_guardado_nome: "O nome do guardado não pode estar vazio nem ter mais de {max} carateres.",
    err_guardado_limite: "Já tem {max} guardados. Apague um antes de criar outro.",
    err_guardado_codigo_invalido:
      "Este código não existe ou já expirou. Peça um código novo no aparelho onde guardou.",
    web_guardados_guardar: "Guardar para a próxima vez",
    web_guardados_titulo: "Os meus guardados",
    web_guardados_vazio: "Ainda não guardou nada.",
    web_guardados_usar: "Usar",
    web_guardados_ver_codigo: "Ver código",
    web_guardados_apagar: "Apagar",
    web_guardados_colar_codigo: "Cole aqui um código de outro aparelho",
    web_guardados_usar_codigo: "Usar código",
    web_guardados_fechar: "Fechar",
    web_guardados_pedir_nome: "Dê um nome a este guardado (ex.: «Rifa de Natal»).",
    web_guardados_substituir: "Substituir",
    web_guardados_confirmar_substituir: "Já há um guardado chamado «{nome}». Substituir?",
    web_guardados_indisponivel: "Não foi possível guardar neste navegador.",
    web_guardados_guardado: "Guardado.",
    web_guardados_sem_ficheiros:
      "Este guardado não tinha modelo nem algarismos além das opções: escolha-os de novo.",
    web_guardados_confirmar_apagar: "Apagar «{nome}»? Isto não se pode desfazer.",
    web_guardados_codigo_gerado:
      "O seu código: {codigo}. Ainda precisa de voltar a carregar o modelo e os algarismos no outro aparelho.",
    web_guardados_codigo_usado:
      "Opções de «{nome}» repostas. Ainda precisa de carregar o modelo e os algarismos.",
  },
  en: {
    web_changelog_sub: "What changed, version by version.",
    web_changelog_resumo: "This is a translated summary.",
    web_versao: "Version {versao}",
    app_nome: "Raffle Generator",
    web_calendario_titulo: "Activity calendar",
    web_calendario_atividade: "Activity",
    m_idioma: "Language",
    web_topo: "Back to top",
    web_lp_nome: "Numbered raffle tickets",
    web_lp_texto: "Turn your Canva template into numbered raffle tickets, ready to print as PDF.",
    web_lp_cta: "Create my raffle tickets",
    c1_titulo: "Template (PDF)",
    c2_titulo: "Digits (required)",
    c2_titulo_sem_obrigatorio: "Digits",
    c3_titulo: "Numbers",
    c4_titulo: "Destination",
    gerar: "Generate PDFs",
    cancelar: "Cancel",
    previa: "Preview",
    limpar: "Clear all",
    web_sessao_expirada: "The session expired.",
    web_rodape_info: "Information",
  },
};

export const CAMPOS_PADRAO: Campos = {
  nome: "",
  inicio: "1",
  fim: "1000",
  digitos: "4",
  modo: "varios",
  max_ficheiro: "300",
  papel: "A4",
  margem: "5",
  porfolha: "",
  prefixos: "",
  saltar: "",
  passo: "1",
  sufixo: "",
  verso: "",
  cor_serie: "",
  por_pilha: "",
  marcas: "",
  picotada: "",
  desvio_x: "",
  desvio_y: "",
  logo_posicao: "",
  logo_tamanho: "25",
  cor_numeros: "",
  qr: "",
  qr_posicao: "",
  qr_tamanho: "28",
  qr_id: "",
  barras: "",
  assinatura: "",
  preco: "",
};

const trabalhoLivre = (): Trabalho => ({
  estado: "livre",
  texto: "",
  cor: "suave",
  feitas: 0,
  total: 0,
  registo: [],
  proximo: 0,
  erro: "",
  entrega: null,
});

export interface Pedido {
  metodo: string;
  url: string;
  lingua: string;
  corpo: unknown;
  nome: string;
}

/** O que o servidor falso faz: o teste pode mudar estes campos para simular situações. */
export class ServidorFalso {
  sessoes = new Map<string, Sessao>();
  pedidos: Pedido[] = [];
  proximoId = 1;
  itemDoChangelog = "Uma novidade de teste.";
  resumoDoChangelog: string[] = [];
  /** a resposta ao próximo PUT de template (um teste pode pôr um erro) */
  respostaTemplate: ((s: Sessao, nome: string) => Sessao) | null = null;
  /** o estado do trabalho a devolver enquanto "gera": uma lista que se vai gastando */
  passos: Trabalho[] = [];
  falhaSessaoPerdida = false;
  /** O `por_defeito` de `/api/linguas` (um teste pode pôr uma língua diferente de "pt" para confirmar que o URL sem prefixo nunca a usa). */
  porDefeito = "pt";
  donativoUrl = "";
  exportarErro = "";
  /** O aviso da pré-visualização (o logótipo ou o QR por cima de um número). */
  avisoPrevia = "";
  galeriaErro = "";
  /** Se preenchido, o preçário responde 422 com este texto (pré-visualização e descarregar). */
  precarioErro = "";
  cartaoVencedorErro = "";
  /** Se preenchido, a ficha de encomenda (B11.6) responde 422 com este texto. */
  fichaErro = "";
  /** A recusa da página de teste da folha picotada (#505). */
  testeErro = "";
  /** Se preenchido, ir buscar os ficheiros da sessão (para «Os meus guardados») responde 429 com este texto. */
  ficheirosErro = "";
  valesErro = "";
  /** Se preenchido, as etiquetas numeradas respondem 422 com este texto (pré-visualização e «usar»). */
  numeradasErro = "";
  /** A etiqueta em pré-visualização tem sítio para o código de barras (`X-Barras`). */
  cabemBarras = false;
  /** Se preenchido, o calendário de atividades responde 422 com este texto (pré-visualização e PDF). */
  calendarioErro = "";
  /** Se preenchido, o cartaz responde 422 com este texto (pré-visualização, PDF e PNG). */
  cartazErro = "";
  /** Se preenchido, a cartela responde 422 com este texto. */
  cartelaErro = "";
  /** Se preenchido, o bingo responde 422 com este texto. */
  bingoErro = "";
  /** Se preenchido, as folhas de organização respondem 422 com este texto. */
  organizacaoErro = "";
  /** Se preenchido, os crachás respondem 422 com este texto. */
  crachasErro = "";
  /** Se preenchido, a pré-visualização responde 422 com este texto. */
  previaErro = "";
  /** A pré-visualização é recusada por o servidor estar ocupado (503): passa sozinho. */
  previaOcupada = false;
  /** Se preenchido, a lista de textos (#507) é recusada com este aviso. */
  textosErro = "";
  /** O texto a confirmar antes de gerar (mais de 24 rifas por folha), conforme os campos de cada cálculo. */
  confirmar: (c: Campos) => string = () => "";
  /** Se preenchidos, o resumo do passo 3 é este aviso, por causa deste campo. */
  calculoErro = "";
  calculoCampo: keyof Campos | "" = "";
  /** Se preenchido, não se percebe o preço de cada bilhete. */
  receitaErro = "";
  anunciosCliente = "";
  anunciosSlot = "";
  partilhaEditor = false;
  problemasAtivos = true;
  responsavel = "";
  comentarios: {
    id: string;
    criado: number;
    anonimo: boolean;
    nome: string;
    visitante: number;
    texto: string;
  }[] = [];
  comentariosEnviados: NovoComentario[] = [];
  comentarioErro = "";
  problemasEnviados: unknown[] = [];
  problemaErro = "";
  partilhados = new Map<string, unknown>();
  codigosGuardados = new Map<string, unknown>();
  logotipoErro = "";
  temContacto = false;
  temQr = false;

  nova(): Sessao {
    const id = `sessao${this.proximoId++}`;
    const s: Sessao = {
      sessao: id,
      template: {
        nome: "",
        estado: "vazio",
        texto: "Carregue o PDF do seu modelo ou escolha um desenho pronto.",
        detalhe: "",
      },
      algarismos: { nome: "", estado: "vazio", texto: "—", detalhe: "" },
      info: null,
      pronto: false,
      tem_modelo: false,
      modelo_url: "",
      previa: null,
      avisos: [],
      logotipo: "",
      expira_em: 3600,
      trabalho: trabalhoLivre(),
    };
    this.sessoes.set(id, s);
    return s;
  }

  responder(corpo: unknown, estado = 200): Promise<Response> {
    return Promise.resolve(new Response(estado === 204 ? null : JSON.stringify(corpo), { status: estado }));
  }

  manejar = (entrada: RequestInfo | URL, init?: RequestInit): Promise<Response> => {
    const url = String(entrada);
    const metodo = (init?.method ?? "GET").toUpperCase();
    const cab = (init?.headers ?? {}) as Record<string, string>;
    let corpo: unknown = init?.body;
    if (typeof corpo === "string") corpo = JSON.parse(corpo);
    this.pedidos.push({
      metodo,
      url,
      lingua: cab["X-Lingua"] ?? "",
      corpo,
      nome: decodeURIComponent(cab["X-Nome"] ?? ""),
    });

    if (url === "/health") return this.responder({ estado: "ok", versao: "3.0.0" });
    if (/^\/api\/exportar\/(lista\.csv|controlo\.pdf|entrega\.pdf)$/.test(url)) {
      if (this.exportarErro) return this.responder({ detail: this.exportarErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob([url.endsWith("csv") ? "csv" : "%PDF"]), { status: 200 }));
    }
    if (url.startsWith("/api/precario/catalogo")) {
      return this.responder({
        categorias: [
          { id: "menus", nome: "Menus e combos", artigos: [] },
          {
            id: "bebidas",
            nome: "Bebidas",
            artigos: [
              {
                id: "agua",
                nome: "Água",
                emoji: "1f4a7",
                icones: ["1f4a7", "1f6b0", "1f9ca", "fluent:1f4a7"],
              },
              { id: "sumo", nome: "Sumo", emoji: "1f9c3", icones: ["1f9c3", "1f34a"] },
            ],
          },
          {
            id: "comida",
            nome: "Comida",
            artigos: [
              { id: "pizza", nome: "Pizza", emoji: "1f355", icones: ["1f355", "1f9c0"] },
              { id: "sopa", nome: "Sopa", emoji: "1f372", icones: ["1f372", "1f963"] },
            ],
          },
          {
            id: "doces",
            nome: "Doces",
            artigos: [{ id: "bolo", nome: "Bolo", emoji: "1f370", icones: ["1f370", "1f382"] }],
          },
          { id: "extras", nome: "Outros", artigos: [] },
        ],
        ocasioes: [
          {
            id: "festa_popular",
            nome: "Festa popular",
            desenho: "arraial",
            artigos: ["agua", "pizza", "bolo"],
            meses: [6, 7, 8],
          },
          { id: "natal", nome: "Natal", desenho: "natal", artigos: ["sumo", "bolo"], meses: [11, 12] },
        ],
        sugerida: "festa_popular",
        desenhos: [
          { id: "arraial", nome: "Arraial", cores: ["#bf1a2e", "#e68c00", "#fffaf0"] },
          { id: "natal", nome: "Natal", cores: ["#1f6b3a", "#c0392b", "#ffffff"] },
          { id: "quermesse", nome: "Quermesse", cores: ["#bf1a2e", "#e38c00", "#fffae6"] },
        ],
        moedas: [
          { codigo: "EUR", simbolo: "€", decimais: 2 },
          { codigo: "BRL", simbolo: "R$", decimais: 2 },
          { codigo: "USD", simbolo: "$", decimais: 2 },
        ],
        paises: { PT: "EUR", BR: "BRL", US: "USD" },
        pais: "PT",
        moeda: "EUR",
        limites: { linhas: 80, titulo: 40, subtitulo: 70, rodape: 120, nome: 40, moeda_inventada: 14 },
        logo_lugares: ["esquerda", "direita", "rodape"],
        formatos: ["A5", "A4", "A3"],
      });
    }
    if (
      url === "/api/precario/previa.png" ||
      url === "/api/precario/pdf" ||
      url === "/api/precario/etiquetas.pdf" ||
      url === "/api/precario/etiquetas-previa.png" ||
      url === "/api/precario/imagem.png"
    ) {
      if (this.precarioErro) return this.responder({ detail: this.precarioErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob([url.endsWith("pdf") ? "%PDF" : "png"]), { status: 200 }));
    }
    if (url === "/api/cartao-vencedor.pdf") {
      if (this.cartaoVencedorErro)
        return this.responder({ detail: this.cartaoVencedorErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["%PDF"]), { status: 200 }));
    }
    if (url === "/api/etiquetas/previa.png") {
      if (this.numeradasErro) return this.responder({ detail: this.numeradasErro, tipo: "aviso" }, 422);
      return Promise.resolve(
        new Response(new Blob(["png"]), {
          status: 200,
          headers: { "X-Por-Folha": "24", "X-Barras": this.cabemBarras ? "1" : "0" },
        }),
      );
    }
    if (url === "/api/calendario/previa.png" || url === "/api/calendario/pdf") {
      if (this.calendarioErro) return this.responder({ detail: this.calendarioErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob([url.endsWith("pdf") ? "%PDF" : "png"]), { status: 200 }));
    }
    if (url === "/api/bingo/previa.png" || url === "/api/bingo/pdf") {
      if (this.bingoErro) return this.responder({ detail: this.bingoErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["%PDF-"]), { status: 200 }));
    }
    if (url === "/api/organizacao/previa.png" || url === "/api/organizacao/pdf") {
      if (this.organizacaoErro) return this.responder({ detail: this.organizacaoErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["%PDF-"]), { status: 200 }));
    }
    if (url === "/api/crachas/previa.png" || url === "/api/crachas/pdf") {
      if (this.crachasErro) return this.responder({ detail: this.crachasErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["%PDF-"]), { status: 200 }));
    }
    if (url === "/api/cartela/previa.png" || url === "/api/cartela/pdf") {
      if (this.cartelaErro) return this.responder({ detail: this.cartelaErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["%PDF-"]), { status: 200 }));
    }
    if (url === "/api/cartaz/agenda.ics") {
      if (this.cartazErro) return this.responder({ detail: this.cartazErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["BEGIN:VCALENDAR"]), { status: 200 }));
    }
    if (url === "/api/cartaz/previa.png" || url === "/api/cartaz/pdf" || url.startsWith("/api/cartaz/png")) {
      if (this.cartazErro) return this.responder({ detail: this.cartazErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob([url.endsWith("pdf") ? "%PDF" : "png"]), { status: 200 }));
    }
    if (url.startsWith("/api/cartaz/catalogo")) {
      return this.responder({
        desenhos: [
          { id: "quermesse", nome: "Quermesse", cores: ["#bf1a2e", "#e38c00", "#fffae6"] },
          { id: "arraial", nome: "Arraial", cores: ["#bf1a2e", "#e68c00", "#fffaf0"] },
        ],
        formatos: ["A4", "A3", "A2"],
        logo_lugares: ["cabecalho", "rodape"],
        limites: {
          titulo: 60,
          subtitulo: 80,
          data_hora: 80,
          local: 80,
          linha: 60,
          linhas: 4,
          hora: 12,
          atividade: 60,
          programa: 8,
          legenda_link: 40,
          link: 300,
        },
      });
    }
    if (url === "/api/vales/previa.png") {
      if (this.valesErro) return this.responder({ detail: this.valesErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["png"]), { status: 200 }));
    }
    if (url.startsWith("/api/galeria/previa.png")) {
      if (this.galeriaErro) return this.responder({ detail: this.galeriaErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["png"]), { status: 200 }));
    }
    if (url.startsWith("/api/comentarios")) {
      if (metodo === "POST") {
        const c = corpo as NovoComentario;
        if (this.comentarioErro) return this.responder({ detail: this.comentarioErro, tipo: "aviso" }, 429);
        this.comentariosEnviados.push(c);
        this.comentarios.unshift({
          id: `c${this.comentarios.length}`,
          criado: 1_800_000_000 + this.comentarios.length,
          anonimo: c.anonimo,
          nome: c.anonimo ? "" : c.nome,
          visitante: c.anonimo || c.nome ? 0 : 4321,
          texto: c.texto,
        });
        return this.responder({ ok: true }, 201);
      }
      const antes = new URL(url, "http://x").searchParams.get("antes") ?? "";
      const inicio = antes ? this.comentarios.findIndex((c) => `${c.criado}~${c.id}` === antes) + 1 : 0;
      const itens = this.comentarios.slice(inicio, inicio + 2); // 2 por página: assim se testa o «Ver mais»
      const ultimo = itens[itens.length - 1];
      return this.responder({
        total: this.comentarios.length,
        itens,
        seguinte: ultimo && inicio + 2 < this.comentarios.length ? `${ultimo.criado}~${ultimo.id}` : "",
      });
    }
    if (url === "/api/problemas" && metodo === "POST") {
      if (this.problemaErro) return this.responder({ detail: this.problemaErro, tipo: "erro" }, 502);
      this.problemasEnviados.push(corpo);
      return this.responder({ numero: 42 }, 201);
    }
    if (url === "/api/publico")
      return this.responder({
        donativo_url: this.donativoUrl,
        contacto: this.temContacto,
        qr: this.temQr,
        anuncios_cliente: this.anunciosCliente,
        anuncios_slot: this.anunciosSlot,
        partilha_editor: this.partilhaEditor,
        problemas: this.problemasAtivos,
        max_numeros: 30000,
        responsavel: this.responsavel,
      });
    const pg = /^\/api\/pagina\/(\w+)$/.exec(url);
    if (pg?.[1])
      return ["termos", "privacidade", "contacto"].includes(pg[1])
        ? this.responder({
            titulo: `Página ${pg[1]}`,
            aviso: "Versão provisória de teste.",
            seccoes: [{ titulo: "Primeira secção", paragrafos: ["Um parágrafo de teste."] }],
            ligacoes:
              pg[1] === "contacto" && !this.temContacto
                ? [{ para: "/opiniao", texto: "Deixar um comentário" }]
                : [],
          })
        : this.responder({ detail: "x" }, 404);
    if (url === "/api/tutorial")
      return this.responder({
        topicos: [
          { menu: "1   Modelo", titulo: "Modelo do bilhete (PDF)", texto: "Escolha o modelo.", imagens: [] },
          {
            menu: "Galeria de desenhos",
            titulo: "Galeria de desenhos",
            texto: "Sem modelo do Canva? Escolha um desenho.",
            imagens: [],
            video: "/videos/web_galeria_pt.mp4",
          },
        ],
        video: "",
      });
    if (url === "/api/guardados/codigo" && metodo === "POST") {
      const c = corpo as { nome?: string };
      if (!c.nome || c.nome.length > 60)
        return this.responder({ detail: "Nome do guardado inválido.", tipo: "aviso" }, 422);
      const codigo = `gcd${this.codigosGuardados.size}xyzxyz`;
      this.codigosGuardados.set(codigo, corpo);
      return this.responder({ codigo });
    }
    if (url.startsWith("/api/guardados/codigo/")) {
      const d = this.codigosGuardados.get(decodeURIComponent(url.slice("/api/guardados/codigo/".length))) as
        | ({ nome: string } & Record<string, string>)
        | undefined;
      if (!d) return this.responder({ detail: "Este código não existe ou já expirou.", tipo: "aviso" }, 404);
      const { nome, ...opcoes } = d;
      return this.responder({ nome, opcoes });
    }
    if (url === "/api/editor/partilhar" && init?.method === "POST") {
      const id = `abc${this.partilhados.size}xyzxyz`;
      this.partilhados.set(id, corpo);
      return this.responder({ id });
    }
    if (url === "/api/precario/partilhar" && init?.method === "POST") {
      const id = `prc${this.partilhados.size}xyzxyz`;
      this.partilhados.set(id, corpo);
      return this.responder({ id });
    }
    if (url.startsWith("/api/precario/partilha/")) {
      const d = this.partilhados.get(decodeURIComponent(url.slice("/api/precario/partilha/".length))) as
        | { linhas: { artigo: string; nome: string; preco: string; preco2?: string }[] }
        | undefined;
      if (!d)
        return this.responder(
          { detail: "Esta ligação já não existe ou o preçário expirou.", tipo: "aviso" },
          404,
        );
      // o servidor devolve o formato de `para_dict`: preços em milésimos
      const mil = (s: string) =>
        s.trim() ? Math.round(Number.parseFloat(s.replace(",", ".")) * 1000) : null;
      return this.responder({
        precario: {
          ...d,
          linhas: d.linhas.map((l) => ({ ...l, preco: mil(l.preco), preco2: mil(l.preco2 ?? "") })),
        },
      });
    }
    if (url.startsWith("/api/editor/partilha/")) {
      const d = this.partilhados.get(decodeURIComponent(url.slice("/api/editor/partilha/".length)));
      return d
        ? this.responder({ desenho: d, sem_imagens: true })
        : this.responder({ detail: "Esta ligação já não existe ou o desenho expirou.", tipo: "aviso" }, 404);
    }
    if (url === "/api/guias")
      return this.responder({
        guias: [
          {
            nome: "escolas",
            caminho: "/rifas-para-escolas",
            titulo: "Como fazer uma rifa para a escola",
            resumo: "Uma forma simples de angariar fundos.",
          },
          {
            nome: "associacoes",
            caminho: "/rifas-para-associacoes",
            titulo: "Como fazer uma rifa para a associação",
            resumo: "Bilhetes numerados em minutos.",
          },
          {
            nome: "numerar",
            caminho: "/como-numerar-bilhetes-de-rifa",
            titulo: "Como numerar os bilhetes de uma rifa",
            resumo: "Numerar bem os bilhetes evita números repetidos.",
          },
          {
            nome: "graficas",
            caminho: "/rifas-para-graficas",
            titulo: "Rifas numeradas: guia para gráficas",
            resumo: "O cliente chega com as rifas já numeradas num PDF.",
          },
        ],
      });
    if (url.startsWith("/api/guia/")) {
      const nome = url.slice("/api/guia/".length);
      return this.responder({
        titulo:
          nome === "escolas"
            ? "Como fazer uma rifa para a escola"
            : nome === "numerar"
              ? "Como numerar os bilhetes de uma rifa"
              : nome === "precario"
                ? "Como fazer o preçário de uma festa"
                : "Como fazer uma rifa para a associação",
        intro: "Uma introdução de teste.",
        passos: [1, 2, 3, 4, 5].map((n) => ({
          titulo: `Passo ${n}`,
          texto:
            nome === "escolas" && n === 5 ? "Use a página «{sorteio:Sorteio}»." : `O texto do passo ${n}.`,
        })),
        ligacoes: { sorteio: { nome: "Sorteio", caminho: "/sorteio" } },
        dicas: ["Dica 1", "Dica 2", "Dica 3"],
        fim: "O serviço é gratuito.",
        metodo:
          nome === "sorteio"
            ? {
                titulo: "O que entregar à câmara",
                intro: "Esta exigência só foi confirmada em Lisboa.",
                dados: "Junte os dados do seu sorteio.",
                linguagem: "Linguagem de programação: TypeScript.",
                passos: ["Um.", "Dois.", "Três.", "Quatro."],
                exemplo: "Saem, por esta ordem: 29, 38, 74.",
                codigo: 'print(sortear(1, 100, 3, "semente-um"))',
                ligacao: "/sorteio?de=1&ate=100&n=3&s=semente-um",
              }
            : null,
        data_modificacao: "2026-11-27",
        frase_limite: "",
        tabela:
          nome === "quantos"
            ? {
                pergunta: "Quantos bilhetes de rifa cabem numa folha A4?",
                cabecalho: ["Tamanho do bilhete (mm)", "Margem (mm)", "Rifas por folha"],
                linhas: [["189 × 54 (desenho da galeria)", "5", "5"]],
                exemplo: "500 bilhetes a 5 por folha são 100 folhas.",
                nota: "Os valores mudam com a margem.",
              }
            : null,
      });
    }
    if (url === "/api/glossario")
      return this.responder({
        titulo: "Glossário de termos da rifa",
        intro: "Termos explicados em linguagem simples.",
        termos: [{ termo: "Série", definicao: "Um grupo de bilhetes com números próprios." }],
      });
    if (url === "/api/faq")
      return this.responder({
        perguntas: [
          {
            pergunta: "É mesmo gratuito?",
            resposta: "Sim, é gratuito e não pede conta.",
            fonte: { para: "https://exemplo.pt/diploma", texto: "Diploma de teste" },
          },
          {
            pergunta: "Os meus ficheiros ficam guardados?",
            resposta: "Não para sempre: só numa sessão temporária.",
          },
          { pergunta: "Como numerar no Canva?", resposta: "Escreva 0001.", id: "numerar-canva" },
        ],
      });
    if (url === "/api/blog")
      return this.responder({
        artigos: [
          {
            nome: "passos",
            caminho: "/como-usar-o-gerador-de-rifas",
            titulo: "Como fazer bilhetes de rifa numerados em 4 passos",
            resumo: "Guia completo do gerador, do modelo ao sorteio.",
          },
        ],
      });
    if (url.startsWith("/api/blog/"))
      return this.responder({
        titulo: "Como fazer bilhetes de rifa numerados em 4 passos",
        resumo: "Guia completo do gerador, do modelo ao sorteio.",
        seccoes: [
          {
            titulo: "Antes de começar",
            paragrafos: ["Abra a {sorteio:página do sorteio} no fim."],
            lista: ["Licença confirmada."],
          },
        ],
        video_id: "-XBMkrewmy4",
        ligacoes: { sorteio: { nome: "Sorteio", caminho: "/sorteio" } },
        guias: [{ caminho: "/rifas-para-escolas", titulo: "Como fazer uma rifa para a escola" }],
      });
    if (url === "/api/changelog")
      return this.responder({
        entradas: [
          {
            versao: "3.0.0",
            data: "2026-11-08",
            resumo: this.resumoDoChangelog,
            seccoes: [{ titulo: "Novo", itens: [this.itemDoChangelog] }],
          },
          {
            versao: "2.9.0",
            data: "2026-10-01",
            seccoes: [{ titulo: "Corrigido", itens: ["Um erro de teste."] }],
          },
        ],
      });
    if (url === "/api/linguas")
      return this.responder({
        por_defeito: this.porDefeito,
        linguas: [
          { codigo: "pt", nome: "Português" },
          { codigo: "en", nome: "English" },
        ],
      });
    if (url === "/api/titulos")
      return this.responder({ titulos: TITULOS[cab["X-Lingua"] ?? "pt"] ?? TITULOS.pt });
    const t = /^\/api\/textos\/([\w-]+)$/.exec(url);
    if (t?.[1])
      return TEXTOS[t[1]]
        ? this.responder({ lingua: t[1], textos: { ...TEXTOS.pt, ...TEXTOS[t[1]] } })
        : this.responder({ detail: "x" }, 404);
    if (url === "/api/sessoes" && metodo === "POST") return this.responder(this.nova(), 201);

    const fm = /^\/api\/sessoes\/([^/?]+)\/ficha-encomenda\.pdf$/.exec(url);
    if (fm?.[1]) {
      if (!this.sessoes.get(fm[1])) return this.responder({ detail: "Sessão expirada", tipo: "erro" }, 404);
      if (this.fichaErro) return this.responder({ detail: this.fichaErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["%PDF"]), { status: 200 }));
    }

    const tx = /^\/api\/sessoes\/[^/?]+\/textos\/(previa|gerar)$/.exec(url);
    if (tx) {
      if (this.textosErro) return this.responder({ detail: this.textosErro, tipo: "aviso" }, 422);
      if (tx[1] === "previa")
        return this.responder({
          n: 0,
          titulo: "Pré-visualização · com nomes",
          url: "data:image/png;base64,cG5n",
          aviso: this.avisoPrevia,
        });
      const cabecalhos = { "Content-Disposition": "attachment; filename*=UTF-8''Festa%20-%200001.pdf" };
      return Promise.resolve(new Response(new Blob(["%PDF"]), { status: 200, headers: cabecalhos }));
    }
    if (/^\/api\/sessoes\/[^/?]+\/folha-de-teste\.pdf$/.test(url)) {
      if (this.testeErro) return this.responder({ detail: this.testeErro, tipo: "aviso" }, 422);
      return Promise.resolve(new Response(new Blob(["%PDF"]), { status: 200 }));
    }

    const fs = /^\/api\/sessoes\/([^/?]+)\/ficheiro\/(template|algarismos)$/.exec(url);
    if (fs?.[1]) {
      if (this.ficheirosErro) return this.responder({ detail: this.ficheirosErro, tipo: "aviso" }, 429);
      const f = this.sessoes.get(fs[1])?.[fs[2] as "template" | "algarismos"];
      if (!f) return this.responder({ detail: "Sessão expirada", tipo: "erro" }, 404);
      if (f.estado !== "ok") return this.responder(null, 204);
      const cabecalhos = {
        "Content-Disposition": `attachment; filename="x"; filename*=UTF-8''${encodeURIComponent(f.nome)}`,
      };
      return Promise.resolve(new Response(`bytes de ${f.nome}`, { status: 200, headers: cabecalhos }));
    }

    const m = /^\/api\/sessoes\/([^/?]+)(?:\/(\w+))?(?:\?.*)?$/.exec(url);
    if (!m?.[1]) return this.responder({ detail: "Rota inexistente" }, 404);
    const [, id, acao] = m;
    const s = this.sessoes.get(id);
    if (!s || this.falhaSessaoPerdida)
      return this.responder({ detail: "Sessão expirada", tipo: "erro" }, 404);

    if (!acao && metodo === "GET") return this.responder(s);
    if (!acao && metodo === "DELETE") {
      this.sessoes.delete(id);
      return this.responder(null, 204);
    }
    if (acao === "template" && metodo === "PUT") {
      const nome = decodeURIComponent(cab["X-Nome"] ?? "");
      const novo = this.respostaTemplate
        ? this.respostaTemplate(s, nome)
        : {
            ...s,
            tem_modelo: true,
            previa: null, // como o servidor a sério: um modelo novo deita fora a pré-visualização
            modelo_url: `/api/sessoes/${id}/modelo.pdf`,
            template: { nome, estado: "ok" as const, texto: `✔ 5 bilhetes\n${nome}`, detalhe: "" },
            algarismos: s.algarismos.nome
              ? s.algarismos
              : {
                  nome: "",
                  estado: "precisa" as const,
                  texto: "Falta o ficheiro dos algarismos.",
                  detalhe: "",
                },
            info: { n_campos: 5, primeiro: "0001", ultimo: "0005", digitos: 4, tem_folha: false },
          };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "logotipo" && (metodo === "PUT" || metodo === "DELETE")) {
      if (metodo === "PUT" && this.logotipoErro)
        return this.responder({ detail: this.logotipoErro, tipo: "aviso" }, 422);
      const nome = metodo === "PUT" ? decodeURIComponent(cab["X-Nome"] ?? "") : "";
      const novo: Sessao = { ...s, logotipo: nome };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "galeria" && metodo === "POST") {
      if (this.galeriaErro) return this.responder({ detail: this.galeriaErro, tipo: "aviso" }, 422);
      const d = corpo as { desenho: string };
      const novo: Sessao = {
        ...s,
        pronto: true,
        tem_modelo: true,
        modelo_url: `/api/sessoes/${id}/modelo.pdf`,
        template: {
          nome: `galeria-${d.desenho}.pdf`,
          estado: "ok",
          texto: "✔ 1 bilhete (galeria)",
          detalhe: "",
        },
        algarismos: { nome: "galeria.pdf", estado: "ok", texto: "✔ letra Vera", detalhe: "" },
        info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true },
      };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "vales" && metodo === "POST") {
      if (this.valesErro) return this.responder({ detail: this.valesErro, tipo: "aviso" }, 422);
      const novo: Sessao = {
        ...s,
        pronto: true,
        tem_modelo: true,
        modelo_url: `/api/sessoes/${id}/modelo.pdf`,
        template: { nome: "vales-arraial.pdf", estado: "ok", texto: "✔ 1 bilhete (vale)", detalhe: "" },
        algarismos: {
          nome: "vales-arraial-algarismos.pdf",
          estado: "ok",
          texto: "✔ letra Vera",
          detalhe: "",
        },
        info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true },
      };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "etiquetas" && metodo === "POST") {
      if (this.numeradasErro) return this.responder({ detail: this.numeradasErro, tipo: "aviso" }, 422);
      const formato = (corpo as { formato?: string } | undefined)?.formato ?? "65x35";
      const novo: Sessao = {
        ...s,
        pronto: true,
        tem_modelo: true,
        modelo_url: `/api/sessoes/${id}/modelo.pdf`,
        template: {
          nome: `etiquetas-${formato}.pdf`,
          estado: "ok",
          texto: "✔ 1 bilhete (etiqueta)",
          detalhe: "",
        },
        algarismos: {
          nome: `etiquetas-${formato}-algarismos.pdf`,
          estado: "ok",
          texto: "✔ letra Vera",
          detalhe: "",
        },
        info: {
          n_campos: 1,
          primeiro: "0001",
          ultimo: "0001",
          digitos: 4,
          tem_folha: true,
          tem_barras: (corpo as { barras?: boolean } | undefined)?.barras === true,
        },
      };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "editor" && metodo === "POST") {
      if (this.galeriaErro) return this.responder({ detail: this.galeriaErro, tipo: "aviso" }, 422);
      const novo: Sessao = {
        ...s,
        pronto: true,
        tem_modelo: true,
        modelo_url: `/api/sessoes/${id}/modelo.pdf`,
        template: { nome: "editor.pdf", estado: "ok", texto: "✔ 1 bilhete (editor)", detalhe: "" },
        algarismos: { nome: "editor-algarismos.pdf", estado: "ok", texto: "✔ letra Vera", detalhe: "" },
        info: { n_campos: 1, primeiro: "0001", ultimo: "0001", digitos: 4, tem_folha: true },
      };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "algarismos" && metodo === "PUT") {
      const nome = decodeURIComponent(cab["X-Nome"] ?? "");
      const novo: Sessao = {
        ...s,
        pronto: !!s.info,
        algarismos: { nome, estado: "ok", texto: `✔ imagem ${nome}`, detalhe: "" },
      };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "calcular") {
      const c = corpo as Campos;
      const linhas = (corpo as { textos_n?: number }).textos_n ?? 0;
      const falta = linhas > 0 && linhas !== Number(c.fim) - Number(c.inicio) + 1;
      return this.responder({
        folha: null,
        lista: falta
          ? { texto: `A lista tem ${linhas} linhas.`, ate: String(Number(c.inicio) + linhas - 1) }
          : null,
        resumo: {
          texto:
            this.calculoErro ||
            `${Math.floor((Number(c.fim) - Number(c.inicio)) / Number(c.passo || 1)) + 1 - (c.saltar ? c.saltar.split(",").length : 0)} números`,
          aviso: false,
          max_ativo: c.modo === "varios",
          campo: this.calculoCampo,
        },
        receita: {
          texto: c.preco && !this.receitaErro ? `a ${c.preco} se vender todos.` : "",
          erro: this.receitaErro,
          exemplo: "1,50 €",
        },
        confirmar: this.confirmar(c),
      });
    }
    if (acao === "previa") {
      if (this.previaOcupada)
        return this.responder({ detail: "O servidor está ocupado.", tipo: "aviso" }, 503);
      if (this.previaErro) return this.responder({ detail: this.previaErro, tipo: "aviso" }, 422);
      const novo: Sessao = {
        ...s,
        previa: {
          n: (s.previa?.n ?? 0) + 1,
          titulo: "Pré-visualização · números 0001 a 0005",
          url: `/api/sessoes/${id}/previa.pdf?n=${(s.previa?.n ?? 0) + 1}`,
          aviso: this.avisoPrevia,
        },
      };
      this.sessoes.set(id, novo);
      return this.responder(novo);
    }
    if (acao === "gerar") {
      const primeiro = this.passos[0] ?? { ...trabalhoLivre(), estado: "a_gerar", texto: "A gerar…" };
      const novo: Sessao = { ...s, trabalho: { ...primeiro, estado: "a_gerar" } };
      this.sessoes.set(id, novo);
      return this.responder(novo, 202);
    }
    if (acao === "trabalho") {
      const passo = this.passos.length > 1 ? this.passos.shift() : this.passos[0];
      const tr = passo ?? s.trabalho;
      this.sessoes.set(id, { ...s, trabalho: tr });
      return this.responder(tr);
    }
    if (acao === "cancelar") {
      const tr: Trabalho = { ...s.trabalho, estado: "a_cancelar", texto: "A cancelar…" };
      this.sessoes.set(id, { ...s, trabalho: tr });
      return this.responder(tr);
    }
    return this.responder({ detail: "Rota inexistente" }, 404);
  };

  instalar(): this {
    vi.stubGlobal("fetch", vi.fn(this.manejar));
    return this;
  }

  chamadas(metodo: string, padrao: RegExp): Pedido[] {
    return this.pedidos.filter((p) => p.metodo === metodo && padrao.test(p.url));
  }
}
