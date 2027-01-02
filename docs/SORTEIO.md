# Sorteio verificável

A página **Sorteio** (`/sorteio`) sorteia números de forma que **qualquer pessoa possa repetir o sorteio e obter o mesmo resultado**. Faz-se tudo no browser (nada vai ao servidor) e a ligação que se copia repete o mesmo sorteio.

## O que decide o resultado

Só quatro coisas: os números que entram (o intervalo, contado de quanto em quanto se numerou a rifa e sem os que se saltam, ou, se a houver, a lista de vendidos), **quantos** se sorteiam e o **código público do sorteio**. No algoritmo, no código e nas ligações (`s=`, `p=`) este código chama-se **semente**, o termo técnico; nos textos do site chama-se sempre «código público do sorteio» (issue #375), porque «semente» não diz nada a quem não é da área. Não há acaso escondido: com os mesmos quatro dados sai sempre o mesmo resultado.

## O algoritmo (a referência é `src/core/sorteio.py`; o browser faz o mesmo em `sorteador.ts`)

1. Os números possíveis são os inteiros de `de` a `ate` (inclusive) menos os que se saltam, por ordem crescente (`N` números). Com uma lista, são só os da lista, sem repetidos, com as mesmas duas condições (ver «Só entre os números de uma lista»): os passos 2 a 4 não mudam.
2. Um inteiro em `[0, m)` com o contador `c` sai de `SHA-256(semente + ":" + c + ":" + j)`, para `j = 0, 1, 2…`: tomam-se os 8 primeiros bytes (big-endian) como `x`; se `x < 2⁶⁴ − (2⁶⁴ mod m)` devolve-se `x mod m`; senão tenta-se o `j` seguinte (a rejeição evita enviesar o resultado).
3. Baralha-se parcialmente: para `i = 0 … quantos−1`, `r` é um inteiro em `[0, N−i)` com o contador `i`, e trocam-se as posições `i` e `i+r`.
4. Os sorteados são as primeiras `quantos` posições, pela ordem em que saem (1.º, 2.º…).

A semente é o texto escrito, sem espaços nas pontas, em UTF-8 (até 200 caracteres). Limites: até 1 000 000 de números e 100 sorteados.

## Verificar sem o site

```python
from core import sorteio          # com src/ no caminho
sorteio.sortear(1, 100, 3, "semente-um")        # [29, 38, 74]
sorteio.sortear(1, 500, 4, "Lotaria 2026-12-24 12 34 45", ((13, 13), (100, 110)))   # [495, 382, 7, 329]
```

Os mesmos vetores estão em `tests/test_sorteio.py` (Python) e `src/web/frontend/src/sorteador.test.ts` (TypeScript): se um mudar, o outro tem de mudar; é assim que se garante que o site e a referência dão o mesmo.

A mesma descrição, em 22 línguas e com o código Python que corre sozinho, está na secção «O que entregar à câmara» do guia `/sorteio-de-rifa-verificavel` (`src/web/guias/sorteio_metodo.py`, issue #310), para juntar ao pedido de autorização. A exigência só foi confirmada em [Lisboa](https://servicos.lisboa.pt/pedidos/detalhe/jogos-de-fortuna-ou-azar-autorizacao-de-exploracao) (visto em 2026-12-23): linguagem de programação, algoritmo e, se subsistirem dúvidas, uma simulação. O texto nunca diz que a câmara aceita.

## Rifas numeradas de N em N (#503)

Numa rifa de 1 a 1000 numerada de 2 em 2 não há 0002: em «De quanto em quanto» escreve-se o mesmo que ao gerar, e o passo 1 só tem 1, 3, 5… 999. É o mesmo que saltar todos os outros (`sorteio.contados`), por isso os passos 2 a 4 e os vetores não mudam. Na ligação vai em `ps=2`, à frente (uma ligação cortada continua a dizê-lo); sem ele conta-se de 1 em 1, como em todas as ligações anteriores. Na app Windows o campo já vem com o da rifa da janela principal. Com uma lista manda a lista, e o campo não aparece no site.

```python
sorteio.sortear(1, 1000, 5, "semente-um", ((13, 13),), sorteio.contados(1, 1000, 2))   # [663, 443, 191, 207, 309]
```

## Só entre os números de uma lista (#500)

«Só entram os números de uma lista» substitui o passo 1 pela lista. É exatamente o mesmo que saltar todos os números que lá não estão: uma lista com todos os números do intervalo dá o sorteio de sempre, e a folha para a câmara municipal continua certa. A lista lê-se no browser (`listaSorteio.ts`) ou na app Windows (`core/sorteio_lista.py`, a referência); os casos de teste são os mesmos, em `src/web/frontend/src/listaSorteio.casos.json`.

```python
sorteio.sortear(1, 100, 3, "semente-um", (), [3, 14, 15, 35, 65, 79, 89, 92])   # [65, 14, 79]
```

### Como se lê

- **Lista:** uma coluna de números, ou uma só linha com números separados por espaços, `,` ou `;`. Aceita intervalos (`13, 100-110`).
- **Tabela** (mais do que uma coluna): os números vêm de **uma** coluna. Na nossa lista em CSV é «Número» (na língua em uso); nas outras escolhe-a a pessoa. Sem escolha não entra nenhum número: um telefone ou uma data nunca passam por rifas.
- **Linhas que entram:** a nossa lista tem todos os bilhetes, vendidos ou não, por isso entram só as linhas com «Nome» preenchido (senão «Contacto», senão «Pago»). Na dúvida escolhe a pessoa, com a contagem de cada hipótese à vista: ninguém preenchido, uma venda só com o contacto, um «Pago» com «sim» e «não», ou outra tabela com colunas por preencher.
- **Um número** é a célula inteira, com 1 a 9 algarismos, e pode ter antes o prefixo da série (`A-0001` conta como 1). Na coluna «Número» da nossa lista em CSV, e só aí, aceita-se também o sufixo da rifa (`0001-A`): noutro sítio, `24-Dez` passava por uma rifa. O resto (`12a`, `1.5`, `-5`, `12/03`, `Rua 5`) avisa-se e fica de fora, tal como os repetidos (contam uma vez) e os que estão fora do intervalo ou em «Saltar números».
- **Várias séries não se sorteiam juntas:** o sorteio só conhece inteiros e A-0001 e B-0001 seriam ambos o 1. A página recusa e diz porquê; sorteia-se uma série de cada vez. Um sufixo diferente conta como outra série (duas rifas misturadas no mesmo ficheiro).
- Limites: 8 MB por ficheiro (UTF-8, UTF-16 ou Windows-1252) e 1 000 000 de números.

### A impressão digital

O ficheiro «só números» (botão «Descarregar só os números») tem os números que entram, por ordem crescente, sem repetidos nem zeros à esquerda, um por linha, cada linha acabada em LF (`\n`), sem BOM. A **impressão digital** da lista é o SHA-256 desse ficheiro, em hexadecimal, mostrado em 8 grupos de 8. Confere-se sem o site com `sha256sum numeros.txt` (Linux), `shasum -a 256 numeros.txt` (macOS) ou `Get-FileHash numeros.txt` (Windows). Convém publicá-la **antes** de obter o código: depois já ninguém pode mudar a lista.

### A lista dentro da ligação

`/sorteio?l=<quantos>-<impressão digital>&de=…&ate=…&n=…&s=…#lista=<dados>.<conferência>`

- `l` vem primeiro: uma ligação cortada continua a dizer que houve uma lista, e então a página nunca sorteia entre todos os números.
- `<dados>` é o mais curto de dois: `i` + intervalos (distância ao fim do anterior e, se tiver mais do que um número, `-` e quantos mais; em base 36, separados por `.`), ou `b` + primeiro número em base 36 + `.` + mapa de bits em base64url (6 números por carater).
- `<conferência>` são os 8 primeiros algarismos do SHA-256 da pesquisa (`?l=…`) seguida de `<dados>`. Apanha uma ligação cortada ou mexida em qualquer ponto, código incluído. Não é uma assinatura: quem a queira forjar refaz a conta, e por isso a impressão digital mostra-se sempre, para comparar com a que foi anunciada.
- O que vai depois do `#` nunca chega ao servidor. Nomes e contactos não vão em lado nenhum, nem ficam guardados no browser.
- A ligação inteira não passa de 2000 carateres (`MAX_LIGACAO`), para as apps de mensagens não a cortarem: chega para qualquer rifa até cerca de 10 000 números, com os vendidos que forem. Se não couber, `<dados>` é só `f`: quem abre a ligação tem de abrir também o ficheiro «só números», e o resultado só aparece se a impressão digital for a mesma.

Sem `n`, `s` nem `p`, a ligação abre com a lista posta e **por sortear**: é a que o quadro de números faz (#502, `docs/QUADRO.md`).

A app Windows não faz ligações: mostra a impressão digital e grava o ficheiro «só números», que se abre no site com o mesmo intervalo e o mesmo código.

## Imagem do resultado e sorteios feitos no aparelho (#511)

Só no site, tudo no browser. A imagem (`sorteioImagem.ts`, quadrada 1080×1080 ou vertical 1080×1920) só se faz com o resultado à vista; leva o título, os números pela ordem, a data, o domínio e o caminho para confirmar (a ligação completa vai no texto da partilha), a lista abreviada se houver e, só se a pessoa marcar, o prémio. A lista (`sorteiosFeitos.ts`, `localStorage` `rifas.sorteios`, os últimos 20) guarda os sorteios feitos aqui, nunca os que se abrem por uma ligação, e nunca nomes. A data da imagem é a da lista; num sorteio aberto por ligação é a do dia em que se faz a imagem.

Num sorteio de nomes não há imagem, e a lista dos sorteios feitos guarda as posições e a impressão digital, nunca os nomes.

## Sortear nomes (#510)

Em `/sorteio`, «Nomes» (ou `/sorteio?nomes`). O algoritmo é o mesmo: cada nome vale a sua **posição na lista** e sorteiam-se posições de 1 a N, sem saltos (`sortear(1, N, quantos, semente)`). Por isso a **ordem da lista conta** e qualquer pessoa confere o resultado com o sorteio de números. A referência é `core/sorteio_nomes.py`; o browser faz o mesmo em `nomesSorteio.ts`, com os mesmos casos (`nomesSorteio.casos.json`).

- **Leitura:** um nome por linha. Tiram-se as linhas vazias, os espaços a mais e as marcas invisíveis que as apps de mensagens juntam, e o texto passa a NFC. Até 10 000 nomes.
- **Repetidos:** dois nomes que só mudam em maiúsculas são o mesmo. Avisam-se sempre e entram uma vez, na posição do primeiro; com a caixa marcada entram todas as linhas, e a mesma pessoa pode então sair mais do que uma vez.
- **Impressão digital:** o SHA-256 dos nomes que entram, em UTF-8, um por linha, cada linha acabada em LF.
- **Roleta** (até 24 nomes) ou **nomes a passar:** só efeito, no ecrã do #501. O resultado já está calculado quando abrem, e o ângulo onde a roleta para sai dele. As cores das fatias têm luminosidade parecida, para não piscar.
- **Tirar quem já saiu:** apaga da lista os sorteados, com as repetições. É uma lista nova, com outra impressão digital.

### Os nomes e a ligação

Os nomes vivem na memória da página: não vão ao servidor, não se guardam e não ficam no endereço depois de sortear. Por isso não há cartão do vencedor (faz-se no servidor), imagem nem leitura em voz alta (há browsers que a fazem na nuvem), e as caixas não têm corretor nem tradução automática.

`/sorteio?nomes=<quantos entram>&n=…&s=…#nomes=<impressão digital>.<nomes>.<conferência>`

- Por omissão `<nomes>` vai vazio: quem abre a ligação vê as posições que saíram e, se colar a mesma lista, os nomes. A impressão digital não é segredo: quem já tiver uma lista consegue confirmar se é aquela.
- Só com a caixa «Pôr os nomes na ligação», ao lado do aviso, vai a lista inteira, em base64url. A caixa abre desligada em cada sorteio e só aparece se a ligação couber em 2000 carateres (cerca de 100 nomes).
- O que vai depois do `#` nunca chega ao nosso servidor, mas a ligação passa pela app em que se envia.
- `<conferência>` é como a da lista de números: uma ligação cortada ou mexida não mostra nenhum resultado.

Na app Windows (menu «Extras») dá os mesmos nomes; não tem roleta nem ligações.

## Pôr o sorteio noutro site (#512)

«Pôr no meu site» (`PorNoSite.tsx`) dá o código de uma `<iframe>` para `/sorteio-incorporado?lingua=<língua>` (`SorteioIncorporado.tsx`).

- **Com um resultado à vista**, o endereço leva a seguir o mesmo que a ligação do sorteio (`&de=…&s=…#lista=…`) e a página só o mostra: os dados não se mudam, para ninguém tirar dali outro resultado como se fosse o da rifa. Se faltar ou sobrar alguma coisa no endereço, não aparece resultado nenhum. Uma lista que não cabe na ligação também não cabe aqui, e a página diz-o em vez de dar o código.
- **Sem resultado**, é um sorteio por preencher, que cada visitante usa por si.
- Um sorteio de nomes não se põe noutro site: era publicar os nomes.

**É a única página que outro site pode mostrar.** O resto leva sempre `X-Frame-Options: SAMEORIGIN`; quem serve esta (`app.frontend_estatico`) marca o pedido e só então o cabeçalho falta. A exceção é por endereço exato, tal como chegou (`raw_path`): com maiúsculas, barras a mais, outra codificação ou prefixo de língua é um 404 bloqueado, e por isso a língua vai em `?lingua=`. Os testes estão em `tests/test_web_cabecalhos.py` e, num browser a sério, em `e2e/paginas.spec.ts`. Regras para quem lhe mexer:

- nada do resto do site se monta nela (`main.tsx` decide ao abrir, uma só vez) e todas as ligações abrem noutro separador;
- não lê nem escreve cookies nem armazenamento local, não regista o service worker, não tem anúncios e não envia estatísticas nem avisos de erro; o servidor não a conta como página vista;
- fica fora dos motores de pesquisa (`noindex` na página e no cabeçalho, fora do sitemap e de `seo.ROTAS`), mas não do `robots.txt`: o robô tem de a ler para ver o `noindex`.

O único pedido a terceiros é o do botão do drand, com o aviso ao lado. Na app Windows não existe: um programa instalado não se mostra num site.

## A semente é o que torna o sorteio honesto

O algoritmo é público, por isso **quem escolhe a semente controla o resultado**. Para ninguém poder escolher uma semente que lhe dê um número favorável, a semente tem de ser algo que:

- **ninguém controla** (nem quem organiza a rifa); e
- **só se conhece depois de fechadas as vendas** (e de se saber que números foram vendidos).

Fonte recomendada: a aleatoriedade pública do [drand](https://drand.love) (o botão «Obter o código do drand» é o caminho principal na página e põe `drand:<ronda>:<aleatoriedade>`; para ser verificável anuncie **antes** a ronda ou a hora). Em «Anunciei uma hora ou uma ronda» (#615) o botão pede exatamente essa: com a hora, a primeira ronda publicada a partir dela (`core/sorteio.py::ronda_do_drand`, espelhado em `drand.ts`); o resultado mostra a ronda e a hora. O sorteio incorporado noutro site continua a pedir só a mais recente. **Combine a fonte do código com os participantes antes de abrir as vendas** e, em Portugal, o método com a câmara municipal: o regulamento pode ter regras próprias.

O site já **não recomenda a lotaria** como semente (decisão do dono, 2026-12-22, issue #304): há regulamentos municipais, como o de Lisboa, que não deixam basear os prémios nela. No Brasil é o contrário: a Lei 5.768/1971 (art. 4.º, § 1.º, alínea d) prevê, nas rifas autorizadas, os resultados da Loteria Federal, e os textos de `pt-br` dizem-no (`web/guias/pt_br.py`), sem prometer que o nosso método serve. O campo continua a aceitar qualquer texto.

## O que isto não é

É uma ferramenta de transparência, **não** um sorteio com valor legal: as regras de uma rifa (licença da câmara municipal, regras para associações) são da responsabilidade de quem a organiza (ver os Termos do site e `docs/PLANO_PRODUTO.md` §5).

## Equipas, pares e amigo secreto (#519)

Em `/sorteio`, «Equipas, pares e amigo secreto» (ou `/sorteio?grupos`). A referência é `core/grupos.py`; o browser faz o mesmo em `grupos.ts`, com os mesmos casos (`grupos.casos.json`, com um acaso fixo só para os testes). A lista lê-se como a dos nomes e cada nome entra uma só vez.

**Não é um sorteio verificável:** é ao acaso (`crypto.getRandomValues` no site, `secrets` na app), sem código público e sem ligação que o repita. No amigo secreto, quem tivesse o código e a lista descobria todos os pares. Para prémios de uma rifa usa-se o sorteio de números ou de nomes.

- **Equipas:** baralha e distribui à vez; os tamanhos diferem no máximo em 1. **Pares:** com um número ímpar, o último grupo fica com três.
- **Amigo secreto:** de 3 a 200 pessoas. Baralha até sair um sorteio em que ninguém calha a si próprio nem a quem não pode (cada sorteio possível com a mesma probabilidade); com regras tão apertadas que não saia em 200 tentativas, constrói um (emparelhamento). Antes disso confirma se há solução e, se não houver, diz quem fica sem ninguém (teorema de Hall).

### Como cada pessoa recebe o seu par

Não há servidor: quem organiza vê só os nomes e, em cada um, «Copiar ligação» e «Partilhar». A ligação é `/sorteio?amigo#amigo=<quem e a quem, em base64url>.<conferência>`. Ao servidor só chega `?amigo`; o que vai depois do `#` nunca sai do browser. Quem a abre vê o seu nome e só depois de carregar vê quem lhe calhou.

- O base64url **não é cifra**: só evita que quem organiza leia o par ao copiar a ligação. Quem abrir a ligação de outra pessoa vê o resultado dela, e a página avisa.
- Nada se guarda: fechar ou recarregar a página perde o sorteio, e a página pede para enviar as ligações antes.
- Na app Windows não há ligações: «Passe o computador a Ana», mostra, esconde, e segue para a pessoa seguinte.
