ARTIGOS = {
    "passos": {
        "titulo": "Com fer butlletes de rifa numerades en 4 passos",
        "resumo": "Guia completa del generador: carregar la plantilla, triar els números, generar el PDF, controlar les vendes i sortejar el guanyador, sense crear compte.",
        "seccoes": [
            {"titulo": "Abans de començar", "paragrafos": [
                "Una rifa reuneix tres feines: fer les butlletes, saber qui s'ha quedat amb cada número i sortejar sense discussions. Aquest article segueix aquest ordre, amb un exemple que pot copiar: una associació que vol 1000 butlletes per a la festa d'estiu.",
                "Necessita un ordinador o un telèfon amb navegador. No cal compte. La llicència de la rifa es demana a l'autoritat local, perquè les normes canvien d'un país a un altre. Confirmi-ho abans de vendre la primera butlleta.",
                "Si vol fer servir el seu propi disseny, prepari dos fitxers: la plantilla de la butlleta en PDF i un segon fitxer amb les xifres del 0 al 9 amb la mateixa lletra. Si no té cap disseny, al web n'hi ha {desenhos} de fets.",
            ]},
            {"titulo": "Pas 1: la plantilla de la butlleta", "paragrafos": [
                "Obri la pàgina {criar:per crear les rifes}. A Canva, o en un altre programa, escrigui el número d'exemple 0001 a la matriu i a la part principal de la butlleta, i descarregui el PDF. El número ha de ser text, no una imatge. Només s'utilitza la primera pàgina.",
                "Pot lliurar una butlleta sola o un full ja muntat amb 0001, 0002, 0003 i així successivament. Quan la plantilla té una sola butlleta, el generador omple el full amb còpies, les que hi caben, i mostra els camps {t:lay_papel}, {t:lay_margem} i {t:lay_por_folha}. Si n'hi caben més de 24, avisa que quedaran petites i difícils de retallar.",
                "Sense disseny, té dues opcions en el mateix pas: la galeria de {modelos:models preparats} o l'{editor}. En tots dos casos les xifres queden preparades i es salta el pas 2.",
            ]},
            {"titulo": "Pas 2: la lletra dels números", "paragrafos": [
                "El generador escriu els números amb la mateixa lletra del seu disseny, per això necessita veure les deu xifres. El millor és un PDF amb el text 0123456789, amb la mateixa lletra i gruix, perquè el resultat quedi nítid a qualsevol mida. També accepta PNG o JPG, amb les xifres en una fila i un petit espai entre elles. Cada fitxer pot tenir fins a {upload_mb} MB.",
                "Després de carregar els dos fitxers, l'anàlisi diu quantes butlletes troba per pàgina i quins números d'exemple ha llegit. Si no troba el 0001, torni al disseny i comprovi que el número és text.",
            ]},
            {"titulo": "Pas 3: els números", "paragrafos": [
                "A l'exemple de l'associació, escrigui 1 a {t:de} i 1000 a {t:ate}. El camp {t:algarismos} indica amb quantes xifres s'escriu: amb 4, el primer surt com 0001. Si vol vendre talonaris diferents, escrigui un prefix a {t:web_prefixos}: A- dona A-0001. Amb A- i B-, cada sèrie repeteix l'interval i té els seus propis PDF. A {t:web_saltar} pot treure números, per exemple 13, 100-110.",
                "Si fa els retalls amb guillotina, activi {t:web_marcas}. Si escriu el preu a {t:web_preco_cada}, el web mostra quant rendeix la rifa si es ven tot. Amb 1000 butlletes a 2 euros són 2000 euros, abans de treure les despeses.",
                "Hi ha dues maneres de rebre el resultat. {t:modo_varios} reparteix la feina en fitxers amb un màxim de números, que ha de ser múltiple de les butlletes per full. {t:modo_unico} ho ajunta tot en un sol fitxer.",
            ]},
            {"titulo": "Pas 4: generar i imprimir", "paragrafos": [
                "Escrigui el {t:nome_ficheiros}, que és obligatori. Premi {t:previa} per veure el primer full amb números reals i confirmar la lletra, la mida i la posició. Després premi {t:gerar}. Cada PDF es verifica al final: pàgines i números.",
                "Si surt un sol fitxer, es descarrega un PDF. Si en surten diversos, es descarrega un ZIP amb tots. Els noms segueixen el que ha escrit, amb l'interval, per exemple «Festa d'estiu - 0001 - 0300.pdf». En imprimir, triï «Mida real» o 100 %, mai «Ajusta a la pàgina», o les butlletes canviaran de mida.",
            ]},
            {"titulo": "Controlar les vendes", "paragrafos": [
                "Numerar és la meitat de la feina. {t:web_exportar_csv} dona un fitxer que s'obre a Excel o a Calc, amb una butlleta per línia i columnes en blanc per al nom, el contacte i el pagament. {t:web_folha_controlo} dona el mateix en PDF, per imprimir-lo i omplir-lo a mà en una parada sense ordinador.",
                "El botó {t:web_copiar_ligacao} copia una adreça amb els números i les opcions que ha triat. No porta la plantilla ni les xifres: qui l'obri ha de carregar els fitxers. Serveix per passar la configuració a un company o per no haver-la de tornar a escriure.",
            ]},
            {"titulo": "El sorteig i les altres eines", "paragrafos": [
                "Després de vendre, faci servir la pàgina del {sorteio}. Escrigui el primer i l'últim número, tregui els que no s'han venut i faci servir un codi públic que ningú controli. Qualsevol persona pot repetir el càlcul i confirmar el resultat.",
                "Al voltant de la rifa hi ha més eines: la {calculadora} per triar el preu, el {cartaz} per anunciar-la, el {precario} per a la parada de menjar i el {calendario}. El web és en {n_linguas} llengües. Si prefereix aprendre amb imatges, vegi el {tutorial:tutorial pas a pas}.",
            ]},
            {"titulo": "Llista per al dia que imprimeixi", "paragrafos": ["Abans d'enviar-ho tot a la impressora, dediqui cinc minuts a això:"], "lista": [
                "Llicència o comunicació confirmada, si cal.",
                "Data del sorteig, premis i contacte visibles a la butlleta.",
                "Vista prèvia revisada, amb les xifres en la lletra correcta.",
                "Un full de prova imprès al 100 % i mesurat amb una regla.",
                "Llista CSV o full de control descarregat.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Dissenyar una rifa sense instal·lar programes",
        "resumo": "No té Canva? Dissenyi la butlleta a l'editor del web: textos, formes, matriu i número. Comenci en blanc o amb un exemple i generi el PDF numerat.",
        "seccoes": [
            {"titulo": "Quan l'editor és la millor opció", "paragrafos": [
                "L'{editor} serveix per a qui necessita una butlleta en uns quants dies i no vol aprendre un programa de disseny. Dibuixa al navegador, amb el ratolí o el dit, i el resultat entra directament al generador com a plantilla.",
                "Si ja té un disseny de Canva que li agrada, no necessita l'editor: exporti'l a PDF i carregui'l. Si només vol escriure el títol i els premis en una maqueta feta, la galeria de {modelos:models preparats} és més ràpida. L'editor queda entremig: llibertat per posar cada cosa on vol, sense instal·lar res.",
            ]},
            {"titulo": "Començar en blanc o amb un exemple", "paragrafos": [
                "El botó {t:web_editor_modelo} posa a la pantalla una butlleta completa: nom de l'associació i lloc, títol, dos premis, la data del sorteig, el número al seu lloc i una matriu per a qui ven. Són textos d'exemple per substituir. Per a la majoria de rifes és més fàcil canviar aquest que començar de zero.",
                "Si prefereix començar en blanc, hi ha poques peces, i n'hi ha prou:",
            ], "lista": [
                "{t:web_editor_texto}, amb mida, color, negreta i alineació.",
                "{t:web_editor_retangulo}, per a marcs i franges de color.",
                "{t:web_editor_linha}, per exemple per marcar on se separa la matriu.",
                "{t:web_editor_numero}, el número d'exemple que el generador substituirà.",
                "{t:web_editor_imagem}, per al logotip, en PNG o JPG de fins a 1 MB.",
            ]},
            {"titulo": "El número i la matriu", "paragrafos": [
                "Hi ha una regla que convé no oblidar. El número 0001 apareix una vegada, o dues si la butlleta té matriu. Amb matriu, la mateixa numeració surt pels dos costats: un es queda amb qui ven i l'altre va amb qui compra. El dia del sorteig, això és el que resol els dubtes.",
                "Els altres textos no poden tenir seqüències com 0123, perquè el generador les confondria amb el número de la butlleta. Les dates no són cap problema. En un telèfon, un grup solt que comenci per zero, com el 000 de «612 000 123», es rebutja: escrigui el número sense espais.",
            ]},
            {"titulo": "Col·locar les peces", "paragrafos": [
                "Arrossegui cada element al seu lloc. Si alguna cosa ha quedat amagada darrere d'un rectangle, faci servir {t:web_editor_frente}. Per repetir una línia de premi, faci servir {t:web_editor_duplicar} i canviï només el text. Si s'equivoca, hi ha {t:web_editor_desfazer} i {t:web_editor_refazer}. També pot triar el color de fons, girar un text 90 graus (útil a la matriu) i canviar la mida de la butlleta.",
                "Un consell pràctic: pocs colors i lletra gran. Una butlleta de rifa es llegeix a la mà, sovint amb pressa. Posi el premi principal destacat, la data ben visible i el número amb espai al voltant.",
            ]},
            {"titulo": "Passar al generador", "paragrafos": [
                "Quan estigui a punt, premi {t:web_galeria_usar}. El disseny passa a ser la seva plantilla, les xifres queden preparades i només falta {criar:triar els números}. A partir d'aquí és igual que qualsevol altra rifa: interval, prefix si el vol, marques de tall, vista prèvia i PDF.",
                "Per exemple, una classe vol 200 butlletes. Dissenya la butlleta amb matriu, tria de l'1 al 200, comprova el full a la vista prèvia i genera. Si hi caben 5 butlletes per full, imprimeix 40 fulls. Si n'hi caben 8, imprimeix 25.",
                "Abans d'imprimir-ho tot, imprimeixi el primer full al 100 %, retalli una butlleta i comprovi si la mida li agrada i si el text petit es llegeix. És el moment de tornar a l'editor, no després de retallar les 40.",
            ]},
            {"titulo": "Què escriure en una butlleta", "paragrafos": [
                "L'editor no l'obliga a res, així que convé tenir una llista a mà abans de dissenyar. A la part que s'enddu qui compra, posi qui organitza, el títol de la rifa, el preu, els premis, la data, l'hora i el lloc del sorteig, i el número. Si la llicència té un número, escriviu-lo també; pregunti a l'autoritat local què ha de dur la butlleta.",
                "Al matriu, l'essencial són el número i un espai en blanc per escriure a mà el nom i el contacte de qui compra. Dibuixi dues línies llargues per a això. Deixi un marge entre els textos i la vora, perquè un retall una mica torçat no s'emporti lletres.",
            ]},
            {"titulo": "Guardar el disseny per més tard", "paragrafos": [
                "Quan el servei ho permet, el botó {t:web_editor_partilhar} copia un enllaç al disseny. Es guarda 90 dies, sense les imatges, i qui tingui l'enllaç pot obrir-lo, així que no hi escrigui dades personals. És una bona manera de demanar a un company que revisi els textos.",
                "Si la tirada és gran, llegeixi també la {graficas:guia d'impressió en impremta}: alguns controls de marges i de tall poden estalviar una reimpressió.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Plantilles de rifa preparades, per a qui no fa servir Canva",
        "resumo": "Hi ha {desenhos} dissenys de rifa amb matriu al mateix generador. Triï'n un, escrigui títol, premis i data, i surti amb el PDF numerat per imprimir.",
        "seccoes": [
            {"titulo": "Un disseny fet, sense exportar res", "paragrafos": [
                "Fer una butlleta de zero costa temps, i encertar la matriu encara més. Per això el generador inclou {desenhos} dissenys originals, ja amb matriu i amb el número al seu lloc. No cal Canva, ni exportar PDF, ni el fitxer de les xifres: la galeria s'ocupa de tot.",
                "Hi ha dissenys per a Nadal, Pasqua, carnaval, la castanyada, la verema i les festes d'estiu, d'altres per a escoles, bombers i futbol, i alguns més neutres, com Gala o Minimalista. Els pot veure tots a la pàgina de les {modelos:plantilles de rifa}.",
            ]},
            {"titulo": "Obrir la galeria i triar", "paragrafos": [
                "A la pàgina {criar:per crear les rifes}, premi {t:web_galeria}. Recorri els dissenys i triï el que encaixi amb l'ocasió. Pensi també en la impressora: els fons clars gasten menys tinta, i en blanc i negre un disseny amb molt contrast aguanta millor.",
            ]},
            {"titulo": "Omplir les seves dades", "paragrafos": ["Cada disseny només demana poques coses:"], "lista": [
                "{t:web_galeria_titulo}: per exemple, «Rifa de Nadal».",
                "{t:web_galeria_organizacao}: l'associació, la classe o la parròquia.",
                "{t:web_galeria_premios}: de 3 a 10 caselles, segons el que triï a {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: triada al calendari o escrita a mà.",
                "El preu de la butlleta i el número de la llicència, si els vol impresos.",
            ]},
            {"titulo": "Data, premis i lletres", "paragrafos": [
                "La data pot sortir en el format de la seva llengua, amb un text davant, com «Sorteig el». Tots els premis tenen la mateixa mida de lletra, que es fa més petita quan n'hi ha molts o són llargs, així que escrigui curt: «Cistella de Nadal» es llegeix millor que una frase. Els textos poden anar en alfabet llatí, grec o ciríl·lic, i també en xinès, japonès o coreà. En hindi, àrab o hebreu surt un avís, perquè els dissenys no tenen aquestes lletres.",
                "El número de la llicència és opcional i surt en lletra petita. El web no el comprova: pregunti a l'autoritat local què ha de dur la butlleta.",
            ]},
            {"titulo": "Quantes butlletes per full", "paragrafos": [
                "A {t:web_galeria_tamanho} hi ha tres opcions. Amb 5 per full A4, cada butlleta fa uns 189 per 54 mm, còmode per escriure-hi el nom i el telèfon. Amb 8 fan uns 98 per 70 mm i amb 10 uns 98 per 56 mm, cosa que estalvia paper.",
                "Fent comptes per a 500 butlletes: a 5 per full són 100 fulls, a 8 són 63 i a 10 són 50. En una rifa petita la diferència és poca; en una de gran, val la pena pensar-hi.",
                "Un detall si tria 8 per full. El màxim de números per fitxer ha de ser múltiple de 8, i el valor habitual, 300, no ho és. El web ho avisa i suggereix 296.",
            ]},
            {"titulo": "Del disseny al PDF", "paragrafos": [
                "Miri la vista prèvia i, quan estigui bé, premi {t:web_galeria_usar}. El disseny queda com a butlleta, exactament igual que si hagués carregat un PDF seu. A partir d'aquí tria {t:de} i {t:ate}, un prefix si ven per talonaris, {t:web_marcas} si retalla, el nom dels fitxers i {t:gerar}.",
                "Si deixa els camps de text buits, el web pregunta si vol fer servir el text d'exemple. Llegeixi bé aquesta pregunta: ningú vol imprimir 500 butlletes amb premis inventats.",
                "En imprimir, triï «Mida real» o 100 %. Per a butlletes que aniran a la butxaca, un paper de 160 g/m² aguanta millor que el paper normal; comprovi què accepta la seva impressora.",
            ]},
            {"titulo": "Un exemple de principi a fi", "paragrafos": [
                "El comitè d'una festa de barri vol vendre 400 butlletes a 1 euro, amb una cistella, un pernil i una ampolla de vi com a premis. Obre la galeria, tria Arraial, escriu el títol i el nom del comitè, els tres premis, la data de l'últim dia de la festa i el preu. Es queda amb 5 butlletes per full.",
                "Després d'usar el disseny, demana els números de l'1 al 400, activa les marques de tall i posa als fitxers el nom «Arraial». En surten 80 fulls en dos PDF, el primer amb 300 números i el segon amb 100, en un ZIP. Imprimeix, retalla un full cada vegada i reparteix a cada venedor un talonari de 20 butlletes, anotant al full de control qui té quin matriu.",
            ]},
            {"titulo": "Si amb la galeria no n'hi ha prou", "paragrafos": [
                "Els dissenys preparats permeten canviar el text, el color dels números i afegir-hi un logotip, però no moure les peces. Si ho necessita, faci servir l'{editor} per dissenyar el seu, o faci'l al programa que prefereixi i carregui el PDF.",
                "Quan les butlletes estiguin fetes, un {cartaz} amb els mateixos premis i la mateixa data ajudarà a vendre-les.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numerar milers de butlletes sense copiar pàgines",
        "resumo": "Com numerar 5000 butlletes o més: fitxers separats, comptes de fulls, sèries per als venedors, retall, control de vendes i impremta.",
        "seccoes": [
            {"titulo": "El problema de les rifes grans", "paragrafos": [
                "Amb cinquanta butlletes encara es poden escriure els números a mà. Amb 5000, duplicar pàgines en un programa de disseny i canviar número per número triga hores, i n'hi ha prou amb un descuit perquè hi hagi dues butlletes iguals. El dia del sorteig, dos propietaris per al mateix número és el pitjor que pot passar.",
                "El generador fa el contrari: dibuixa la butlleta una vegada i escriu cada número al seu lloc. Accepta fins a {max_numeros} números per petició.",
            ]},
            {"titulo": "Preparar la petició", "paragrafos": [
                "A la pàgina {criar:per crear les rifes}, carregui la plantilla en PDF i el fitxer de les xifres, o triï un disseny de la galeria. Després escrigui 1 a {t:de} i 5000 a {t:ate}. Comprovi {t:algarismos}: amb 4, el primer surt 0001 i l'últim 5000. Si vol cinc xifres a totes les butlletes, escrigui 5.",
                "Abans de generar, el resum sota els camps diu quants números, quants PDF i quants fulls sortiran. És el lloc per detectar un zero de més.",
            ]},
            {"titulo": "Quants fulls i quants fitxers", "paragrafos": [
                "El nombre de fulls depèn de quantes butlletes hi caben a cadascun. Per a 5000 butlletes:",
            ], "lista": [
                "5 per full: 1000 fulls.",
                "8 per full: 625 fulls.",
                "10 per full: 500 fulls.",
            ]},
            {"titulo": "Per què surten diversos PDF", "paragrafos": [
                "Per defecte està triat {t:modo_varios}, amb un màxim de 300 números per fitxer. Amb 5000 butlletes i 5 per full surten 17 fitxers: setze amb 300 números i l'últim amb els 200 finals, del 4801 al 5000. La numeració continua d'un fitxer a l'altre, i tot es descarrega en un ZIP.",
                "Els fitxers petits són útils: en lliura un a cada voluntari, repeteix només el que s'ha encallat a la impressora i obre'n cadascun sense esperar. Si la impremta prefereix un sol document, triï {t:modo_unico}. El màxim per fitxer ha de ser múltiple de les butlletes per full; si no ho és, el web ho diu i suggereix un valor.",
                "Quant al temps: en les nostres mesures, amb l'allotjament actual, 5000 números van estar a punt en uns deu segons. Pot trigar més, perquè el servidor fa una generació cada vegada i pot haver-hi algú davant.",
            ]},
            {"titulo": "Sèries per a diversos venedors", "paragrafos": [
                "A {t:web_prefixos}, escrigui per exemple A-, B-, C-. Cada sèrie repeteix l'interval i té els seus propis PDF: A-0001, B-0001, C-0001. Atenció als comptes: tres sèries de l'1 al 1000 són 3000 butlletes. El prefix accepta lletres, espai, punt, guionet i barra, fins a 6 caràcters, sense xifres.",
                "Si prefereix una numeració única, no faci servir prefix i reparteixi intervals: de l'1 al 100 per a una persona, del 101 al 200 per a una altra. Després és més fàcil sortejar.",
            ]},
            {"titulo": "Retallar sense barrejar", "paragrafos": [
                "Activi {t:web_marcas} si la plantilla és d'una sola butlleta: el generador separa les butlletes i dibuixa línies curtes als marges per a la guillotina. Necessita almenys 3 mm de marge.",
                "Els números segueixen l'ordre de lectura de cada full: el primer té del 0001 al 0005, el segon del 0006 al 0010. Si retalla un paquet sencer d'una vegada, cada pila tindrà números de cinc en cinc. Per tenir talonaris seguits, retalli un full cada vegada, o compti amb el temps d'ajuntar les piles en ordre.",
            ]},
            {"titulo": "Un full de prova estalvia una resma", "paragrafos": [
                "Abans d'imprimir centenars de fulls, imprimeixi el primer i l'últim. Mesuri una butlleta, retalli-la, llegeixi el número a la matriu i a la part principal i comprovi que la impressora no ha retallat res a prop de la vora. Confirmi també que l'últim fitxer acaba en el número que va demanar.",
                "Guardi el ZIP fins al sorteig. Si un paquet es mulla o es perd, torna a imprimir només el fitxer d'aquell interval, sense generar-ho tot de nou i sense crear números repetits.",
            ]},
            {"titulo": "Controlar i enviar a la impremta", "paragrafos": [
                "Descarregui la llista amb {t:web_exportar_csv} i la {t:web_folha_controlo}, que porta 36 butlletes per pàgina. Amb sèries i números saltats, totes dues segueixen la mateixa petició.",
                "Si és per a una impremta, el botó {t:web_ficha_descarregar} crea un resum de la comanda per omplir i enviar amb els PDF. La numeració ja hi és inclosa: avisi perquè no tornin a numerar. Demani una prova i confirmi que imprimeixen al 100 %.",
                "Qui generi molts conjunts des d'un programa propi pot fer servir l'{api:API pública}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Rifes amb el logotip i els colors del seu club",
        "resumo": "Posi el logotip a cada butlleta, canviï el color dels números i distingeixi les sèries pel color. Funciona amb plantilles de Canva, galeria o editor.",
        "seccoes": [
            {"titulo": "Per què val la pena", "paragrafos": [
                "En un poble petit poden circular tres rifes la mateixa setmana. Una butlleta amb l'escut del club i els colors de la casa es reconeix abans de llegir el número, i dona més confiança a qui compra.",
                "No cal refer el disseny per fer-ho. El generador posa el color i el logotip sobre la plantilla que ja té, sense moure la posició dels números. La plantilla pot venir de Canva, de la galeria o de l'{editor}.",
            ]},
            {"titulo": "El color dels números", "paragrafos": [
                "Al pas dels números hi ha el camp {t:web_cor_numeros}. Triï un color i tots els números sortiran en aquest color en lloc de l'original. Funciona amb qualsevol plantilla, també amb fulls ja muntats.",
                "Triï un color fosc. El groc o el taronja clar sobre fons blanc es llegeixen malament, sobretot de nit en una festa. Si el color del club és clar, faci-lo servir al disseny i deixi els números foscos.",
            ]},
            {"titulo": "El logotip", "paragrafos": [
                "El camp {t:web_logotipo} apareix quan la plantilla és d'una sola butlleta repetida al full. És el cas dels dissenys de la galeria, de l'editor i de molts models de Canva. Accepta PNG o JPG de fins a 2 MB, i el PNG manté la transparència, així que un escut sense fons queda millor.",
                "A {t:web_logo_posicao}, l'opció {t:web_precario_auto} busca un lloc on l'escut no tapi el número; si ho prefereix, triï un cantó. Ajusti la mida a {t:web_logo_tamanho}, entre el 10 % i el 40 % de l'alçada de la butlleta. El logotip surt a totes les butlletes, no només a la primera.",
                "Si el seu PDF ja té diverses butlletes per pàgina, el camp no apareix. En aquest cas, posi l'escut al disseny abans d'exportar, o exporti una sola butlleta i deixi que el generador munti el full.",
            ]},
            {"titulo": "Colors per sèrie", "paragrafos": [
                "Si ven talonaris diferents, escrigui els prefixos a {t:web_prefixos}, per exemple A- i B-, i activi {t:web_cor_serie}. Cada sèrie té el seu color al prefix i a les xifres. En aquest cas, el color de la sèrie guanya al color dels números.",
                "És útil per separar butlletes d'adults i de nens, dues seccions del club o dos sortejos el mateix dia. Qui és a la parada veu de seguida de quina sèrie és la matriu que té a la mà.",
            ]},
            {"titulo": "Veure-ho abans d'imprimir", "paragrafos": [
                "Premi {t:previa} després de cada canvi. Comprovi que l'escut no tapa el número, el preu ni la data. Si tapa un número, el web ho avisa; canviï de cantó o redueixi la mida. Una imatge petita estirada surt borrosa al paper, així que faci servir el fitxer original i no una captura d'una xarxa social.",
                "Si imprimeix en blanc i negre, imagini el resultat: dos colors diferents poden donar el mateix gris. En aquest cas, confiï en el prefix, no en el color, per distingir les sèries.",
            ]},
            {"titulo": "Tres exemples", "paragrafos": [
                "Un club de futbol amb samarreta blava fa servir un disseny clar de la galeria, números de blau marí i l'escut al cantó superior dret. Són 800 butlletes, 160 fulls a 5 per full, totes amb la mateixa cara.",
                "Una escola ven butlletes per a la festa i per al viatge de final de curs. Fa servir el mateix model, els prefixos F- i P-, un color per sèrie i el logotip de l'associació de pares. A la parada ningú no confon els talonaris, i els diners de cadascun es comptan per separat.",
                "Una parròquia ja té el disseny fet a Canva, amb la vidriera de l'església. No vol canviar res del disseny: només tria un vermell fosc per als números, igual que el del títol, i genera.",
            ]},
            {"titulo": "Què queda guardat", "paragrafos": [
                "El logotip serveix per generar i segueix les regles dels altres fitxers de la sessió: surt del servidor amb {t:limpar} o després de {min} minuts sense activitat. L'enllaç copiat porta el color triat, però mai el logotip.",
                "Hi ha, a més, una casella opcional, {t:web_assinatura}, desactivada per defecte. Si prefereix una butlleta amb només el nom del club, deixi-la així.",
                "Per anunciar la rifa amb la mateixa imatge, faci un {cartaz} i faci servir l'escut també allí, perquè la gent el reconegui de seguida. Després, {criar:generi les butlletes}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Quin preu posar a la rifa? Faci els comptes abans",
        "resumo": "Calculi ingressos, benefici i les butlletes necessàries per cobrir les despeses abans d'imprimir, amb exemples i un marge per a les que no es venguin.",
        "seccoes": [
            {"titulo": "La pregunta que se salta", "paragrafos": [
                "Es tria un premi, es diu «venem a 2 euros» i s'imprimeixen les butlletes. Només al final es descobreix que calia vendre'n gairebé totes per pagar el premi. La {calculadora} respon abans: quantes butlletes cal vendre per no perdre diners i quant queda si tot va bé.",
                "Tot es calcula al seu navegador. Cap d'aquests valors s'envia al servidor, i pot triar la moneda.",
            ]},
            {"titulo": "Què omplir", "paragrafos": [
                "Són cinc camps:",
            ], "lista": [
                "{t:web_calc_custo_premios}: el que pagarà pels premis. Els premis donats compten com a zero.",
                "{t:web_calc_outros_custos}: impressió, paper, llicència, lloguer de la parada.",
                "{t:web_calc_preco_bilhete}: el preu que pensa demanar.",
                "{t:web_calc_n_bilhetes}: quantes posarà a la venda.",
                "{t:web_calc_percentagem}: quina part creu que vendrà.",
            ]},
            {"titulo": "Un exemple amb comptes", "paragrafos": [
                "Una associació gasta 250 euros en premis i 50 euros en impressió i llicència. Pensa en 500 butlletes a 2 euros. Les despeses són de 300 euros. Venent-ho tot, l'ingrés és de 1000 euros i el benefici de 700. Per cobrir les despeses n'hi ha prou amb 150 butlletes.",
                "Ara la versió prudent. Si ven el 70 %, són 350 butlletes, 700 euros d'ingrés i 400 de benefici. És aquesta xifra la que convé fer servir quan es prometi alguna cosa, com equipament nou o el viatge. La resta és un extra.",
            ]},
            {"titulo": "Quan els comptes no quadren", "paragrafos": [
                "Una altra idea: premis de 600 euros, 50 d'altres despeses i 500 butlletes a 1 euro. Venent-ho tot entren 500 euros i en surten 650. La calculadora avisa que hi ha pèrdua, en lloc de deixar passar desapercebut un número negatiu. Per cobrir les despeses caldrien 650 butlletes, més de les que hi ha.",
                "Hi ha tres sortides: pujar el preu a 2 euros (n'hi ha prou amb 325 butlletes), baixar el cost dels premis o demanar als comerços de la contrada que els regalin. Provi cadascuna; els resultats canvien mentre escriu.",
            ]},
            {"titulo": "Triar el preu", "paragrafos": [
                "El preu adequat és el que la gent paga sense pensar-s'hi gaire en aquell lloc. Un euro es ven de pressa, però exigeix molta gent. Cinc euros demanen un premi que es vegi. Pensi també en el canvi: els preus rodons eviten embolics a la parada.",
                "Quant al nombre de butlletes, compti venedors i temps. Deu persones que venguin 40 butlletes cadascuna són 400, no 2000. Imprimir de més costa paper i deixa més números sense propietari al sorteig.",
            ]},
            {"titulo": "Les despeses que s'obliden", "paragrafos": [
                "Els comptes gairebé sempre fallen per baix. A més dels premis, pensi en el paper i la tinta o la factura de la impremta, en la llicència o comunicació, quan sigui obligatòria, i en qualsevol comissió de pagament que faci servir. Sumi-ho tot a {t:web_calc_outros_custos}.",
                "Un premi donat no costa diners, però convé acordar qui el lliura i fins a quan. Si la donació falla, és l'associació la que l'ha de comprar, així que faci un segon càlcul amb aquest valor inclòs.",
                "Compari també escenaris abans de decidir. Amb els 300 euros de despeses de l'exemple, 500 butlletes a 1 euro venudes al 70 % deixen 50 euros. A 2 euros, amb el mateix percentatge, en deixen 400. Si creu que a 2 euros només ven la meitat, en queden 200, igualment quatre vegades més.",
            ]},
            {"titulo": "Després de vendre: revisar els diners", "paragrafos": [
                "A la mateixa pàgina, la secció {t:web_reconciliar_titulo} compara els diners entregats amb els esperats. Escrigui el preu, quantes butlletes ha venut la persona i quant ha entregat. Si n'ha venut 40 a 2 euros, s'esperen 80; si n'ha entregat 76, en falten 4.",
                "Fer-ho venedor per venedor, en el moment de l'entrega, evita buscar la diferència al final, quan ningú ja se'n recorda.",
            ]},
            {"titulo": "De la calculadora a les butlletes", "paragrafos": [
                "Quan els números tinguin sentit, el botó de crear butlletes el porta al {criar:generador} amb l'interval ja preparat. Allà, si omple {t:web_preco_cada}, torna a veure el que rendeix la rifa.",
                "La calculadora no inclou impostos ni coneix les normes de la seva localitat. Si la rifa és gran, parli amb qui porta els comptes de l'associació i confirmi la llicència.",
                "Guardi les xifres que ha fet servir juntament amb l'acta o els comptes. L'any següent sabrà quant ha gastat, quantes butlletes ha posat a la venda i quantes n'ha venut de debò, i el percentatge deixarà de ser una suposició. Si el primer any n'ha venut 310 de 500, comenci el segon amb un 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Codi QR de verificació a cada butlleta de rifa",
        "resumo": "Què confirma el QR del generador quan es llegeix, què no confirma, com activar-lo i què fer per evitar discussions a la porta i al sorteig.",
        "seccoes": [
            {"titulo": "Què és", "paragrafos": [
                "El generador pot posar un codi QR en un cantó de cada butlleta. Cada codi és diferent i va signat: uneix la rifa, la sèrie i el número. Qui el llegeixi amb la càmera del telèfon obre una pàgina senzilla que mostra a quina rifa i a quin número correspon, i si el codi és vàlid.",
                "Si algú inventa un número o altera el contingut del codi, la signatura no coincideix i la pàgina diu que el codi no és vàlid o que s'ha alterat. No cal cap aplicació ni equip especial.",
            ]},
            {"titulo": "Què no confirma", "paragrafos": [
                "Convé ser clar amb tothom. La pàgina no diu que la butlleta estigui pagada ni que hagi guanyat: això continua sent cosa de qui organitza. Una butlleta copiada o refeta per una altra persona mostra el mateix codi, així que el QR no serveix per decidir sol qui té raó.",
                "En cas de dubte, el que resol és la matriu i la llista de vendes: qui es va quedar amb aquell número, quan va pagar i a qui. El QR ajuda a confirmar les dades de la butlleta, però no substitueix aquest registre.",
            ]},
            {"titulo": "Com activar-lo", "paragrafos": [
                "Al {criar:generador de rifes}, triï la plantilla i els números com de costum. Si la plantilla és d'una sola butlleta repetida al full, apareix la casella {t:web_qr} entre les opcions. Activi-la. A {t:web_qr_posicao}, l'opció {t:web_precario_auto} evita els números; també pot triar un cantó i canviar {t:web_qr_tamanho}. Miri sempre la vista prèvia, perquè el codi no tapi res d'important.",
                "Té un límit propi: fins a {max_qr} números per petició amb QR, menys que els {max_numeros} sense. Si la casella no apareix, o la plantilla ja té diverses butlletes per pàgina, o l'opció no està activa al servei.",
            ]},
            {"titulo": "L'identificador de la rifa", "paragrafos": [
                "En activar el QR, el camp {t:web_qr_id} s'omple amb vuit caràcters. Apareix a la pàgina que obre el codi i distingeix la seva rifa d'altres amb el mateix nom: n'hi ha moltes de «Rifes de Nadal».",
                "Publiqui'l al cartell o a les xarxes de l'associació, perquè qui compra pugui comparar. Si coincideix, només demostra que la rifa és la mateixa, no que la butlleta sigui autèntica. Guardi'l també per a vostè: per reimprimir la mateixa rifa ha de fer servir el mateix identificador.",
            ]},
            {"titulo": "Provar abans d'imprimir-ho tot", "paragrafos": [
                "Imprimeixi un full al 100 % i llegeixi dos o tres codis amb telèfons diferents. Si costa de llegir-los, augmenti la mida del QR o canviï'l a una zona de fons clar. El paper brillant i la poca llum dificulten la lectura.",
                "Comprovi que el número de la pàgina és el mateix que està imprès a la butlleta. És una prova d'un minut i detecta, per exemple, un full antic barrejat amb els nous.",
            ]},
            {"titulo": "Com fer-lo servir el dia", "paragrafos": [
                "En una porta amb molta gent, llegeixi el codi de les butlletes que generin dubtes, no de totes. Compari tres coses: el nom de la rifa, l'identificador i el número. Després busqui el número al seu full de control.",
                "Quan lliuri un premi, demani la butlleta, comprovi la matriu corresponent i només després el QR. Per al sorteig en si, hi ha la {sorteio:pàgina del sorteig}. Si apareixen dues butlletes amb el mateix número, decideixi pel registre de vendes, no per qui ensenya primer el codi.",
            ]},
            {"titulo": "Reimprimir sense confusions", "paragrafos": [
                "De vegades falta un paquet, o la impressora espatlla un full. Generi de nou només l'interval que falta, amb el mateix nom de fitxers, els mateixos prefixos i el mateix identificador. Així la pàgina a la qual porta el codi continuarà dient el mateix que la de les butlletes ja repartides.",
                "Destrueixi els fulls espatllats. Dues butlletes iguals soltes són la discussió que es volia evitar, amb o sense QR.",
            ]},
            {"titulo": "Necessita de debò el QR?", "paragrafos": [
                "Per a una rifa de classe amb 100 butlletes venudes a companys i familiars, amb la matriu n'hi ha prou i en sobra. El QR té més sentit quan les butlletes passen per moltes mans, es venen a desconeguts o tenen un premi de valor, i quan hi ha algú que les confirmi a la porta.",
                "Si el fa servir, expliqui als venedors què fa i què no fa. Una frase n'hi ha prou: confirma les dades de la butlleta, no el pagament. Així ningú no promet al comprador més que això.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Sorteig de rifa que qualsevol pot comprovar",
        "resumo": "Com sortejar els números d'una rifa de manera repetible: codi públic de drand, números sense vendre, diversos premis i l'enllaç per comprovar-ho.",
        "seccoes": [
            {"titulo": "Per què hi ha desconfiances", "paragrafos": [
                "Algú treu un paper d'una bossa, guanya el cosí del tresorer, i hi ha qui no s'ho creu. Fins i tot quan tot ha estat honrat, qui no hi era no té manera de saber-ho. La solució no és demanar confiança: és fer un sorteig que es pugui repetir.",
                "La pàgina del {sorteio} funciona així. El resultat depèn només de quatre coses: l'interval de números, els números deixats fora, quants se n'han de sortejar i un codi públic del sorteig. Amb les mateixes dades surten sempre els mateixos números, en qualsevol mòbil. El càlcul es fa al navegador.",
            ]},
            {"titulo": "El codi públic del sorteig", "paragrafos": [
                "Qui pogués triar el codi al seu gust podria provar-ne diversos fins que sortís el que volgués. Per això el codi només s'ha de conèixer després de tancar les vendes, i ningú no ha de poder controlar-lo.",
                "El nostre suggeriment és drand, una font pública de números a l'atzar que publica un valor nou a intervals regulars. El botó {t:web_sorteio_drand} escriu alguna cosa que comença per «drand:», amb el número de la ronda i el seu valor. Fer servir el botó connecta el seu navegador amb un servei extern, que rep la seva adreça IP.",
                "El que importa és anunciar-ho abans: «el sorteig fa servir drand dissabte a les 21 h, després de tancar les vendes». Si escriu un codi a mà, ha de ser una cosa que ningú controli.",
            ]},
            {"titulo": "Pas a pas", "paragrafos": ["A l'exemple, s'han venut els números de l'1 al 500, menys alguns, i hi ha tres premis."], "lista": [
                "Escrigui 1 a {t:de} i 500 a {t:ate}.",
                "A {t:web_sorteio_quantos}, escrigui 3.",
                "A {t:web_saltar}, escrigui els que no s'han venut, per exemple 13, 100-110.",
                "Mostri aquesta llista als participants abans d'obtenir el codi.",
                "A l'hora anunciada, premi {t:web_sorteio_drand}.",
                "Premi {t:web_sorteio_sortear} i llegeixi els números en l'ordre en què surten.",
            ]},
            {"titulo": "Un premi cada vegada", "paragrafos": [
                "Si vol crear suspens i sortejar cada premi en un moment diferent, activi {t:web_sorteio_premios}. Cada premi té el seu codi i es comprova per separat. El botó {t:web_sorteio_ler_voz} llegeix el número en veu alta, cosa que ajuda en una sala amb soroll.",
                "Si la rifa té sèries, com A- i B-, acordin abans si hi ha un sorteig per sèrie. La pàgina sorteja números, no lletres.",
            ]},
            {"titulo": "Un exemple d'anunci", "paragrafos": [
                "Posi al cartell i a les xarxes una frase com aquesta: «Vendes fins dissabte a les 20 h. Sorteig a les 21 h, a la seu, amb el codi de drand obtingut en aquell moment. Els números sense vendre queden fora i la llista es publica abans.» Tot queda acordat abans que hi hagi un guanyador, i això és el que dona força al resultat.",
            ]},
            {"titulo": "El que aquest sorteig no fa", "paragrafos": [
                "Una pàgina que sorteja números no dona validesa legal a una rifa ni substitueix una llicència. La llicència la concedeix l'autoritat local, que pot exigir una altra forma de sortejar o la presència de testimonis. Acordi el mètode amb ella abans de vendre.",
                "Tampoc no sap qui ha comprat què. Entren números, surten números. La llista de qui ha pagat continua sent seva, al full de control o al CSV. Abans de lliurar un premi, comprovi la matriu amb el número.",
            ]},
            {"titulo": "Compartir i comprovar", "paragrafos": [
                "Després de sortejar, copiï o comparteixi l'enllaç amb {t:web_sorteio_partilhar}. Qui l'obri veu les mateixes dades i el mateix resultat, encara que no hagi estat a la sala. Publiqui també l'interval, la llista dels números deixats fora i el codi.",
                "Qui vulgui anar més enllà pot confirmar a drand el valor d'aquella ronda i repetir el càlcul amb el mètode descrit a la mateixa pàgina, sense dependre d'aquest web.",
                "Per a la cerimònia, també pot descarregar una {t:web_cartao_titulo}, amb el premi i el número sortejat, per mostrar-la a l'escenari.",
            ]},
            {"titulo": "Què dir a la sala", "paragrafos": [
                "Expliqui el sorteig en tres frases abans de prémer el botó: aquests són els números venuts, el codi arriba d'una font que cap de l'organització controla, i qualsevol persona pot repetir el sorteig a casa amb l'enllaç. Després projecti la pantalla o ensenyi el mòbil a qui té a prop.",
                "No repeteixi el sorteig perquè el guanyador no sigui present. El que ha sortit és el que val. Escrigui a les bases, abans de vendre, què passa amb un premi que ningú no recull i fins a quan es pot recollir. Encara no té butlletes? {criar:Creeu-les aquí}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Generador de rifes sense compte: què es guarda",
        "resumo": "Sense registre ni contrasenya. Sàpiga què passa amb la plantilla, els PDF i el que queda al navegador, i com esborrar-ho tot en acabar.",
        "seccoes": [
            {"titulo": "Sense registre", "paragrafos": [
                "Per fer rifes no hauria de caler donar un correu electrònic. Al generador no hi ha comptes ni contrasenyes: obre la pàgina, puja els fitxers, tria els números i descarrega. Una escola, una associació o una impremta l'usen de la mateixa manera.",
                "Sense compte hi ha una conseqüència que convé saber: el web no té cap arxiu seu. El PDF que ha descarregat és la seva còpia. Guardi'l.",
            ]},
            {"titulo": "Què passa amb els seus fitxers", "paragrafos": [
                "La plantilla i les xifres van a una sessió temporal al servidor, perquè és allà on es generen els PDF. S'esborren després de {min} minuts sense activitat, o en quant premi {t:limpar}. El web avisa quan la sessió està a punt de caducar i li deixa continuar.",
                "Si tanca la pàgina sense voler i torna poc després al mateix navegador, la sessió pot recuperar-se. Passat el termini, torni a pujar els fitxers.",
            ]},
            {"titulo": "Netejar-ho tot", "paragrafos": [
                "El botó {t:limpar} esborra la plantilla, les xifres i els fitxers generats, i restableix els camps. També esborra la còpia de les xifres guardada al navegador. Faci-lo servir quan treballi en un ordinador compartit, com el de la junta, la biblioteca o l'escola.",
                "Descarregui primer els PDF. Després de netejar, no hi ha manera de recuperar-los.",
            ]},
            {"titulo": "Què queda al seu navegador", "paragrafos": [
                "Per no repetir la feina, el navegador recorda la llengua, el tema, els últims valors del formulari i pot guardar el fitxer de les xifres. Res d'això no va a un compte.",
                "Si premi {t:web_guardados_guardar}, la plantilla, les xifres i les opcions queden amb un nom a la secció {t:web_guardados_titulo}, només en aquell navegador. Per passar-ho a un altre aparell pot demanar un codi: només viatgen el nom i les opcions, mai els fitxers, i el codi dura 90 dies.",
                "Hi ha dos enllaços que també guarden alguna cosa. {t:web_copiar_ligacao} posa els números i les opcions a la mateixa adreça. Compartir un disseny de l'{editor}, quan està disponible, el guarda 90 dies sense les imatges.",
            ]},
            {"titulo": "Què compta el web", "paragrafos": [
                "Per saber si el servei s'utilitza, es registren comptadors: visites, generacions, descàrregues, la llengua, el tema, el tipus de pantalla i el codi del país. La política diu que no es guarden adreces IP, noms de fitxers ni el seu contingut. L'adreça IP s'utilitza a la memòria, per un instant, per limitar peticions i frenar abusos, i el proveïdor d'allotjament pot registrar-la als seus registres tècnics.",
                "La {privacidade:política de privacitat} és el text que val. Llegeixi-la, sobretot si representa una escola o una entitat amb normes pròpies sobre dades.",
                "Als articles del blog, la imatge del vídeo ve d'aquest web. El reproductor de YouTube només s'obre després de fer-hi clic, i a partir d'aquí el seu navegador parla amb YouTube.",
            ]},
            {"titulo": "Treballar entre diverses persones", "paragrafos": [
                "Sense comptes, compartir es fa amb fitxers. Qui prepara la rifa envia el PDF a qui imprimeix, i la llista CSV a qui registra les vendes. Perquè una altra persona repeteixi la feina, ajunti la plantilla, el fitxer de les xifres i l'enllaç copiat, que porta els números i les opcions.",
                "Cada pestanya del navegador té la seva pròpia sessió, així que pot preparar dues rifes diferents una al costat de l'altra sense que una substitueixi l'altra.",
            ]},
            {"titulo": "Els límits", "paragrafos": [
                "Gratuït i sense compte no vol dir sense límits. Cada fitxer pot tenir fins a {upload_mb} MB, cada petició fins a {max_numeros} números, hi ha un màxim de peticions per minut i el servidor fa una generació cada vegada. Per a l'ús normal d'una rifa gairebé no se n'adona.",
                "Si li preocupen les dades dels compradors, tingui en compte que el generador no les demana. La llista de noms i contactes és seva: queda al CSV o al paper. Tracti-la amb cura, reculli només el que necessita i destrueixi-la quan ja no faci falta.",
                "Quan estigui a punt, {criar:comenci per aquí}. Si li queden dubtes, hi ha les {faq:preguntes freqüents}.",
            ]},
            {"titulo": "Una rutina per a un ordinador de tots", "paragrafos": [
                "A la seu d'una associació, el mateix ordinador serveix diverses persones. Una rutina curta evita que la feina d'una aparegui a la de la següent:",
            ], "lista": [
                "Generi els PDF i descarregui el ZIP.",
                "Copiï els fitxers en una memòria USB o envïi'ls a qui els hagi d'imprimir.",
                "Premi {t:limpar}.",
                "Esborri el ZIP de la carpeta de descàrregues, que és de l'ordinador i no del web.",
            ]},
        ],
    },
}
