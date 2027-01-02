# Changelog (resum en català)

Resum traduït de `../CHANGELOG.md`: les mateixes versions, seccions i punts, més curts. El text complet és en portuguès.

## 4.0.0 — 2026-12-19

- Ara podeu [fer el sorteig](/sorteio), compartir el resultat i descarregar la targeta del guanyador.
- Ara podeu [fer el cartell de la festa](/cartaz), en A4, A3 o A2.
- Ara podeu [planificar un calendari d'activitats](/calendario-de-atividades), a punt per imprimir.
- Ara podeu [desar la plantilla i les opcions amb un nom](/criar), a «Els meus guardats».
- Ara podeu [triar el disseny de la rifa en una galeria](/criar), sense obrir Canva.

### Novetats
- **[Guia «exemple resolt»](/exemplo-de-rifa-resolvido)**: nova pàgina amb un cas complet i inventat, de principi a fi — la rifa de Nadal d'una escola, amb l'objectiu, el preu, la tirada, les sèries per classe, les tres setmanes de venda i el sorteig, tot amb xifres concretes.
- **[Guia «rifa o una altra manera»](/rifa-ou-outra-forma-de-angariar-fundos)**: nova pàgina que compara una rifa amb la venda de pastissos, el micromecenatge i la quota extra — l'esforç, el rendiment i la rendició de comptes de cada mètode.
- **Enllaç de promoció a la pàgina de verificació del QR**: la pàgina que confirma el codi d'una butlleta ara també mostra un enllaç al lloc, convidant qui la veu a crear la seva pròpia rifa gratis.
- **Signatura opcional a la butlleta**: nova casella (desactivada per defecte) que mostra l'adreça del lloc en una línia petita al peu de cada butlleta, perquè qui la fotografiï o la guardi també trobi el generador.
- **Nova pàgina d’inici**: `/` ara explica el servei; el generador es mou a `/criar`, amb redireccions des dels enllaços antics.
- **Menú superior reorganitzat** per categories (Crear, Aprendre, Eines), ara a tota l’amplada de la capçalera.
- **Avís de cookies**: la llengua, el tema i el contrast ara es desen en cookies, amb un avís discret la primera vegada.
- **Calendari d’activitats**: nova eina per planificar diversos dies de la setmana, cadascun amb la seva configuració.
- **Etiquetes numerades amb plantilla pròpia**: mida i format a triar, numeració automàtica.
- **Blog**: pàgina a `/blog`, en 23 llengües, amb un article llarg per cadascun dels nou vídeos del canal. El vídeo només es connecta a YouTube després de fer clic a sobre.
- **Cartell de la festa**: nou generador en A4/A3/A2, amb el programa de la festa, imatge de fons pròpia i un codi QR (per exemple, per a la llista de preus).
- **Llegir el número sortejat en veu alta**: botó a la pàgina del Sorteig.
- **Targeta del guanyador**: PDF amb el premi, el número sortejat i el codi QR de verificació.
- **Full de comanda per a la impremta**: PDF d’una pàgina amb les especificacions del lot.
- **Missatge preparat per a WhatsApp** al comprador, amb el número de la rifa i l’hora del sorteig.
- **Reconciliació de vendes en efectiu** a la calculadora de rendibilitat.
- **Rifa amb diversos premis**, cadascun amb el seu propi codi públic verificable.
- **API: adhesió self-service** a claus amb una quota petita, sense contactar el propietari.
- **API: callback en acabar el lot**, en lloc de només consultar periòdicament.
- **API: finestra de peticions, clau d’idempotència, validació sense cost, vals i etiquetes per lot**.
- **Pàgina de divulgació de l'API** (`/api-publica`, enllaçada al peu), que explica per a què serveix i enllaça amb la documentació Swagger, on ja es pot demanar una clau.
- **Els meus desats**: un botó nou desa la plantilla, els dígits i totes les opcions amb un nom, per reutilitzar-los més tard — tot es queda al navegador. Només si demana un codi (vàlid 90 dies) per portar les opcions (no els fitxers) a un altre dispositiu, el servidor desa aquestes opcions i el nom.
- **Clau de l'API sense esperar ningú:** qui demana una clau rep un codi i la recull pel seu compte, una sola vegada, després de l'aprovació. Sense compte ni correu.
- **Guies amb autor i data:** cada guia diu qui l'ha escrita i quan s'ha actualitzat.
- **Tauler del propietari:** rifes generades per mida, robots comptats a part i avís quan les generacions fallen, fins i tot amb la base de dades caiguda.
- **Compartir el resultat del sorteig:** un botó envia els números i l'enllaç perquè qualsevol els pugui comprovar.
- **Full per a l'ajuntament:** la guia del sorteig descriu el mètode en un full, per imprimir i adjuntar a la sol·licitud d'autorització.
- **Quantes butlletes caben en un full A4:** la guia sobre la quantitat de butlletes té una taula amb diverses mides.
- **Canva i Word:** les preguntes freqüents expliquen com numerar butlletes fetes amb aquests programes.
- **Editor al mòbil:** una llista permet triar qualsevol element de la butlleta, sense haver d'encertar-lo amb el dit sobre el dibuix.
- **Butlletes més petites:** a la galeria trieu 5, 8 o 10 butlletes per full A4 i vegeu de seguida quants fulls gastareu.
- **Preu i autorització a la butlleta:** dos camps opcionals als dissenys de la galeria. El número de l'autorització surt en lletra petita.
- **Quant recaptareu:** escriviu el preu de cada butlleta i vegeu el compte, si les veneu totes.
- **Començar per un disseny:** a la pàgina d'inici, toqueu un disseny per obrir el generador amb aquest disseny ja triat.
- **Identificador de la rifa al QR:** distingeix la vostra rifa d'altres amb el mateix nom. Deseu-lo per reimprimir la mateixa rifa.
- **Citar un comentari:** en comentar, podeu autoritzar-nos a citar-lo. És opcional i ve desactivat.
- **Models de rifa per imprimir:** una pàgina nova amb els 25 dissenys per ocasió; cadascun obre el generador amb el disseny ja triat.
- **Graella de rifa de 100 números:** un full A4 amb 100 caselles, del 00 al 99 o de l'1 al 100, per escriure a mà el nom de qui es queda cada número. Al final, enllaça amb el sorteig.
- **Guia per a impremtes:** una pàgina per a qui imprimeix rifes per als seus clients, des de la comanda fins al lliurament, enllaçada des de la pàgina d’inici, de l’API i de la fitxa de comanda.
- **Numerar per pila:** talleu junts els fulls de cada PDF i cada munt de butlletes surt ja en ordre. Es tria a «Ordre dels números».
- **Full de lliurament de talonaris:** indiqueu quantes butlletes porta cada talonari i baixeu un PDF amb una fila per talonari i lloc per al venedor, la data, les venudes, les tornades i la rúbrica.
- **Sortejar només les butlletes venudes:** al [sorteig](/sorteio), obriu la llista de butlletes o enganxeu els números i només hi entren aquests. Els noms no surten del vostre dispositiu, i qui rep l'enllaç confirma quina llista hi va entrar.
- **Sorteig a pantalla completa:** per projectar a la festa. Al [sorteig](/sorteio), el títol, un compte enrere curt i el número guanyador amb lletres enormes, un premi cada vegada.
- **Numerar de 2 en 2 i sufix:** compteu de 2 en 2, de 5 en 5 o amb un altre interval, i afegiu un text després de les xifres (0001-A). És a «De quant en quant» i «Sufix».
- **[Acreditacions, diplomes i targetes de taula](/crachas-e-certificados):** enganxeu una llista de noms i baixeu un sol PDF A4; els noms llargs s'encongeixen i la llista no es desa.
- **Tauler de números lliures i ocupats:** al [tauler](/quadro-de-numeros), marqueu els que ja tenen amo, compartiu una imatge només amb números i, al final, sortegeu entre els ocupats. Els noms es queden al vostre dispositiu.
- **Text al revers de la butlleta:** escriviu les regles, la recollida de premis o els contactes a «Text del revers» i, després de cada full, el PDF porta el del revers, a punt per imprimir a doble cara.
- **Imatge del sorteig:** al [sorteig](/sorteio), feu una imatge quadrada o vertical del resultat per a les xarxes socials. Els sortejos que feu queden en una llista només en aquest dispositiu.
- **Comprovant del bitllet en imatge:** al missatge per al comprador, feu una imatge amb el nom de la rifa, el número i la data del sorteig, per compartir o baixar. Sense el nom del comprador ni el preu, i avisa que no substitueix el bitllet en paper.
- **Sortejar noms:** al [sorteig](/sorteio), enganxeu una llista de noms i feu girar la ruleta, o mireu com passen els noms si la llista és llarga. Podeu treure qui ja ha sortit, i els noms no surten del dispositiu si no ho demaneu.
- **[Cartrons de bingo i sorteig](/cartoes-de-bingo):** cartrons de 75 o 90 números, o amb paraules, tots diferents i en un sol PDF. El dia de la festa, traieu els números a pantalla completa, amb veu, i comproveu el cartró guanyador. Sense quantitats de diners.
- **Fulls precoupats:** trieu el format per les mides, imprimiu la pàgina de prova i corregiu la desviació de la impressora: cada butlleta cau a la seva targeta.
- **El sorteig al vostre web:** al [sorteig](/sorteio), «Posa'l al meu web» dona el codi HTML per mostrar el resultat, o un sorteig per omplir, a la pàgina de la vostra associació. No fa servir galetes ni desa res.
- **Codi de barres a la butlleta:** el número en Code 128, perquè un lector l'escrigui per vostè, als dissenys de la galeria i a les etiquetes numerades. No substitueix el QR de verificació.
- **Polseres numerades:** les etiquetes numerades tenen la mida «Polsera de paper» (19 × 256 mm, 10 per full A4), amb l'extrem de la cola en blanc i el número a la vista.
- **[Llistes d'organització](/folhas-de-organizacao):** ompliu a la pantalla o imprimiu en blanc les llistes d'assistència, de tasques i «qui porta què», en PDF A4.
- **Plànol de taules:** al [plànol de taules](/mapa-de-mesas), enganxeu els noms, repartiu-los per les taules i imprimiu el plànol i la llista. Avisa quan falten places, i els noms es queden al vostre dispositiu.
- **Equips, parelles i amic invisible:** al [sorteig](/sorteio), enganxeu els noms i formeu equips o parelles, o feu l’amic invisible amb regles sobre a qui no li pot tocar qui. Cadascú rep el seu enllaç i els noms no van al nostre servidor.
- **Invitació per al mòbil i agenda:** al [cartell de la festa](/cartaz), baixeu una imatge quadrada o vertical i un fitxer per a l'agenda de Google, Apple o Outlook.
- **Un nom a cada butlleta:** obriu un full de càlcul en CSV i trieu la columna i la posició: cada fila dona una butlleta. Els noms llargs s'encongeixen, s'avisa de les files de més o de menys i la llista no es desa.
- Al sorteig, ara podeu demanar exactament l’hora o la ronda de drand anunciada, i el resultat mostra la ronda i l’hora.

### Millorat
- **Tutorial i Ajuda unificats** en una sola secció.
- **Tauler d’administració**: la taula de registres diaris ara és paginada.
- **Correus de l’informe unificats**; més països i robots apareixen amb nom a les estadístiques.
- **Estimació de fulls de paper** al resum, abans de generar.
- **Avís de la llicència** al primer pas del generador.
- **API: capçaleres de límit de peticions** a totes les respostes.
- **Avís de sessió a punt de caducar**: al pas «Crear», un avís discret adverteix quan falten pocs minuts per caducar per inactivitat, amb un botó per continuar sense perdre la feina.
- **Pàgina d'inici més completa**: com funciona en tres passos, casos d’ús amb enllaç a les guies i un resum de les preguntes freqüents.
- **Pàgina d'inici amb imatges**: el full numerat, un retall de cada pas i dissenys de la galeria, en la llengua triada. Els textos són més curts.
- **Sense Microsoft Clarity**: el lloc deixa d'utilitzar aquesta eina d'anàlisi de visites, que desava galetes de tercers.
- **Codi públic del sorteig**: les guies, l'ajuda i les preguntes freqüents recomanen ara l'aleatorietat pública de drand en lloc de la loteria.
- **Pàgines més ràpides:** la capçalera es veu en menys d'un segon, fins i tot amb una xarxa lenta, i les pàgines ja no salten mentre carreguen.
- **Aplicació instal·lada:** s'obre directament al generador, en la llengua triada, i funciona sense xarxa just després de la primera visita.
- **Menú «Crear» a la vista en portàtils:** a la capçalera, la llengua passa a ser un globus amb el codi.
- **Calculadora:** els resultats destaquen, entén valors com «1.500» o «2 €» i avisa quan no entén el que s'ha escrit.
- **Cartell:** en A3 i A2 té la mateixa composició que en A4, amb lletra gran, i un títol llarg passa a dues línies.
- **Avís abans d'usar l'exemple:** la galeria i el cartell pregunten abans de continuar amb els textos d'exemple quan encara no s'ha escrit res.
- **API pública:** la quota del dia torna quan un lot falla, i la documentació permet carregar els fitxers i explica els errors.
- **Guies d'escoles i associacions:** indiquen el límit de 30.000 números, i la d'escoles comença amb un resum dels passos.
- **Un sorteig més fàcil d'entendre:** la «llavor» passa a dir-se «codi públic del sorteig», i obtenir-lo de drand és el primer pas.
- **Pregunta abans d'esborrar:** «Torna a començar» i «Neteja-ho tot» demanen confirmació quan hi ha feina per perdre.
- **Descàrregues:** els botons mostren que el fitxer s'està preparant i no el descarreguen repetit.
- **Compartir:** el botó de la capçalera envia la pàgina on sou, i els enllaços s'obren en la vostra llengua.
- **Guies enllaçades amb les eines:** els passos porten al sorteig, a l'editor, a la calculadora i a les altres pàgines.
- **Autorització a Portugal:** les preguntes freqüents diuen que es demana a l'ajuntament (câmara municipal), amb un enllaç a la norma.
- **Errors al costat del camp:** a «Crear», l'explicació apareix a sota del que cal corregir, i «Genera els PDF» sense nom porta directament al camp.
- **Resultat a la vista:** el progrés i els fitxers a punt queden just a sota de «Genera els PDF», i la pantalla us hi porta.
- **Imprimir a la mida correcta:** en baixar, us recordem que heu de triar «Mida real» o 100 %.
- **Fitxa de comanda per a la impremta:** diu que la numeració ja ve al PDF i té espai per al trepat i els talonaris.
- **Política de privadesa:** diu quant de temps es guarda cada cosa, què queda a les còpies de seguretat i quan el sorteig es connecta a un servei extern.
- **Errors al vostre navegador:** el lloc sap que una pàgina ha fallat només per tres codis, sense res que us identifiqui.
- **El sorteig explicat:** la pàgina diu com sortejar, per què es pot comprovar el resultat i com deixar fora les butlletes no venudes.
- **Eines connectades:** des de la llista de preus, el cartell, el calendari i la calculadora s'arriba al generador, i la calculadora hi porta la quantitat de butlletes.
- **Barra del navegador:** al mòbil, agafa el color del tema triat.
- **«Modelo» en lloc de «template»:** en la versió portuguesa, el fitxer del Canva té ara el mateix nom a totes les pàgines.
- **Missatges d'error:** diuen què cal fer després, amb els noms dels botons del Canva en la seva llengua.
- **Pàgina d'inici, «Quant a» i preguntes freqüents:** totes diuen 23 llengües i expliquen millor què passa amb la seva plantilla.
- **Full de control de vendes:** el nom de la rifa i les capçaleres es llegeixen en rus, grec, polonès, txec, xinès, japonès i coreà.
- **Calculadora:** per sobre del límit de números per petició, diu en quantes peticions cal dividir i prepara la primera.
- **Resultats de cerca:** les descripcions de les pàgines són més completes en diverses llengües.
- **Logotip i QR al lloc correcte:** amb la posició «Automàtic», es col·loquen en un espai lliure de la rifa. Si tapen un número, la previsualització avisa.
- **Preus tal com s’escriuen:** el preu de la butlleta i la calculadora reconeixen més monedes, com «kr. 5» o «50.000đ». Un preu mal escrit es rebutja en lloc d’endevinar-lo.
- **Vals per mida:** en una llista de preus amb dues mides, en surt un val per a cadascuna, amb el seu preu.
- **Sorteig i llicència:** la guia i les preguntes freqüents expliquen drand i recorden que, a Portugal, el mètode s’ha de pactar amb l’ajuntament abans de vendre.
- **Targeta del guanyador:** accepta l’identificador de la rifa, i les llegendes es llegeixen bé en totes les llengües.
- **Tauler del propietari:** els objectius que s’estan escrivint ja no es perden, i una caiguda curta de la base de dades ja no deixa forats a les estadístiques.
- **Crear rifes, més senzill:** es veu l’essencial; la resta és a «Més opcions» i «Llistes i compartició», que s’obren sols quan cal. Cada pas completat porta una marca, s’indica què falta per generar i, després de baixar, es proposen el full de control i el sorteig.
- **Menys soroll a dalt:** els comentaris i l’avís de problemes passen al menú, i el peu enllaça les llicències.
- La pàgina d’inici mostra en quatre targetes què es pot fer, els avantatges a part i una descripció de cada eina.
- Els títols i les descripcions als cercadors parlen primer del generador de rifes i menys de Canva.

### Corregit
- **Butlletes de la galeria en la llengua triada**: «Nº», «Nom:», «Tel.:» i el text d'exemple sortien sempre en portuguès. Les lletres «Đ», «Ď» i «ď» ja no surten com un quadrat. Les miniatures del selector de dissenys també canvien amb la llengua.
- **Un lloc web més segur**: nous límits per a fitxers i imatges enormes, PDF malmesos i excés de peticions. Les adreces IP ja no apareixen als registres del servidor, i la pàgina del QR avisa que una butlleta copiada mostra el mateix codi.
- **Dues rifes alhora:** cada pestanya té la seva pròpia feina i els dissenys ja no es barregen.
- **Recarregar la pàgina:** es mantenen el prefix, els números a saltar, el nom i totes les altres opcions.
- **La xarxa falla a mitges:** la generació avisa i es reprèn sola, i una fallada ja no deixa el lloc en blanc ni esborra el que s'havia escrit.
- **Missatges sense xarxa:** les eines diuen què ha fallat i les previsualitzacions tornen amb la connexió.
- **Avís de sessió caducada:** només apareix a qui ha perdut fitxers, mai a les pàgines que no generen res.
- **Butlletes de la galeria:** un títol llarg ja no queda sota el número, i tots els premis tenen la mateixa lletra, llegible fins i tot amb 10.
- **Cartell més llegible:** el nom de l'associació i les línies lliures es llegeixen bé en tots els dissenys, i sense títol es diu què falta.
- **Calendari d'activitats:** cada dia ocupa una línia alineada i les opcions usen el color del tema.
- **Lletra gran i mòbil:** tocar un camp a l'iPhone ja no amplia la pàgina, i amb la lletra al doble ja no cal arrossegar cap als costats.
- **Navegar amb el teclat:** el contorn es veu bé a la capçalera en tots els temes, i la capçalera ja no queda en dues línies.
- **Còpia de seguretat:** inclou els codis d'«Els meus guardats» i els dissenys compartits per enllaç.
- **Enllaç del sorteig:** porta sempre al resultat que hi havia a la pantalla, encara que després es canviïn els camps.
- **Fitxers de la sessió:** ja no desapareixen al cap de 30 minuts mentre s'està fent servir la pàgina.
- **Canviar de plantilla amb el servidor ocupat:** o canvia tot o es queda com estava; les dues ja no es barregen.
- **«Els meus guardats»:** desa sempre el que hi ha a la pantalla i recupera totes les opcions, inclosos el QR, la signatura i les marques de tall.
- **Llista de preus:** avisa al costat del camp quan un preu no és vàlid, i canviar d'ocasió ja no esborra els articles amb preu o foto.
- **Llista de preus o disseny compartit:** obrir l'enllaç ja no esborra el que estàveu preparant; podeu tornar al vostre.
- **Targeta del guanyador:** els premis i números llargs ja no surten tallats.
- **Lectors de pantalla i teclat:** els números sortejats s'anuncien, i la foto d'un article de la llista de preus s'afegeix sense ratolí.
- **Editor en altres llengües:** la plantilla inicial apareix en la llengua del lloc.
- **Exemple resolt:** la guia diu que el cas és inventat i els comptes quadren.
- **Pàgines de suport:** el registre de canvis plega les versions antigues, «Contacte» indica sempre una via que funciona, i «Pàgina no trobada» porta a l'inici i a les guies.
- **Número entre altres paraules:** si el número d'exemple és al mateix quadre de text que altres paraules, aquestes es queden al seu lloc i el número ja no surt a sobre.
- **Dígits amb un disseny ja fet:** qui fa servir la galeria ja no els veu com a obligatoris.
- **Textos amb «0001»:** la galeria explica què cal canviar quan un text es confon amb el número de la butlleta.
- **Fitxa de comanda per a la impremta:** ja no diu «només en negre» quan les rifes són en color, i es llegeix en rus, grec, xinès, japonès i coreà.
- **Còpies de seguretat:** en el canvi d'any també se substitueixen al cap de 8 setmanes.
- **Tutorial:** tots els temes queden a la pàgina, així que la cerca del navegador els troba.
- **Vídeos:** els que es veien en blanc abans de reproduir-se tenen ara una imatge de portada.
- **Singular i plural:** amb una sola rifa es llegeix «1 número» i «1 pàgina», i la mida dels fitxers fa servir la coma o el punt de la seva llengua.
- **Diners a la calculadora:** a Portugal s'escriu «1500,00 €», i el benefici mostra el percentatge que ha entrat als comptes.
- **Calendari d'activitats:** comença el dia d'avui allà on és, i «Afegeix un dia» ja no repeteix dies.
- **Títol del cartell:** es llegeix amb qualssevol colors que triï.
- **Enllaços i codis:** quan no es pot desar o obrir, el missatge ho diu així, i un enllaç que no és d'un disseny ja no dona un error inesperat a l'editor.
- **Sense JavaScript:** l'avís surt en la llengua de la pàgina, i també hi ha els enllaços a les Condicions, la Privadesa i el registre de canvis.
- **Política de privadesa:** diu que el nom donat a un desat també queda al servidor quan demana un codi.
- **Llicència al Brasil:** en portuguès del Brasil, les guies, les preguntes freqüents i l’avís del generador remeten al Ministério da Fazenda, i no a l’ajuntament.
- **Sessió caducada:** la pàgina avisa i retira la descàrrega que ja no funcionava.
- **Previsualització:** el títol mostra els números que hi ha al full, fins i tot amb salts i sèries, i amb el servidor ocupat torna a intentar-ho sola.
- **Moltes rifes per full:** amb més de 24, «Genera els PDF» demana sempre confirmació.
- **Plantilles girades o retallades:** els números surten drets, o la pàgina diu per què el PDF no serveix.
- **Sèries semblants:** «a-» i «A-» ja no esborren els fitxers l’una de l’altra, i un prefix amb barra ja funciona.
- **Nom de la rifa al QR:** les lletres amb accent es mantenen, sense l’accent, en lloc de desaparèixer.
- **Valors no vàlids:** alguns donaven un error inesperat; ara el missatge diu què cal corregir.
- **Editor de rifes:** el contorn segueix els textos girats, i «Duplica» respecta el límit d’imatges.
- **Cartell d’exemple:** respecta el format, els colors, el logotip i el fons que heu triat.
- **Llista de preus sense pèrdues:** el que escriviu mentre es prepara una fotografia es conserva, i el títol i els combos segueixen la llengua.
- **Sorteig amb diversos premis:** el codi de drand va al premi correcte, i un camp buit ja no compta com a zero.
- **Una sola butlleta:** es llegeix «1 butlleta» a l’import a recaptar, i els avisos ja no tenen paraules amb «(s)».
- **App de Windows (pròxima versió):** canviar el tema o la llengua ja no tanca la llista de preus, el cartell, el calendari ni l’editor, i sortir amb canvis sense desar pregunta abans. Els fitxers desats tornen a obrir-se iguals.
- **Política de privacitat:** explica què passa quan veieu un vídeo de YouTube al blog.
- **Sèries als dissenys fets:** el prefix («A-») cap dins del requadre del número i al taló, sense tapar el «Nº».
- **Avís de sessió:** «caducarà aviat» ja no apareix mentre escriviu al generador.
- **Imatges al cartell i a l’editor:** el missatge d’una imatge rebutjada diu el límit correcte, i l’editor no passa mai de 5 imatges.
- **Llista de preus a l’app de Windows (pròxima versió):** obrir un fitxer o triar una altra ocasió ja no esborra la feina sense preguntar.
- **Textos:** corregits el portuguès del Brasil, les etiquetes de recollida en rus, polonès i ucraïnès i el que diu el tutorial sobre el sagnat.
- **Accessibilitat i aspecte:** més contrast en alguns temes, opcions més fàcils de tocar al mòbil, millor ús amb lector de pantalla i teclat, i la pàgina ja no es desplaça de costat amb noms llargs als comentaris ni al Safari.
- **Generador i QR:** els missatges d’error indiquen el límit correcte, s’avisa quan el nom de la rifa perd lletres a la pàgina del QR, un codi alterat ja no sembla confirmat, la galeria diu quants PDF surten i la previsualització es refà en tornar a carregar un disseny.
- **Fitxers baixats:** el nom surt en la llengua del lloc.
- **Llista de preus, calendari i editor:** amb dues mides ja no se superposa res, les hores i etiquetes es llegeixen millor, en hindi les pàgines s’obren sense error, una activitat nova comença en un dia que compta, cada pestanya desa la seva llista, l’enllaç antic deixa de sortir després de canviar res i a l’editor es pot escriure l’amplada, l’alçada i la mida de la lletra.
- **Textos:** noms de botons corregits en ucraïnès, alemany i suec, portuguès del Brasil sense restes de Portugal, missatges en xinès sense «loteria», «1 article» en singular i guies amb prefixos que el generador accepta.
- Aplicació de Windows: a l’editor, una mida impossible es corregeix a l’instant en lloc de bloquejar el disseny; al calendari, una activitat nova comença el primer dia que compta i l’etiqueta «No compta» es llegeix sencera.
- En neerlandès, italià, romanès i català, el text ara s’adreça al lector sempre de la mateixa manera: a la interfície, als tutorials i a les pàgines d’ajuda.

## 3.104.0 — 2026-12-04

### Novetats
- **Glossari d’errors al tauler d’administració** (pestanya «Erros»): cada signatura del llibre d’errors té ara una explicació en llenguatge senzill del que sol significar i si el responsable la pot ignorar o ha de revisar el codi, al costat del tipus, la ruta, la classe i el lloc ja mostrats. Sense dades noves: només interpreta el que el tauler ja tenia.

## 3.103.0 — 2026-12-03

### Millorat
- **Més països i robots amb nom a les estadístiques:** l'informe diari i el panell d'administració mostren ara el nom de qualsevol país (abans només uns 20 en tenien) i, a les visites de robots, el nom dels coneguts (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot o «Altre robot»). El User-Agent en brut mai es desa: només aquest nom d'una llista tancada arriba a les estadístiques.

## 3.102.0 — 2026-12-03

### Novetats
- **Pàgina nova «Preguntes freqüents»** (`/perguntas-frequentes`, al menú «Ajuda»): 12 preguntes i respostes reals sobre el servei — si és gratuït, comptes, què passa amb els fitxers pujats, límits de números i mida, què demostra el codi QR de la butlleta, com és verificable el sorteig, el mòbil i la instal·lació com a aplicació, les llengües, l'aplicació de Windows i la llicència de la rifa. En les 23 llengües, amb dades estructurades `FAQPage`.

## 3.101.0 — 2026-12-03

### Novetats
- **Calculadora de rendibilitat de la rifa** (`/calculadora-de-rifa`): una eina de planificació, només al navegador, per calcular el guany abans de decidir el preu de la butlleta — escriviu el cost dels premis, altres costos, el preu de la butlleta i quantes espereu vendre, i veureu els ingressos, el guany i quantes butlletes heu de vendre només per cobrir els costos.

## 3.100.0 — 2026-12-03

### Novetats
- **Nou glossari de termes de la rifa** (`/glossario-de-rifas`): una pàgina de referència que explica en llenguatge senzill els termes del lloc i del generador — sèrie i prefix, taló, sagnat, full de control, sorteig verificable i la seva llavor, galeria de dissenys, plantilla, marques de tall, QR de verificació, número a ometre, full i butlleta, lot de l'API, preuari, val de fitxes, el fitxer de les xifres, etiquetes de recollida i l'editor de plantilles. Enllaçat des del menú «Ajuda» i l'índex «Com fer-ho».

## 3.98.0 — 2026-11-28

### Millores
- **Guia «Com fer una rifa per a l'associació» reescrita**: deixa de citar altres públics (clubs, bombers) a la seva pròpia introducció; ara parla de la junta que retre comptes a l'assemblea general, els estatuts, les quotes dels socis i el tresorer que comprova els comptes abans de l'assemblea.

## 3.97.0 — 2026-11-27

### Millores
- **Guies «Com fer una rifa per a l'escola» i «…per als bombers» reescrites**: deixen de compartir l'estructura i les frases de les altres guies per públic. La de l'escola parla ara de qui decideix (l'associació de pares o el consell escolar), del calendari escolar (reunió de pares, final de trimestre), i insisteix, en el mateix text i no només en un consell, a no escriure mai el nom d'un alumne ni altres dades personals a la butlleta. La dels bombers parla de la pròpia junta o comandància del cos, d'un motiu concret (un vehicle, mànegues, equip de protecció), de la venda de porta en porta d'uniforme i del QR de verificació per mantenir la confiança de qui compra any rere any.

## 3.96.0 — 2026-11-27

### Millorat
- **Les guies del club i de la festa del barri tenen ara contingut propi**: `/rifas-para-clubes` i `/rifas-para-festas` deixen de repetir gairebé el mateix text que les altres guies per públic; ara parlen de la realitat de cadascuna — la junta i els colors del club, els patrocinadors; el comitè de veïns (o només un grup de veïns, sense associació formal) i qui es responsabilitza dels diners fins al sorteig.

## 3.95.0 — 2026-11-27

### Corregit
- **Títol de la pàgina inicial després de carregar**: només mostrava «Gerador de Rifas» en lloc del títol complet que el servidor ja envia a qui no executa JavaScript; el React ara reposa el títol correcte.
- **Salt visual a la capçalera**: mesurar què cap al costat del nom de l'app podia, per un instant, fer que la capçalera passés a dues línies i empenyés la resta de la pàgina cap avall; es va trobar la causa real (no els anuncis) i es va corregir.

### Millorat
- **La pàgina inicial no perd l'explicació ni les guies després de muntar-se**: «Com funciona», el tutorial, el vídeo, «Sobre nosaltres» i les guies «Com fer-ho» també viuen ara al cos de la pàgina, no només al menú «Ajuda».
- **Les llengües es carreguen en paral·lel**: demanar els textos de la interfície ja no espera la llista de llengües només per decidir la llengua de la pàgina, cosa que avança el primer contingut en mòbils i connexions lentes.
- **Guia «Com fer una rifa per a la parròquia» amb veu més pròpia**: decisió amb el consell parroquial, el sorteig verificable com a resposta a la confiança de qui compra, i ja no esmenta una autoritat local concreta (varia segons la zona).

## 3.94.0 — 2026-11-26

### Corregit
- **Lletra petita a la galeria de dissenys, al mòbil**: dins el panell «Sense plantilla? Trieu-ne una de la galeria», la llista «Quants premis», el format de la data i el camp «text abans de la data» es mostraven a 14 px, com els tres camps ja corregits a la versió anterior. Ara tenen almenys 16 px.
- **El pas 2 només diu «(obligatori)» quan realment falta**: en triar un disseny de la galeria (que ja porta les xifres a punt), el títol del pas 2 deixa de dir «(obligatori)» mentre el camp estigui emplenat.

### Millores
- **La descripció de la pàgina d'inici ja no exigeix Canva**: la descripció que apareix als cercadors només parlava de la plantilla de Canva; ara diu també que es pot triar un disseny ja fet de la galeria, sense necessitar-lo.

## 3.93.0 — 2026-11-26

### Corregit
- **Lletra petita en tres camps al mòbil**: els camps del màxim per fitxer, la color dels números i el nom dels fitxers mostraven la lletra per sota de 16 px, el que fa que l'iOS Safari amplia en enfocar. Ara tenen la mateixa mida que els camps del costat.

### Millores
- **«Quant a» diu qui fa el Generador de Rifes**: quan el responsable del servei s'identifica (la mateixa configuració dels Termes i la Privacitat), la pàgina «Quant a» diu ara qui l'ha creat i el manté, i que l'app per a Windows va néixer primer.

## 3.92.0 — 2026-11-26

### Corregit
- **Text del pas 4 («Destinació») al lloc**: el tutorial i la pàgina d'inici deien «trieu la carpeta on es desaran els PDF», cert només a l'app Windows — al lloc, els fitxers es baixen automàticament pel navegador. El text del lloc ja no parla de cap carpeta.

## 3.91.0 — 2026-11-26

### Millores
- **La galeria de dissenys té ara el mateix pes visual que la pujada de la plantilla**: a la pàgina d'inici, triar un disseny ja fet (sense Canva) deixa de ser un enllaç secundari amagat sota la pujada del PDF — ara té una caixa igual de destacada.
- **Més enllaços entre pàgines**: les guies del sorteig i del preçari ara enllacen amb la seva pròpia eina (`/sorteio`, `/precario`) en lloc del generador de rifes, i la pàgina d'inici també enllaça ara amb l'índex de guies «Com fer-ho» (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Corregit
- **La pàgina en portuguès ja no canvia d'idioma sola**: visitar una adreça sense prefix (`/`, `/tutorial`, …) sense dir al navegador que l'idioma és el portuguès — el cas de molts cercadors i d'alguns navegadors — feia que el lloc canviés sol l'URL i tot el contingut a l'anglès. Sense prefix vol dir sempre portuguès, com estava previst; les 21 llengües amb prefix segueixen igual. El `robots.txt` deixa també de bloquejar del tot `/api/linguas`, `/api/textos`, `/api/guia(es)` i la documentació de l'API pública (`/api/v1/docs`), perquè els cercadors puguin renderitzar i indexar bé el lloc.

### Millores
- **Selector d'idioma més ràpid**: els noms natius dels idiomes al selector (com «Tiếng Việt» o «Čeština») ara fan servir la lletra del sistema en lloc de la de la marca, així la pàgina ja no ha de baixar glifs extra només per mostrar-los — cosa que endarreria el text principal i de vegades el movia.

## 3.89.0 — 2026-11-26

### Millores
- **Tres biblioteques més d'imatges de contorn al preçari: Tabler Icons, Lucide i Material Symbols** (sense exigir crèdit): més de 100 articles han guanyat alternatives d'aquestes biblioteques, triades una a una per representar de debò l'article (a diferència de les anteriors, no hi ha manera automàtica de trobar-les). A diferència de les imatges en color, aquestes es pinten del color del text del moment — del lloc, de l'app Windows o del paper triat al PDF — perquè mai quedin invisibles en un tema fosc o un paper fosc.

## 3.88.0 — 2026-11-21

### Millores
- **Dues biblioteques més d'imatges al preçari: Twemoji i OpenMoji**: s'afegeixen al Noto Emoji i al Fluent Emoji 3D, sense treure cap imatge que ja hi era — el selector ara agrupa les imatges per biblioteca, amb el nom de cada una. El Twemoji (CC BY 4.0) i l'OpenMoji (CC BY-SA 4.0) demanen crèdit als autors, que apareix a la Política de privacitat i, només quan s'usa de debò una d'aquestes imatges, al peu del PDF i de les etiquetes de recollida generats.

## 3.87.0 — 2026-11-21

### Millores
- **Més imatges a triar al preçari, del Fluent Emoji 3D de Microsoft (llicència MIT, sense exigir crèdit)**: els 93 articles del catàleg han guanyat, a més de les imatges Noto Emoji de sempre, una alternativa en estil 3D quan n'hi hagi per a aquest codi, sense treure cap de les que ja hi eren.

## 3.86.0 — 2026-11-21

### Millores
- **Espai entre les rifes i marques de tall entre cada una**: en activar les marques de tall, l'espai sobrant que abans només engrandia el marge passa a ser espai entre cada rifa, i les marques (abans només als marges del full) apareixen també entre cada rifa.

## 3.85.0 — 2026-11-21

### Corregit
- **Pàgina 404 de debò**: un enllaç erroni mostrava el generador amagat sota el 404. Ara apareix una pàgina real de «Pàgina no trobada», traduïda, amb l'enllaç per tornar.
- **Icona de reserva (favicon.ico)**: per a eines antigues que només miren aquesta ruta.

## 3.84.0 — 2026-11-21

### Novetats
- **Disseny «Aniversari» a la galeria i al preçari**: globus, banderetes i confeti en rosa, turquesa i groc — el 25è disseny que s'afegeix als existents, perquè la festa d'aniversari tingui el seu propi estil a les rifes, al preçari i als vals.

## 3.83.0 — 2026-11-21

### Millores
- **Més imatges a triar per article de la llista de preus**: cada article del catàleg pot tenir ara fins a 8 imatges (abans 5) — els 93 van guanyar almenys una alternativa nova, triada a joc (l'aigua una onada, el cafè un mate, el pastís confeti…).

## 3.82.0 — 2026-11-20

### Corregit
- **Marges desiguals en omplir el full amb menys rifes de les que hi cabien**: demanar menys rifes per full que el màxim les deixava enganxades a dalt a l'esquerra, amb tot l'espai lliure a baix a la dreta — el tall recte de la guillotina ja no les separava bé. Ara queden sempre centrades, amb el mateix marge als quatre costats.

## 3.81.0 — 2026-11-20

### Novetats
- **Etiquetes de recollida**: es paga en un lloc i es recull en un altre? A la pàgina de la llista de preus, cada article esdevé una etiqueta amb la imatge, el nom, el preu (si voleu) i la zona de recollida (la barra, la cuina…), amb les còpies que trieu, 24 per full A4 amb guies de tall i un color per zona. Un combo dona una etiqueta per article, cadascuna a la zona de la seva secció (web i app de Windows; amb tutorial i vídeos).

## 3.80.0 — 2026-11-20

### Novetats
- **Combos entre seccions a la llista de preus**: uniu de 2 a 4 articles del catàleg, fins i tot de seccions diferents (per exemple, un entrepà i una beguda), en un sol preu. El combo apareix en una secció nova, «Combos i menús», amb les imatges dels articles una al costat de l'altra, i pot tenir un nom propi (web i app de Windows).

## 3.79.0 — 2026-11-20

### Novetats
- **Colors i logotip a la llista de preus**: podeu canviar el color principal, el d'accent i el del paper del disseny (els preus s'ajusten sols per llegir-se sempre) i posar el logotip de la vostra associació (PNG o JPG) a la capçalera, a l'esquerra o a la dreta, o al peu (web i app de Windows). Els colors i el lloc es conserven al fitxer de la llista i a l'enllaç compartit; el logotip només serveix per dibuixar la previsualització i el PDF i mai es desa.

## 3.78.0 — 2026-11-20

### Novetats
- **Fins a 5 imatges a escollir per article**: a la llista de preus, premeu la imatge d'un article del catàleg i trieu la que més us agradi entre un màxim de 5 (l'aigua pot ser una gota, una aixeta, gel, un got…). L'elecció es veu al PDF i es conserva al fitxer de la llista i a l'enllaç compartit (web i app de Windows).

## 3.77.0 — 2026-11-20

### Millores
- **Llistes i files de la llista de preus més ordenades**: totes les llistes desplegables del web tenen ara l'aspecte dels altres camps, amb una fletxa que segueix el tema (clar i fosc). A la llista de preus, la × per treure un article i el botó de la foto ocupen molt menys espai, els preus ja no salten a una segona línia i, al mòbil, el nom queda a dalt i els camps a sota.

## 3.76.0 — 2026-11-20

### Novetats
- **Fotos pròpies a la llista de preus**: a cada article podeu prémer «Foto» i posar una imatge vostra (PNG o JPG) en lloc de la icona (fins a 20 per llista; web i app de Windows). La foto es redueix al vostre ordinador i només serveix per dibuixar la previsualització i el PDF: no es desa al servidor, ni al fitxer de la llista, ni a l'enllaç compartit.

## 3.75.0 — 2026-11-20

### Novetats
- **Compartir la llista de preus per enllaç** (al web, quan el servei té base de dades): «Compartir per enllaç» a la pàgina de la llista crea un enllaç que qualsevol persona pot obrir per veure i continuar la vostra llista (textos, articles, preus i disseny). Es desa 90 dies des de l'últim accés, sense res sobre qui la comparteix; la Política de privacitat s'ha actualitzat.

## 3.74.0 — 2026-11-20

### Novetats
- **Dues mides a la llista de preus**: activeu «Dues mides (dos preus per article)» (web i app de Windows) per escriure dos preus a cada article (per exemple petit i gran, o l'article i el menú). Les dues columnes surten alineades, amb els noms que trieu a sobre («Petit» i «Gran» per defecte), i es desen al fitxer de la llista.

## 3.73.0 — 2026-11-20

### Novetats
- **Targetes de taula**: al format de la llista de preus trieu «Targetes de taula (4 per full A4)» (web i app de Windows) i la llista surt en targetes A6, quatre en un full A4 amb guies de tall a ratlles, a punt per imprimir i retallar per a les taules (fins a 12 articles).

## 3.72.0 — 2026-11-20

### Novetats
- **Llista de preus «pissarra»**: un disseny nou a la llista «Ocasió i tema» (i a l'app de Windows): fons verd fosc de pissarra escolar, marc de fusta i text a la guix (blanc i groc), ideal per a la parada, la terrassa o l'aula.

## 3.71.0 — 2026-11-20

### Novetats
- **Vals de fitxes numerats** (a la llista de preus, amb una moneda inventada; i «Extras → Llista de preus… → Vals numerats…» a l'app de Windows): trieu quantes fitxes val cada val, el títol i una nota, vegeu el val amb el disseny de la llista i creeu-los. Continua al generador de rifes, que numera els vals amb sèries, QR de verificació i fulls a punt per imprimir.

## 3.70.0 — 2026-11-20

### Novetats
- **Generador de llistes de preus per a festes** (`/precario`, i «Extras → Llista de preus…» a l'app de Windows): trieu l'ocasió (se suggereix la de l'època) i els articles d'un catàleg amb imatges, escriviu els preus en la moneda del vostre país o en una d'inventada (fitxes…) i baixeu el PDF (o una imatge) a punt per imprimir, en A5, A4 o A3 i amb els 24 dissenys de la galeria. També hi ha una guia nova: «Com fer la llista de preus d'una festa».

## 3.69.0 — 2026-11-19

### Novetats
- **Portuguès del Brasil** (`/pt-br`): el lloc, les guies i les pàgines legals existeixen també en portuguès del Brasil, amb el seu vocabulari, una Política de privadesa adaptada a la LGPD brasilera i l'idioma triat tot sol quan el navegador és en pt-BR. El portuguès de Portugal continua igual, sense prefix a l'adreça.

## 3.68.0 — 2026-11-19

### Novetats
- **Tres guies noves, per tema** (no per públic): com numerar les butlletes d'una rifa, com fer un sorteig verificable (enllaça amb la pàgina «Sorteig») i quantes butlletes fer i a quin preu. Són a «Totes les guies» (`/como-fazer`), en 22 llengües.

## 3.67.0 — 2026-11-19

### Novetats
- **Índex de les guies «Com fer»** (`/como-fazer`): una pàgina amb totes les guies i un resum de cadascuna; cada guia acaba amb enllaços a les altres. També al menú «Ajuda» («Totes les guies»).
- Les guies i l'índex indiquen a Google el seu camí (Inici › Com fer › guia) perquè es pugui mostrar als resultats.

## 3.66.0 — 2026-11-19

### Novetats
- **Invitació a deixar un comentari:** després de descarregar les rifes, apareix (una sola vegada per dispositiu) un avís discret que convida a deixar un comentari, anònim si ho vols. Pots descartar-lo amb «Ara no».

## 3.65.0 — 2026-11-19

### Millores
- **Un lloc més lleuger i més segur:** qui només genera rifes descarrega un 24 % menys de codi (el tauler d'administració, l'editor de plantilles i el sorteig només es carreguen en obrir la pàgina). El lloc també envia ara capçaleres de seguretat i respon a verificadors d'enllaços i a previsualitzacions en compartir.

## 3.64.0 — 2026-11-19

### Novetats
- **Còpia de seguretat setmanal de les dades del tauler d'administració:** cada dilluns el servei desa, a l'emmagatzematge del mateix proveïdor que la base de dades, una còpia de l'historial, els objectius, el registre d'accions, els comentaris i els textos de SEO (últimes 8 setmanes), amb un script per restaurar-la.

## 3.63.0 — 2026-11-19

### Novetats
- **Rendiment real del lloc a les estadístiques:** el tauler d'administració mostra, per dia, quant triga a aparèixer la pàgina, quant es mou el contingut i quant triga a respondre a un clic, mesurat als navegadors dels visitants (mòbil i ordinador). Només tres números anònims per visita; s'ha actualitzat la Política de privadesa.

## 3.62.0 — 2026-11-19

### Novetats
- **Origen de les visites a les estadístiques:** el tauler d'administració mostra ara d'on vénen les visites, en categories generals (cerca, xarxes socials, correu, altres llocs o directes) i per campanya (utm_source), per mesurar una difusió. L'adreça de la pàgina d'origen i la IP no es desen mai; s'ha actualitzat la Política de privadesa.

## 3.61.0 — 2026-11-19

### Novetats
- **Registre d'accions al tauler d'administració:** qui ha fet què i quan al tauler es conserva 400 dies (entrades, comentaris esborrats o amagats, claus de l'API, textos de SEO, objectius), sense dades dels visitants ni contrasenyes.

## 3.60.0 — 2026-11-19

### Novetats
- **Objectius diaris al tauler d'administració:** el responsable fixa una fita per dia (sessions, generacions, números generats, descàrregues…) i veu si l'últim dia la va complir, la mitjana dels últims 7 dies i en quants es va assolir; l'informe diari per correu porta la mateixa secció.

## 3.59.0 — 2026-11-19

### Novetats
- **Comentaris amb estat al tauler d'administració:** el responsable pot marcar cada comentari com a llegit, preferit o amagat (un comentari amagat deixa d'aparèixer a la pàgina pública, però no es perd), filtrar per estat i veure quants en queden per llegir.

## 3.58.0 — 2026-11-19

### Novetats
- **Quotes de l'allotjament gratuït al tauler d'administració:** es veu quantes de les 750 hores mensuals de Render ha gastat el servei (amb la projecció fins a final de mes) i quant d'espai ocupa la base de dades al pla gratuït de Neon, amb avís a l'informe diari per correu abans que s'esgotin.

## 3.57.0 — 2026-11-19

### Novetats
- **Marques de versió als gràfics del tauler d'administració:** cada gràfic diari assenyala el dia en què va arribar una versió nova de l'aplicació (i l'informe diari diu quina), per relacionar una pujada d'errors o del temps de resposta amb l'actualització que la va causar.

## 3.56.0 — 2026-11-19

### Novetats
- **Resum setmanal i mensual per correu per al responsable del lloc:** els dilluns arriba el resum de la setmana i l'1 el del mes, amb els totals comparats amb el període anterior i una miniatura de cada dia. Llegeixen de l'historial permanent. Només recomptes.

## 3.55.0 — 2026-11-19

### Novetats
- **Alertes immediates per correu per al responsable del lloc:** si hi ha una ratxa d'errors del servidor, reinicis del motor, memòria prop del límit o la base de dades sense resposta, arriba un avís a l'instant (sense esperar l'informe diari i sense repetir-se durant 6 hores). Només recomptes.

## 3.54.0 — 2026-11-19

### Novetats
- **Historial permanent al tauler d'administració:** després de mitjanit es desa un resum de cada dia, de manera que l'evolució diària mostra ara mesos i fins a 2 anys (abans només 90 dies). Només recomptes, com la resta del tauler.

## 3.53.0 — 2026-11-19

### Novetats
- **Informe diari per correu per al responsable del lloc:** cada dia, just després de mitjanit, arriba un correu amb tot el que s'ha registrat el dia que acaba de finalitzar (ús, públic, errors i recursos del servidor), comparat amb la mitjana dels 7 dies anteriors, per seguir l'aplicació sense obrir el tauler. Només recomptes: mai dades dels visitants.

## 3.52.0 — 2026-11-19

### Millores
- **Comentaris sense adreça IP:** en lloc de la IP, només es desa el país des d'on s'ha enviat el comentari (només el veu el responsable del lloc). L'adreça IP ja no es desa: les dels comentaris anteriors s'han esborrat i s'ha actualitzat la Política de privadesa.

## 3.51.0 — 2026-11-19

### Novetats
- **Comentaris:** una pàgina «Comentaris» on tothom veu què en pensen els altres del generador, i una pàgina per deixar el vostre: podeu romandre anònim/a o mostrar un nom (sense nom apareix «Visitant núm. …»). L'adreça IP es desa només per al responsable del lloc, per frenar abusos, no es mostra mai i s'esborra als 90 dies.
- **Informa d'un problema:** pàgina nova on descriviu un error; en prémer «Obre» es crea directament al GitHub del projecte, sense compte (la vostra IP no s'envia i la informació tècnica del navegador només si l'afegiu).
- Les dues pàgines i els botons «Comentaris» i «Informa d'un problema» són ben visibles a la capçalera, al menú i al peu de pàgina; la Política de privadesa (22 idiomes) explica què es desa.

## 3.50.0 — 2026-11-18

### Millores
- **Capçalera que s'adapta a la pantalla:** totes les opcions queden a la dreta, en una sola fila i sense buits, i a mesura que la pantalla es redueix passen una a una a un menú «hamburguesa» (primer el mode clar/fosc i l'estil, al final el donatiu). Al mòbil només queden el nom de l'aplicació i el botó del menú, que s'obre amb les pàgines, l'ajuda, compartir i els ajustos.

## 3.49.0 — 2026-11-18

### Novetats
- **Tauler amb l'evolució dia a dia:** una nova vista «Evolució diària» mostra, fins a 90 dies, tot el que el servidor desa a la base de dades (sessions, generacions, números generats, llengües, països, estils, galeria, editor, API, peticions, temps de resposta, CPU i memòria…), amb la tendència de cada indicador i la descàrrega de tot en CSV. És una funció del tauler del propietari: els visitants no noten cap diferència.

## 3.48.0 — 2026-11-18

### Millores
- **Menú «Ajuda» a la capçalera:** el tutorial, el vídeo i les guies «Com fer-ho» passen a una sola pestanya, «Ajuda». La capçalera és més curta i el nom de l'aplicació es veu sempre sencer i en una sola línia, en qualsevol llengua i mida de pantalla.

## 3.47.0 — 2026-11-15

### Millores
- **Galeria de plantilles:** la llista de dissenys ja no queda tallada ni fora de lloc en alguns temes; cada premi té el seu número; totes les caixes de text mostren el límit de caràcters (per exemple 12/50); i el botó «Usa aquesta plantilla» ja no queda enganxat a l'última caixa.
- **Data del sorteig en un calendari propi:** en comptes del camp del navegador (que mostrava «dd/mm/aaaa» i un selector en una llengua diferent de la del web), hi ha un calendari en les 22 llengües, amb els mesos i els dies de la setmana en la llengua triada, la data escrita com la escriu aquella llengua, el primer dia de la setmana correcte i els botons «Avui» i «Esborra». Funciona amb el teclat (fletxes, Re Pàg/Av Pàg, Inici/Fi, Retorn i Esc).
- **Un «Quant a» més complet:** el text s'ha reescrit, en les 22 llengües, i explica per a qui és el generador, què fa, què fer després d'imprimir, com protegeix la privacitat i on es pot usar.

## 3.46.0 — 2026-11-15

### Millores
- **Donatiu més visible:** quan el servei té un enllaç de donatiu, el botó apareix ara a la capçalera (al costat de «Comparteix») i, després de generar els fitxers, amb una frase d'invitació. També continua al peu de pàgina.

## 3.45.0 — 2026-11-14

### Millores
- **Galeria de plantilles en una sola línia:** els 24 dissenys es trien ara en una caixa d'una línia en què cada opció mostra un mini dibuix de la plantilla, en lloc d'una llarga llista de botons. Funciona amb ratolí, tacte i teclat (fletxes, Inici/Fi, una lletra, Retorn i Esc).

## 3.44.0 — 2026-11-14

### Millores
- **Privacitat:** els recomptes d'ús ara inclouen el país de la visita (només el codi, deduït per la xarxa de l'allotjament; l'adreça IP continua sense guardar-se). La Política de privacitat ho explica en les 22 llengües.

## 3.43.1 — 2026-11-14

### Millores
- **Peu de pàgina més net:** les guies «Com fer-ho» ara només apareixen al grup de la capçalera; ja no es repeteixen al final de la pàgina.

## 3.43.0 — 2026-11-14

### Millores
- **Data del sorteig en un calendari:** a la galeria de plantilles trieu la data en un calendari i després com apareix a la rifa (31/12/2026, 31 des. 2026, 31 de desembre de 2026 o amb el dia de la setmana), escrita en la llengua del lloc. També es pot escriure a mà, ara fins a 60 caràcters.
- **Textos més amples:** les pàgines de text (guies, tutorial, termes…) ocupen ara tota l'amplada de la pàgina, amb menys línies i paràgrafs.

## 3.42.0 — 2026-11-14

### Millores
- **Capçalera:** el nou grup «Com fer-ho», al costat del tutorial, reuneix les guies (escoles, associacions, clubs, bombers, festes de barri i parròquies). El botó «Comparteix» ha passat del peu a la capçalera, destacat, i la seva llista mostra les icones de WhatsApp, Telegram, Facebook, correu i «Copia l'enllaç».

## 3.41.0 — 2026-11-14

### Millores
- **Previsualització automàtica:** quan canvieu la plantilla, les xifres, el logotip o qualsevol camp que alteri la pàgina final (números, xifres, full, sèries, colors, QR…), la previsualització amb números reals es refà sola, sense prémer «Previsualitza». Si alguna cosa falla, el motiu apareix al costat del visor, sense finestres.

## 3.40.0 — 2026-11-14

### Novetats
- **De 3 a 10 premis a la galeria:** als 24 dissenys de la galeria triau quants premis té la rifa (de 3 a 10; abans, 3 com a màxim). A partir de 6 passen a dues columnes. També a l'app de Windows.

## 3.39.0 — 2026-11-13

### Novetats
- **App de Windows 2.7:** la galeria i l'editor de plantilles accepten ara llatí estès, vietnamita, grec, ciríl·lic, xinès, japonès i coreà, com el lloc des de la 3.37 (el hindi, l'àrab i l'hebreu encara no hi són). Es descarrega des de la pàgina del Changelog.

## 3.38.0 — 2026-11-13

### Novetats
- **Botó «Comparteix»:** al peu i, després de generar els fitxers, a la targeta de lliurament. Obre una llista curta (compartir del mòbil o de l'ordinador, WhatsApp, Telegram, Facebook, correu i «Copia l'enllaç») per donar a conèixer el generador a altres associacions, escoles i comissions de festes. Els enllaços porten només l'adreça del lloc en l'idioma en què esteu: sense rastreig i sense desar res. Té tema al tutorial i vídeo.

## 3.37.0 — 2026-11-13

### Novetats
- **Més lletres a la galeria i a l'editor de plantilles:** els textos poden usar ara llatí estès (polonès, txec, romanès, turc…), **vietnamita, grec, ciríl·lic (rus, ucraïnès)**, **xinès, japonès i coreà**. El hindi, l'àrab i l'hebreu encara no hi són (necessiten una tecnologia d'escriptura que el generador de PDF no té) i donen un avís en lloc d'una imatge malmesa. Als PDF només canvia el text escrit per qui fa servir l'eina; el que ja sortia igual continua igual.

## 3.36.0 — 2026-11-13

### Novetats
- **Guia «Com fer» per a parròquies:** «Per a parròquies» (enllaç al peu), amb el pas a pas per fer una rifa parroquial: festes del patró, fires, obres, cistelles de Nadal i catequesi. És a les 22 llengües i recorda consultar a l'ajuntament si la rifa necessita llicència.

## 3.35.0 — 2026-11-13

### Novetats
- **App de Windows 2.6:** el menú «Extras» guanya «Desa la sol·licitud…» i «Obre una sol·licitud…» (un fitxer .rifas amb els números, el nom, les sèries, els colors i les marques de tall, sense plantilla ni camins), l'editor de plantilles pot afegir imatges (PNG o JPG) i «Visualitza → Visual» passa de 2 als 14 temes del lloc (només els colors). Inclou també el que ha arribat des de la 2.4: l'editor, els 24 dissenys de la galeria i les 22 llengües.

## 3.34.0 — 2026-11-13

### Novetats
- **Tres guies «Com fer» noves:** «Per a clubs», «Per als bombers» i «Per a festes de barri» (enllaços al peu), amb el pas a pas per fer una rifa en cada cas. Són a les 22 llengües i recorden consultar a l'ajuntament si la rifa necessita llicència.

## 3.33.0 — 2026-11-13

### Novetats
- **API pública per lots** (`/api/v1`, amb Swagger a `/api/v1/docs`): permet que altres programes generin diverses comandes de rifes a partir d'una sola plantilla, amb clau, quotes diàries i límits. Qui fa servir el lloc passa sempre primer.
- **Quatre llengües noves:** català, ucraïnès, indonesi i vietnamita. El lloc i l'aplicació per a Windows passen a tenir 22 llengües, amb tutorial, condicions, privadesa, guies «com fer-ho» i captures.
- **Textos per als cercadors editables per llengua:** el propietari edita al tauler d'administració els títols, les descripcions i les guies de cada llengua, desats a la base de dades i sense nou desplegament.

## 3.32.0 — 2026-11-13

### Novetats
- **20 plantilles noves a la galeria (24 en total):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Totes dibuixades des de zero per a aquest projecte, amb taló, al lloc web i a l'aplicació per a Windows (on la galeria passa a ser una llista desplegable).

## 3.31.0 — 2026-11-13

### Novetats
- **Editor de plantilles v2:** desfer i refer (Ctrl+Z, Ctrl+Y), duplicar (Ctrl+D), canviar l'ordre de dibuix, afegir el vostre logotip (PNG o JPG) i **compartir el disseny per enllaç**: es guarda 90 dies després de l'últim accés, sense imatges i sense dades de qui el comparteix (només apareix quan el servei té base de dades). La Política de privadesa ho diu.
- **Aplicació per a Windows 2.5:** rep l'editor de plantilles (menú Extres) i passa a Python 3.15.

### Millores
- El Changelog té un enllaç per baixar l'aplicació per a Windows.

## 3.30.0 — 2026-11-12

### Novetats
- **Pàgines «com fer-ho»:** dues guies escrites, «Per a escoles» i «Per a associacions» (enllaços al peu de pàgina), amb el pas a pas per fer una rifa: dissenyar la butlleta, una sèrie per classe o venedor, imprimir amb marques de tall, controlar les vendes i fer un sorteig verificable. Són en les 18 llengües i recorden de consultar amb l'autoritat local si la rifa necessita llicència.

## 3.29.0 — 2026-11-12

### Millores
- **Anuncis als costats:** quan els anuncis són activats (ara no ho són), en pantalles amples apareixen a banda i banda del contingut, un a cada costat, fixos i sense moure la pàgina; en les altres pantalles hi ha un sol bloc al final de la pàgina. Continuen sense aparèixer mai a l'editor, als fitxers generats ni a l'aplicació per a Windows.

## 3.28.0 — 2026-11-12

### Novetats
- **Anuncis de Google (preparats, desactivats):** el lloc pot mostrar un bloc d'anuncis de Google (AdSense) al final de la pàgina inicial, del tutorial, de «Quant a», del sorteig i del changelog. Mai no apareixen a l'editor, als fitxers generats, a la verificació de butlletes, al tauler d'administració ni a l'aplicació per a Windows, i a l'Espai Econòmic Europeu i al Regne Unit només després que trieu al missatge de consentiment de Google. La Política de privadesa ho diu, en les 18 llengües, quan els anuncis són activats; de moment són desactivats fins que el propietari del servei els configuri.

## 3.27.0 — 2026-11-12

### Novetats
- **Editor de plantilles:** en lloc d'una plantilla de Canva, dissenyeu la butlleta al lloc web (la pàgina «Editor de plantilles», enllaçada des del pas 1): afegiu textos, rectangles, línies i el número 0001 (una vegada, o dues si té taló), arrossegueu cada element al seu lloc amb el ratolí o les fletxes, canvieu colors, mides i el fons, i premeu «Fes servir aquesta plantilla». La pantalla fa servir la lletra Vera, la mateixa del PDF, de manera que el que veieu és el que obteniu; l'esborrany només es queda al navegador. Els textos no poden contenir seqüències com 0123, que el programa confondria amb el número de la butlleta (la pantalla i el servidor us avisen).

## 3.26.0 — 2026-11-12

### Novetats
- **Cinc temes nous:** Halloween, Platja, Diari antic, Terminal verd i Cartell de circ, cadascun clar i fosc. El lloc ara té 14 temes; la disposició és la mateixa en tots (només canvien els colors i la presentació).

## 3.25.0 — 2026-11-08

### Novetats
- **Una adreça per llengua per als cercadors:** cada llengua té la seva pròpia adreça (/en, /ja/tutorial…) amb títol, descripció i text en aquesta llengua, i el lloc diu a Google quines versions són equivalents (hreflang). El portuguès es queda a /. La llengua triada ara es veu a la barra d'adreces.

## 3.24.1 — 2026-11-08

### Millores
- **Caselles alineades:** «Un color per sèrie» i les altres caselles ara són al costat del seu text en lloc de ser a l'extrem de la targeta.

## 3.24.0 — 2026-11-08

### Millores
- **Tutorial amb captures del lloc web:** els temes bàsics del tutorial ara mostren el mateix lloc web, en les 18 llengües, en lloc de l'aplicació per a Windows.

## 3.23.0 — 2026-11-08

### Novetats
- **Tutorial i vídeo per a cada funcionalitat:** el tutorial rep un tema per funcionalitat (sèries, llista i full de control, marques de tall, galeria, la vostra marca, QR, sorteig, desar i compartir, instal·lar com a aplicació, temes), cadascun amb un vídeo curt gravat a la mateixa interfície, en portuguès i anglès.
- **Changelog, Condicions, Privadesa i Contacte en 18 llengües:** el text apareix en la llengua triada. El Changelog té un resum traduït de cada versió (el complet és en portuguès); els textos legals són traduccions sense revisió nativa i preval la versió portuguesa en cas de diferència.
- **Aplicació per a Windows 2.4** amb el que el lloc web ha guanyat des de la 3.10: un menú «Extres» amb sèries, prefixos i color per sèrie, números omesos, color dels números, logotip, marques de tall, galeria de plantilles, sorteig verificable i exportació de la llista (CSV) i del full de control; a més de l'aspecte de Nadal automàtic al desembre. El QR de verificació i la instal·lació com a aplicació només són al lloc web.

## 3.22.0 — 2026-11-08

### Millores
- **Contrast dels 9 temes mesurat de debò:** una prova al navegador mesura el text contra els píxels reals del fons, en clar i fosc (WCAG AA), i s'ha corregit el que fallava.
- Els números grans decoratius dels passos ja no els llegeixen els lectors de pantalla.

## 3.21.0 — 2026-11-08

### Novetats
- **Sorteig verificable** (pàgina «Sorteig»): sorteja números d'un interval (amb números que cal ometre) de manera que qualsevol persona pugui repetir-lo i obtenir el mateix resultat, amb una llavor pública. Funciona al vostre navegador i «Copia l'enllaç» comparteix el mateix sorteig.
- El mètode està documentat pas a pas, amb una implementació de referència que dona els mateixos números que el lloc web.

## 3.20.0 — 2026-11-08

### Novetats
- **QR a cada butlleta:** un codi QR de verificació en un racó de cada butlleta (plantilles d'una sola butlleta), amb opcions de racó i mida. En escanejar-lo s'obre una pàgina que confirma que aquest servei va emetre el codi per a aquella butlleta. Es signa amb una clau que només té el servidor; no es guarda res en cap base de dades. No demostra el pagament ni un premi.
- Només apareix quan el propietari del servei defineix la clau. Les sol·licituds amb QR tenen un límit de 10.000 números.

## 3.19.0 — 2026-11-08

### Novetats
- **La vostra marca:** el color dels números (qualsevol plantilla; el color de la sèrie guanya) i el **logotip** de la vostra associació a cada butlleta (PNG o JPG fins a 2 MB, plantilles d'una sola butlleta), amb racó i mida (del 10 al 40 %). El PNG manté la transparència.
- El logotip només es queda a la sessió (s'esborra amb ella i amb «Neteja-ho tot») i es veu a la previsualització.

## 3.18.0 — 2026-11-08

### Novetats
- **Galeria de plantilles:** trieu un de quatre dissenys (Bosque, Quermesse, Natal i Gala), escriviu títol, organització, fins a tres premis i la data, mireu la previsualització i premeu «Fes servir aquesta plantilla»: la plantilla i les xifres ja són a punt. Cada disseny és una butlleta amb taló.
- Els dissenys són originals d'aquest projecte, amb la lletra lliure Vera. La lletra només té l'alfabet llatí: les altres lletres mostren un avís.

## 3.17.0 — 2026-11-08

### Novetats
- **Marques de tall:** una casella al quadre del full (plantilles d'una sola butlleta) dibuixa petites línies als marges, allargant cada línia de tall. Necessita almenys 3 mm de marge.
- El **taló** (el número dues vegades a cada butlleta) ja funcionava: ara està provat i documentat.
- El **sagnat** ja es respecta: si el PDF de Canva té una TrimBox més petita que la pàgina, la butlleta és només el que hi ha a dins.

## 3.16.0 — 2026-11-08

### Novetats
- **Exporta la llista de butlletes (CSV):** un fitxer per a Excel o Calc, una butlleta per fila (sèrie, número i columnes buides Nom, Contacte i Pagat), respectant prefixos, sèries i números omesos.
- **Full de control de vendes (PDF):** una taula A4 per imprimir i omplir a mà (36 butlletes per pàgina, amb una casella «pagat»). En llengües les lletres de les quals el PDF no pot escriure, els encapçalaments surten en anglès.
- No es guarda res al servidor: la llista només surt del formulari.

## 3.15.0 — 2026-11-08

### Novetats
- **Sèries i prefixos:** text abans de les xifres (A- dona A-0001). Amb diverses sèries separades per comes, cadascuna repeteix l'interval i té els seus PDF. Un prefix admet lletres, espai, punt, guionet i barra (fins a 6 caràcters, sense xifres).
- **Omet números:** 13, 100-110 treu aquests números de la seqüència (el resum, els fitxers i la verificació només compten el que s'imprimeix).
- **Un color per a cada sèrie.**
- Tot això també va a «Copia l'enllaç» i a la previsualització.

## 3.14.0 — 2026-11-08

### Novetats
- **Instal·la com a aplicació (PWA):** instal·leu el lloc web al mòbil o a l'ordinador; la carcassa de l'aplicació s'obre fins i tot sense connexió (generar continua necessitant el servidor). Un service worker senzill només desa la pàgina, els fitxers de l'aplicació i els textos de la interfície, i mai no toca els vostres fitxers ni les sol·licituds de generació.

## 3.13.0 — 2026-11-08

### Novetats
- **Recorda el fitxer de xifres:** qui torna l'any vinent no ho repeteix. Es queda només al vostre navegador (mai al servidor) i es reutilitza amb una plantilla nova; triar-ne un altre el substitueix i «Neteja-ho tot» l'esborra.
- **Copia l'enllaç:** un botó que copia un enllaç amb els valors del formulari (des de, fins a, mode, màxim per fitxer, paper, marge i nom). Qui l'obre veu els mateixos valors; els fitxers mai no van a l'enllaç.

## 3.12.0 — 2026-11-08

### Novetats
- Pàgines de **Condicions d'ús**, **Política de privadesa** i **Contacte**, enllaçades al peu de pàgina. Són versions provisionals, que cal revisar amb suport jurídic abans que el servei cobri res.
- **Botó de donatiu** al peu de pàgina: només apareix quan el propietari defineix l'enllaç. El correu de contacte i el nom del responsable també vénen de la configuració del servidor, mai del codi.

## 3.11.0 — 2026-11-08

### Novetats
- **Embut d'ús** al tauler d'administració: quants esdeveniments hi ha a cada etapa (sessió, plantilla, xifres, previsualització, generació, baixada) i quina part de l'etapa anterior va arribar a la següent. Mostra on la gent abandona. Compta esdeveniments, no persones.

## 3.10.0 — 2026-11-08

### Novetats
- Aquesta pàgina: el **Changelog**, amb tot el que canvia, versió a versió.
- Al **desembre** el tema visual automàtic és **Nadal** (per a qui no n'ha triat mai cap). Triar un altre tema continua recordant-se.

### Millores
- Una dependència menys al servidor (`python-multipart` ja no es feia servir: els fitxers arriben com a cos en brut).

## 3.9.0 — 2026-11-08

### Novetats
- Disposició pensada per a **pantalles grans** (4K, ultra-amples) i **mòbils recents**: capçalera compacta i botons de 44 px.
- La previsualització mostra una imatge quan el navegador no pot mostrar PDF dins la pàgina (Chrome a l'Android).
- El tauler d'administració registra el **tipus de pantalla** (classe, mida, família) sense desar res de personal.
- El servei es crida a si mateix cada 10 minuts perquè no s'adormi.

## 3.8.0 — 2026-11-08

### Novetats
- **Tauler d'administració** (només per al propietari, amb contrasenya) amb gràfics i explicacions del sistema i de l'ús: només agregats, mai dades personals.

## 3.7.0 — 2026-11-08

### Novetats
- **SEO**: títol, descripció i text per pàgina, `robots.txt`, `sitemap.xml` i un 404 de debò per a les pàgines que no existeixen.

## 3.6.0 — 2026-11-08

### Millores
- El lloc entrega **un sol fitxer JavaScript**, ofuscat i precomprimit: el que viatja és molt més petit que abans.

## 3.5.0 — 2026-11-08

### Novetats
- Tema visual **Matrix Gamer**: caràcters verds que cauen i resplendor de neó.

## 3.4.0 — 2026-11-08

### Millores
- Els estils passen a **Sass** i s'entreguen en **un sol CSS**. L'estructura de la pàgina és la mateixa a tots els temes: un tema només canvia colors i format.

## 3.3.0 — 2026-11-07

### Novetats
- **Temes visuals**: Premiado (el nou aspecte per defecte) i set més (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala i Natal), cadascun clar i fosc.
- Icona nova de l'aplicació.
