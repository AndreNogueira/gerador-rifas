"""Guia «Como fazer uma rifa para os bombeiros» em todas as línguas (SEO e página `/rifas-para-bombeiros`): pensado para corporações de bombeiros voluntários, que
decidem internamente (direção ou comando), têm um motivo concreto (viatura, mangueiras, equipamento de proteção individual, aniversário da corporação), vendem
porta a porta com bombeiros fardados, e usam as cores/emblema da corporação e o QR de verificação para manter a confiança da comunidade que compra ano após ano.
Cada língua: título, introdução, 5 passos (título, texto), 3 dicas e uma frase final. As traduções não tiveram revisão nativa; as regras de licença variam por
país, por isso o 1.º passo manda confirmar na câmara municipal. Os nomes da interface são os das chaves `web_*` de cada língua; os nomes dos desenhos da
galeria (Bombeiros, Solidária…) não se traduzem."""

DADOS = {
    "pt": {
        "titulo": "Como fazer uma rifa para os bombeiros",
        "intro": "Nos bombeiros voluntários, a rifa é quase uma instituição, decidida pela direção ou pelo comando, para pagar uma viatura, mangueiras ou equipamento de proteção. Com o Gerador de Rifas fazem-se os bilhetes numerados, com o emblema e as cores da corporação, em minutos: sem Canva nem programas para instalar.",
        "passos": [
            ("Decida com a direção o que falta comprar", "Com a direção ou o comando, escolham para que serve o dinheiro desta vez (a viatura, as mangueiras, os EPI, a festa de aniversário), os prémios — muitas vezes oferecidos pelo comércio e pelas empresas da zona que os bombeiros já ajudaram —, o preço do bilhete e a data do sorteio, de preferência a coincidir com o aniversário da corporação ou outra data já conhecida da comunidade. Antes de vender, confirme na câmara municipal se a rifa precisa de licença ou de comunicação: as regras dependem do tipo de rifa."),
            ("Vista o bilhete com as cores da corporação", "Na galeria escolha o desenho Bombeiros (ou Solidária) e escreva o nome da corporação, para que serve o dinheiro e a data. Junte o emblema como logótipo (PNG ou JPG) e escolha para os números as mesmas cores do uniforme ou do brasão — vermelho e preto, ou as cores próprias da corporação. Se preferir algo à medida, use o Editor de modelos."),
            ("Uma série por bombeiro vendedor", "Em «Prefixo ou séries» escreva, por exemplo, A-, B-, C-: cada bombeiro, equipa de serviço ou freguesia recebe os seus bilhetes (A-0001, B-0001…) e os seus ficheiros, o que facilita saber quem vendeu mais quando a venda é porta a porta. Em «Saltar números» tire os que ficam reservados, por exemplo para a direção."),
            ("Imprima a tempo da ronda pelas casas", "Escolha o papel (o A4 costuma servir) e as marcas de corte: o programa enche a folha de bilhetes por conta própria. Imprima com alguns dias de margem antes de os bombeiros saírem à rua, de uniforme, a vender de porta em porta; papel de cor ajuda a distinguir as séries. Os bilhetes têm talão, por isso o número fica registado duas vezes."),
            ("Sorteie à vista da comunidade e preste contas", "Exporte a lista de bilhetes (CSV) e a folha de controlo de vendas para cada bombeiro acertar contas com a tesouraria. Ative o QR de verificação em cada bilhete — quem comprou pode confirmar que o código saiu deste site (uma cópia do bilhete também o mostra) — e faça o sorteio na página «Sorteio», com um código público do sorteio (por exemplo, a aleatoriedade pública do drand): qualquer pessoa da comunidade pode repetir o cálculo e confirmar o resultado, o que ajuda a manter a confiança de quem continua a comprar ano após ano."),
        ],
        "dicas": [
            "Entregue os blocos de bilhetes contra uma lista e registe que bombeiro leva cada bloco e quando devolve o dinheiro.",
            "Escreva no bilhete o contacto da corporação e o prazo para levantar os prémios, para quem ganhar não perder o prazo.",
            "Agradeça em público, nas redes sociais ou na festa de aniversário, a quem ofereceu prémios, e publique o resultado com a ligação do sorteio.",
        ],
        "fim": "O serviço é gratuito, sem registo, e não guarda os seus ficheiros. Pode começar já.",
    },
    "en": {
        "titulo": "How to run a raffle for your fire brigade",
        "intro": "In a volunteer fire brigade, a raffle is almost an institution, decided by the brigade's own board or command, to pay for a vehicle, hoses or protective gear. With the Raffle Generator you make numbered tickets with the brigade's crest and colours in minutes: with no Canva and nothing to install.",
        "passos": [
            ("Decide with the board what is needed", "With the board or the command, agree on what the money is for this time (the vehicle, the hoses, the protective gear, the anniversary party), the prizes — often given by local shops and businesses the brigade has already helped — the ticket price and the draw date, ideally timed to the brigade's anniversary or another date the community already knows. Before selling, check with your local authority whether the raffle needs a licence or a notification: the rules depend on the type of raffle."),
            ("Dress the ticket in the brigade's colours", "In the gallery, pick the Bombeiros design (or Solidária) and write the brigade's name, what the money is for and the date. Add the crest as a logo (PNG or JPG) and choose the brigade's own colours — the uniform's red and black, or its own crest colours — for the numbers. If you want something custom, use the Template editor."),
            ("One series per firefighter seller", "In “Prefix or series” type, for example, A-, B-, C-: each firefighter, duty team or district gets their own tickets (A-0001, B-0001…) and their own files, which makes it easy to see who sold the most when selling door to door. Use “Skip numbers” to take out the ones kept in reserve, for example for the board."),
            ("Print in time for the door-to-door round", "Choose the paper (A4 usually works) and the crop marks: the program fills the sheet with tickets on its own. Print a few days before the firefighters go out in uniform to sell door to door; coloured paper helps tell the series apart. The tickets have a stub, so the number is recorded twice."),
            ("Draw in front of the community and report back", "Export the ticket list (CSV) and the sales control sheet so each firefighter can settle up with the treasurer. Turn on the verification QR on every ticket — so a buyer can confirm the code came from this site (a copied ticket shows it too) — and run the draw on the “Draw” page, with a public draw code (for example, drand's public randomness): anyone in the community can redo the calculation and check the result, which helps keep the trust of people who buy again every year."),
        ],
        "dicas": [
            "Hand out the ticket blocks against a list and record which firefighter takes each block and when they return the money.",
            "Write the brigade's contact details and the deadline for collecting prizes on the ticket, so winners don't miss it.",
            "Thank prize donors in public, on social media or at the anniversary party, and publish the result with the draw link.",
        ],
        "fim": "The service is free, needs no sign-up and does not keep your files. You can start now.",
    },
    "es": {
        "titulo": "Cómo hacer una rifa para los bomberos",
        "intro": "En los cuerpos de bomberos voluntarios, la rifa es casi una institución, decidida por la dirección o el mando, para pagar un vehículo, mangueras o equipo de protección. Con el Generador de Rifas se hacen los boletos numerados, con el escudo y los colores del cuerpo, en minutos: sin Canva ni programas que instalar.",
        "passos": [
            ("Decida con la dirección qué falta comprar", "Con la dirección o el mando, decidan para qué es el dinero esta vez (el vehículo, las mangueras, el EPI, la fiesta de aniversario), los premios —a menudo ofrecidos por el comercio y las empresas de la zona a las que los bomberos ya han ayudado—, el precio del boleto y la fecha del sorteo, a ser posible coincidiendo con el aniversario del cuerpo u otra fecha ya conocida por la comunidad. Antes de vender, consulte en el ayuntamiento si la rifa necesita licencia o comunicación: las normas dependen del tipo de rifa."),
            ("Vista el boleto con los colores del cuerpo", "En la galería elija el diseño Bombeiros (o Solidária) y escriba el nombre del cuerpo, para qué es el dinero y la fecha. Añada el escudo como logotipo (PNG o JPG) y elija para los números los mismos colores del uniforme o del escudo —rojo y negro, o los colores propios del cuerpo—. Si prefiere algo a medida, use el Editor de plantillas."),
            ("Una serie por bombero vendedor", "En «Prefijo o series» escriba, por ejemplo, A-, B-, C-: cada bombero, equipo de guardia o barrio recibe sus boletos (A-0001, B-0001…) y sus archivos, lo que facilita saber quién vendió más cuando la venta es de puerta en puerta. En «Saltar números» quite los que se guardan reservados, por ejemplo para la dirección."),
            ("Imprima a tiempo para la ronda por las casas", "Elija el papel (el A4 suele servir) y las marcas de corte: el programa llena la hoja de boletos por su cuenta. Imprima con algunos días de margen antes de que los bomberos salgan a la calle, de uniforme, a vender de puerta en puerta; el papel de color ayuda a distinguir las series. Los boletos tienen talón, por eso el número queda registrado dos veces."),
            ("Sortee ante la comunidad y rinda cuentas", "Exporte la lista de boletos (CSV) y la hoja de control de ventas para que cada bombero ajuste cuentas con la tesorería. Active el QR de verificación en cada boleto —quien lo compró puede confirmar que el código salió de este sitio (un boleto copiado también lo muestra)— y haga el sorteo en la página «Sorteo», con un código público del sorteo (por ejemplo, la aleatoriedad pública de drand): cualquier persona de la comunidad puede repetir el cálculo y comprobar el resultado, lo que ayuda a mantener la confianza de quienes siguen comprando año tras año."),
        ],
        "dicas": [
            "Entregue los bloques de boletos contra una lista y anote qué bombero se lleva cada bloque y cuándo devuelve el dinero.",
            "Escriba en el boleto el contacto del cuerpo y el plazo para recoger los premios, para que quien gane no lo pierda.",
            "Agradezca en público, en redes sociales o en la fiesta de aniversario, a quienes ofrecieron premios, y publique el resultado con el enlace del sorteo.",
        ],
        "fim": "El servicio es gratuito, sin registro, y no guarda sus archivos. Puede empezar ya.",
    },
    "fr": {
        "titulo": "Organiser une tombola pour les pompiers",
        "intro": "Chez les sapeurs-pompiers volontaires, la tombola est presque une institution, décidée par le bureau, pour financer un véhicule, des tuyaux ou du matériel de protection. Avec le Générateur de tombola, on fait les billets numérotés, avec l'écusson et les couleurs de la caserne, en quelques minutes : sans Canva ni logiciel à installer.",
        "passos": [
            ("Décidez avec le bureau ce qu'il manque", "Avec le bureau ou le commandement, décidez à quoi servira l'argent cette fois (le véhicule, les tuyaux, les équipements de protection, la fête d'anniversaire), les lots — souvent offerts par les commerçants et les entreprises du coin que les pompiers ont déjà aidés —, le prix du billet et la date du tirage, de préférence à l'occasion de l'anniversaire de la caserne ou d'une autre date déjà connue de la communauté. Avant de vendre, vérifiez auprès de la mairie si la tombola exige une autorisation ou une déclaration : les règles dépendent du type de tombola."),
            ("Habillez le billet des couleurs de la caserne", "Dans la galerie, choisissez le modèle Bombeiros (ou Solidária) et écrivez le nom de la caserne, à quoi servira l'argent et la date. Ajoutez l'écusson comme logo (PNG ou JPG) et choisissez pour les numéros les couleurs mêmes de l'uniforme ou de l'écusson — rouge et noir, ou les couleurs propres de la caserne. Pour quelque chose de personnalisé, utilisez l'Éditeur de modèles."),
            ("Une série par pompier vendeur", "Dans « Préfixe ou séries », écrivez par exemple A-, B-, C- : chaque pompier, équipe de garde ou quartier reçoit ses billets (A-0001, B-0001…) et ses fichiers, ce qui permet de savoir facilement qui a le plus vendu quand la vente se fait de porte à porte. Dans « Ignorer des numéros », retirez ceux que vous gardez en réserve, par exemple pour le bureau."),
            ("Imprimez à temps pour la tournée de porte à porte", "Choisissez le papier (l'A4 convient en général) et les repères de coupe : le programme remplit la feuille de billets tout seul. Imprimez quelques jours avant que les pompiers ne sortent en uniforme vendre de porte à porte ; le papier de couleur aide à distinguer les séries. Les billets ont un talon, le numéro y est donc inscrit deux fois."),
            ("Tirez au sort devant la communauté et rendez compte", "Exportez la liste des billets (CSV) et la feuille de suivi des ventes pour que chaque pompier règle ses comptes avec la trésorerie. Activez le QR de vérification sur chaque billet — l'acheteur peut ainsi confirmer que le code vient de ce site (un billet copié l'affiche aussi) — et faites le tirage sur la page « Tirage », avec un code public du tirage (par exemple l'aléa public de drand) : n'importe qui dans la communauté peut refaire le calcul et vérifier le résultat, ce qui aide à garder la confiance de ceux qui achètent chaque année."),
        ],
        "dicas": [
            "Remettez les carnets de billets contre une liste et notez quel pompier emporte chaque carnet et quand il rend l'argent.",
            "Écrivez sur le billet le contact de la caserne et la date limite pour retirer les lots, pour que le gagnant ne la rate pas.",
            "Remerciez publiquement, sur les réseaux sociaux ou à la fête d'anniversaire, les donateurs de lots, et publiez le résultat avec le lien du tirage.",
        ],
        "fim": "Le service est gratuit, sans inscription, et ne conserve pas vos fichiers. Vous pouvez commencer maintenant.",
    },
    "de": {
        "titulo": "Eine Tombola für die Feuerwehr",
        "intro": "Bei freiwilligen Feuerwehren ist die Tombola fast eine Institution, die der Vorstand beschließt, um ein Fahrzeug, Schläuche oder Schutzausrüstung zu bezahlen. Mit dem Tombola-Generator entstehen die nummerierten Lose mit dem Wappen und den Farben der Wehr in Minuten: ohne Canva und ohne Installation.",
        "passos": [
            ("Entscheiden Sie mit dem Vorstand, was fehlt", "Legen Sie mit dem Vorstand oder der Einsatzleitung fest, wofür das Geld dieses Mal ist (das Fahrzeug, die Schläuche, die Schutzausrüstung, das Jubiläumsfest), die Preise — oft von Geschäften und Betrieben vor Ort gestiftet, denen die Feuerwehr schon geholfen hat —, den Lospreis und das Ziehungsdatum, am besten passend zum Jubiläum der Wehr oder einem anderen Termin, den die Gemeinde schon kennt. Klären Sie vor dem Verkauf bei der Gemeinde, ob die Tombola genehmigungs- oder meldepflichtig ist: die Regeln hängen von der Art der Tombola ab."),
            ("Kleiden Sie das Los in die Farben der Wehr", "Wählen Sie in der Galerie das Design Bombeiros (oder Solidária) und schreiben Sie den Namen der Wehr, wofür das Geld ist, und das Datum. Fügen Sie das Wappen als Logo (PNG oder JPG) hinzu und wählen Sie für die Nummern dieselben Farben wie die Uniform oder das Wappen — Rot und Schwarz, oder die eigenen Farben der Wehr. Für etwas Eigenes nutzen Sie den Vorlageneditor."),
            ("Eine Serie pro verkaufendem Feuerwehrmitglied", "Geben Sie unter „Präfix oder Serien“ zum Beispiel A-, B-, C- ein: jedes Mitglied, jede Wachmannschaft oder jeder Ortsteil bekommt eigene Lose (A-0001, B-0001 …) und eigene Dateien, so sieht man beim Verkauf von Haus zu Haus leicht, wer am meisten verkauft hat. Unter „Nummern überspringen“ nehmen Sie reservierte Nummern heraus, etwa für den Vorstand."),
            ("Drucken Sie rechtzeitig vor der Hausrunde", "Wählen Sie das Papier (A4 reicht meist) und die Schnittmarken: das Programm füllt das Blatt von selbst mit Losen. Drucken Sie einige Tage, bevor die Feuerwehrleute in Uniform von Haus zu Haus losziehen; farbiges Papier hilft, die Serien zu unterscheiden. Die Lose haben einen Abschnitt, die Nummer steht also zweimal darauf."),
            ("Ziehen Sie vor der Gemeinde und legen Sie Rechenschaft ab", "Exportieren Sie die Losliste (CSV) und das Verkaufskontrollblatt, damit jedes Mitglied mit der Kasse abrechnen kann. Aktivieren Sie den Prüf-QR auf jedem Los — damit Käuferinnen und Käufer bestätigen können, dass der Code von dieser Website stammt (ein kopiertes Los zeigt ihn auch) — und führen Sie die Ziehung auf der Seite „Ziehung“ mit einem öffentlichen Ziehungscode durch (zum Beispiel der öffentlichen Zufälligkeit von drand): jeder in der Gemeinde kann die Berechnung nachvollziehen und das Ergebnis prüfen, was das Vertrauen jener stärkt, die Jahr für Jahr wieder kaufen."),
        ],
        "dicas": [
            "Geben Sie die Losblöcke gegen eine Liste aus und notieren Sie, welches Mitglied welchen Block mitnimmt und wann es das Geld zurückbringt.",
            "Schreiben Sie auf das Los den Kontakt der Wehr und die Frist zum Abholen der Preise, damit Gewinnerinnen und Gewinner sie nicht verpassen.",
            "Danken Sie den Preisstiftern öffentlich, in sozialen Netzwerken oder beim Jubiläumsfest, und veröffentlichen Sie das Ergebnis mit dem Link zur Ziehung.",
        ],
        "fim": "Der Dienst ist kostenlos, ohne Anmeldung, und speichert Ihre Dateien nicht. Sie können sofort loslegen.",
    },
    "it": {
        "titulo": "Una lotteria per i vigili del fuoco",
        "intro": "Nei corpi di vigili del fuoco volontari, la lotteria è quasi un'istituzione, decisa dal direttivo, per pagare un mezzo, manichette o dispositivi di protezione. Con il Generatore di lotterie si fanno i biglietti numerati, con lo stemma e i colori del corpo, in pochi minuti: senza Canva e senza programmi da installare.",
        "passos": [
            ("Decidi con il direttivo cosa manca", "Con il direttivo o il comando, decidete a cosa serve il denaro questa volta (il mezzo, le manichette, i DPI, la festa d'anniversario), i premi — spesso offerti dai negozi e dalle aziende della zona che i vigili hanno già aiutato —, il prezzo del biglietto e la data dell'estrazione, possibilmente in coincidenza con l'anniversario del corpo o un'altra data già nota alla comunità. Prima di vendere, verifica in comune se la lotteria richiede un'autorizzazione o una comunicazione: le regole dipendono dal tipo di lotteria."),
            ("Vesti il biglietto con i colori del corpo", "Nella galleria scegli il disegno Bombeiros (o Solidária) e scrivi il nome del corpo, a cosa serve il denaro e la data. Aggiungi lo stemma come logo (PNG o JPG) e scegli per i numeri gli stessi colori della divisa o dello stemma — rosso e nero, o i colori propri del corpo. Se preferisci qualcosa su misura, usa l'Editor di modelli."),
            ("Una serie per ogni vigile venditore", "In «Prefisso o serie» scrivi, per esempio, A-, B-, C-: ogni vigile, squadra di turno o quartiere riceve i suoi biglietti (A-0001, B-0001…) e i suoi file, così si sa facilmente chi ha venduto di più quando la vendita è porta a porta. In «Salta numeri» togli quelli tenuti in riserva, per esempio per il direttivo."),
            ("Stampa in tempo per il giro porta a porta", "Scegli la carta (di solito va bene l'A4) e i segni di taglio: il programma riempie da solo il foglio di biglietti. Stampa qualche giorno prima che i vigili escano in divisa a vendere porta a porta; la carta colorata aiuta a distinguere le serie. I biglietti hanno la matrice, quindi il numero resta registrato due volte."),
            ("Estrai davanti alla comunità e renda conto", "Esporta l'elenco dei biglietti (CSV) e il foglio di controllo delle vendite perché ogni vigile regoli i conti con la tesoreria. Attiva il QR di verifica su ogni biglietto — chi lo ha comprato può confermare che il codice viene da questo sito (lo mostra anche un biglietto copiato) — e fai l'estrazione nella pagina «Estrazione», con un codice pubblico dell'estrazione (per esempio la casualità pubblica di drand): chiunque nella comunità può rifare il calcolo e verificare il risultato, il che aiuta a mantenere la fiducia di chi continua a comprare anno dopo anno."),
        ],
        "dicas": [
            "Consegna i blocchetti di biglietti contro un elenco e annoti quale vigile prende ogni blocchetto e quando restituisce i soldi.",
            "Scrivi sul biglietto il contatto del corpo e la data limite per ritirare i premi, perché chi vince non la perda.",
            "Ringrazia in pubblico, sui social o alla festa d'anniversario, chi ha offerto i premi, e pubblica il risultato con il link dell'estrazione.",
        ],
        "fim": "Il servizio è gratuito, senza registrazione, e non conserva i tuoi file. Puoi iniziare subito.",
    },
    "nl": {
        "titulo": "Zo organiseert u een loterij voor de brandweer",
        "intro": "Bij vrijwillige brandweerkorpsen is de loterij bijna een instituut, besloten door het bestuur, om een voertuig, slangen of beschermingsmiddelen te betalen. Met de Loterijgenerator maakt u de genummerde loten, met het embleem en de kleuren van het korps, in enkele minuten: zonder Canva en zonder iets te installeren.",
        "passos": [
            ("Beslis met het bestuur wat er nodig is", "Bepaal samen met het bestuur of het commando waarvoor het geld deze keer is (het voertuig, de slangen, de beschermingsmiddelen, het jubileumfeest), de prijzen — vaak geschonken door winkels en bedrijven uit de buurt die de brandweer al heeft geholpen —, de prijs per lot en de datum van de trekking, idealiter samenvallend met het jubileum van het korps of een andere datum die de gemeenschap al kent. Vraag vóór de verkoop bij de gemeente of de loterij een vergunning of melding vraagt: de regels hangen af van het soort loterij."),
            ("Geef het lot de kleuren van het korps", "Kies in de galerij het ontwerp Bombeiros (of Solidária) en schrijf de naam van het korps, waarvoor het geld is en de datum. Voeg het embleem toe als logo (PNG of JPG) en kies voor de nummers dezelfde kleuren als het uniform of het embleem — rood en zwart, of de eigen kleuren van het korps. Wilt u iets op maat, gebruik dan de Sjablooneditor."),
            ("Eén reeks per brandweerman of -vrouw die verkoopt", "Typ bij «Voorvoegsel of series» bijvoorbeeld A-, B-, C-: elk lid, elke dienstploeg of wijk krijgt eigen loten (A-0001, B-0001…) en eigen bestanden, zodat u bij de verkoop van deur tot deur makkelijk ziet wie het meest verkocht heeft. Haal bij «Nummers overslaan» de gereserveerde nummers eruit, bijvoorbeeld voor het bestuur."),
            ("Print op tijd voor de ronde langs de huizen", "Kies het papier (A4 volstaat meestal) en de snijmarkeringen: het programma vult het vel zelf met loten. Print een paar dagen voordat de brandweerlieden in uniform de straat op gaan om van deur tot deur te verkopen; gekleurd papier helpt om de reeksen te onderscheiden. De loten hebben een controlestrook, dus het nummer staat er twee keer op."),
            ("Trek voor de ogen van de gemeenschap en leg verantwoording af", "Exporteer de lotenlijst (CSV) en het verkoopcontroleblad, zodat elk lid kan afrekenen met de penningmeester. Zet de verificatie-QR op elk lot aan — zo kan een koper bevestigen dat de code van deze site komt (een gekopieerd lot toont hem ook) — en houd de trekking op de pagina «Trekking» met een openbare trekkingscode (bijvoorbeeld de openbare willekeur van drand): iedereen in de gemeenschap kan de berekening overdoen en het resultaat controleren, wat helpt om het vertrouwen te behouden van wie elk jaar opnieuw koopt."),
        ],
        "dicas": [
            "Geef de lotenblokken uit tegen een lijst en noteer welk lid welk blok meeneemt en wanneer het geld terugkomt.",
            "Schrijf op het lot het contact van het korps en de uiterste datum om de prijzen op te halen, zodat winnaars die niet missen.",
            "Bedank de schenkers van prijzen publiekelijk, op sociale media of op het jubileumfeest, en publiceer de uitslag met de link naar de trekking.",
        ],
        "fim": "De dienst is gratis, zonder registratie, en bewaart uw bestanden niet. U kunt meteen beginnen.",
    },
    "pl": {
        "titulo": "Jak zorganizować loterię dla straży pożarnej",
        "intro": "W ochotniczych strażach pożarnych loteria to prawie instytucja, o której decyduje zarząd lub dowództwo, by sfinansować wóz, węże albo sprzęt ochrony osobistej. Z Generatorem losów numerowane losy z herbem i kolorami jednostki powstają w kilka minut: bez Canvy i bez instalowania programów.",
        "passos": [
            ("Zdecydujcie z zarządem, czego brakuje", "Z zarządem lub dowództwem ustalcie, na co tym razem są pieniądze (wóz, węże, sprzęt ochrony osobistej, impreza rocznicowa), nagrody — często ofiarowane przez lokalne sklepy i firmy, którym straż już pomagała —, cenę losu i datę losowania, najlepiej w rocznicę jednostki lub w innym terminie, który społeczność już znają. Przed sprzedażą sprawdźcie w urzędzie gminy, czy loteria wymaga zezwolenia lub zgłoszenia: przepisy zależą od rodzaju loterii."),
            ("Ubierzcie los w kolory jednostki", "W galerii wybierzcie wzór Bombeiros (lub Solidária) i wpiszcie nazwę jednostki, na co są pieniądze i datę. Dodajcie herb jako logo (PNG lub JPG) i wybierzcie dla numerów te same kolory co mundur lub herb — czerwień i czerń, albo własne kolory jednostki. Jeśli chcecie coś na miarę, użyjcie Edytora szablonów."),
            ("Jedna seria na każdego sprzedającego strażaka", "W polu «Prefiks lub serie» wpiszcie na przykład A-, B-, C-: każdy strażak, zmiana dyżurna lub osiedle dostaje własne losy (A-0001, B-0001…) i własne pliki, dzięki czemu łatwo widać, kto sprzedał najwięcej przy sprzedaży od domu do domu. W «Pomiń numery» wyłączcie numery zarezerwowane, na przykład dla zarządu."),
            ("Wydrukujcie z wyprzedzeniem przed obchodem domów", "Wybierzcie papier (zwykle wystarczy A4) i znaczniki cięcia: program sam wypełnia arkusz losami. Wydrukujcie kilka dni przed tym, jak strażacy w mundurach wyjdą sprzedawać od domu do domu; kolorowy papier pomoże odróżnić serie. Losy mają odcinek, więc numer widnieje na nich dwa razy."),
            ("Losujcie przy społeczności i rozliczcie się", "Wyeksportujcie listę losów (CSV) i arkusz kontroli sprzedaży, żeby każdy strażak mógł rozliczyć się ze skarbnikiem. Włączcie kod QR weryfikacji na każdym losie — kupujący może dzięki temu potwierdzić, że kod pochodzi z tej strony (skopiowany los też go pokazuje) — i przeprowadźcie losowanie na stronie «Losowanie», z publicznym kodem losowania (na przykład publiczną losowością drand): każdy w społeczności może powtórzyć obliczenie i sprawdzić wynik, co pomaga zachować zaufanie tych, którzy kupują rok po roku."),
        ],
        "dicas": [
            "Wydawajcie bloki losów za pokwitowaniem na liście i zapisujcie, który strażak bierze jaki blok i kiedy zwraca pieniądze.",
            "Wpiszcie na losie kontakt do jednostki i termin odbioru nagród, żeby zwycięzcy go nie przegapili.",
            "Podziękujcie publicznie, w mediach społecznościowych albo na imprezie rocznicowej, darczyńcom nagród i opublikujcie wynik z linkiem do losowania.",
        ],
        "fim": "Usługa jest bezpłatna, bez rejestracji, i nie przechowuje waszych plików. Możecie zacząć od razu.",
    },
    "sv": {
        "titulo": "Så ordnar du ett lotteri för brandkåren",
        "intro": "I frivilliga brandkårer är lotteriet nästan en institution, beslutat av styrelsen eller ledningen, för att betala ett fordon, slangar eller skyddsutrustning. Med Lottgeneratorn gör du de numrerade lotterna, med kårens märke och färger, på några minuter: utan Canva och utan att installera något.",
        "passos": [
            ("Bestäm med styrelsen vad som behövs", "Kom överens med styrelsen eller ledningen om vad pengarna den här gången ska gå till (fordonet, slangarna, skyddsutrustningen, jubileumsfesten), vinsterna — ofta skänkta av butiker och företag på orten som brandkåren redan hjälpt —, lottpriset och dragningsdatumet, gärna i samband med kårens jubileum eller ett annat datum som samhället redan känner till. Kontrollera innan försäljningen med kommunen om lotteriet kräver tillstånd eller anmälan: reglerna beror på typen av lotteri."),
            ("Klä lotten i kårens färger", "Välj designen Bombeiros (eller Solidária) i galleriet och skriv kårens namn, vad pengarna ska gå till och datumet. Lägg till märket som logotyp (PNG eller JPG) och välj samma färger som uniformen eller märket — rött och svart, eller kårens egna färger — för numren. Vill du ha något eget, använd Mallredigeraren."),
            ("En serie per säljande brandman", "Skriv till exempel A-, B-, C- under ”Prefix eller serier”: varje brandman, skiftlag eller område får egna lotter (A-0001, B-0001 …) och egna filer, så att man vid dörrknackning lätt ser vem som sålt mest. Under ”Hoppa över nummer” tar du bort de nummer som hålls i reserv, till exempel för styrelsen."),
            ("Skriv ut i tid för husrundan", "Välj papper (A4 räcker oftast) och skärmärken: programmet fyller arket med lotter på egen hand. Skriv ut några dagar innan brandmännen går ut i uniform och knackar dörr; färgat papper hjälper till att skilja serierna åt. Lotterna har en talong, så numret finns med två gånger."),
            ("Dra inför samhället och redovisa", "Exportera lottlistan (CSV) och försäljningskontrollbladet så att varje brandman kan göra upp med kassören. Aktivera verifierings-QR på varje lott — så att köparen kan bekräfta att koden kommer från den här webbplatsen (en kopierad lott visar den också) — och gör dragningen på sidan ”Dragning” med en offentlig dragningskod (till exempel drands offentliga slump): vem som helst i samhället kan göra om beräkningen och kontrollera resultatet, vilket hjälper att behålla förtroendet hos dem som köper år efter år."),
        ],
        "dicas": [
            "Lämna ut lottblocken mot en lista och anteckna vilken brandman som tar vilket block och när pengarna kommer tillbaka.",
            "Skriv kårens kontaktuppgift och sista dag för att hämta vinsterna på lotten, så att vinnare inte missar den.",
            "Tacka vinstgivarna offentligt, på sociala medier eller på jubileumsfesten, och publicera resultatet med länk till dragningen.",
        ],
        "fim": "Tjänsten är gratis, kräver ingen registrering och sparar inte dina filer. Du kan börja direkt.",
    },
    "cs": {
        "titulo": "Jak uspořádat tombolu pro hasiče",
        "intro": "U dobrovolných hasičů je tombola téměř institucí, o níž rozhoduje výbor nebo velení, aby zaplatila techniku, hadice nebo ochranné prostředky. S Generátorem losů vytvoříte číslované losy se znakem a barvami sboru za pár minut: bez Canvy a bez instalace.",
        "passos": [
            ("Rozhodněte s výborem, co chybí", "S výborem nebo velením se dohodněte, na co jsou tentokrát peníze (technika, hadice, ochranné prostředky, oslava výročí), o cenách — často darovaných místními obchody a firmami, kterým sbor už pomohl —, o ceně losu a datu losování, nejlépe u příležitosti výročí sboru nebo jiného data, které obec už zná. Před prodejem se na obecním úřadě ujistěte, zda tombola vyžaduje povolení nebo oznámení: pravidla závisejí na druhu tomboly."),
            ("Oblékněte los do barev sboru", "V galerii vyberte vzor Bombeiros (nebo Solidária) a napište název sboru, na co jsou peníze, a datum. Přidejte znak jako logo (PNG nebo JPG) a vyberte pro čísla stejné barvy jako uniforma nebo znak — červenou a černou, nebo vlastní barvy sboru. Chcete-li něco na míru, použijte Editor šablon."),
            ("Jedna série na každého prodávajícího hasiče", "Do «Předpona nebo série» napište například A-, B-, C-: každý hasič, směna nebo obec dostane vlastní losy (A-0001, B-0001…) a vlastní soubory, takže při prodeji dům od domu snadno vidíte, kdo prodal nejvíc. V «Přeskočit čísla» vyřaďte rezervovaná čísla, například pro výbor."),
            ("Vytiskněte včas před obchůzkou domů", "Vyberte papír (obvykle stačí A4) a ořezové značky: program sám zaplní list losy. Vytiskněte pár dní předtím, než hasiči v uniformách vyrazí prodávat dům od domu; barevný papír pomáhá odlišit série. Losy mají útržek, takže číslo je na nich zapsáno dvakrát."),
            ("Losujte před obcí a vyúčtujte", "Exportujte seznam losů (CSV) a kontrolní list prodeje, aby se každý hasič vyrovnal s pokladníkem. Zapněte na každém losu ověřovací QR — kupující tak může potvrdit, že kód pochází z tohoto webu (ukáže ho i zkopírovaný los) — a proveďte losování na stránce «Losování» s veřejným kódem losování (například veřejnou náhodou drand): kdokoli z obce může zopakovat výpočet a ověřit výsledek, což udržuje důvěru těch, kdo kupují rok za rokem."),
        ],
        "dicas": [
            "Vydávejte bloky losů proti seznamu a zapisujte, který hasič si bere který blok a kdy vrátí peníze.",
            "Napište na los kontakt na sbor a datum, dokdy si lze vyzvednout ceny, aby je výherci nezmeškali.",
            "Veřejně poděkujte, na sociálních sítích nebo na oslavě výročí, dárcům cen a zveřejněte výsledek s odkazem na losování.",
        ],
        "fim": "Služba je zdarma, bez registrace, a vaše soubory neukládá. Můžete začít hned.",
    },
    "ro": {
        "titulo": "Cum faci o tombolă pentru pompieri",
        "intro": "La pompierii voluntari, tombola e aproape o instituție, decisă de conducere sau de comandă, ca să plătească o mașină, furtunuri sau echipament de protecție. Cu Generatorul de tombolă faci în câteva minute bilete numerotate cu emblema și culorile unității: fără Canva și fără programe de instalat.",
        "passos": [
            ("Stabiliți cu conducerea ce lipsește", "Cu conducerea sau comanda unității, hotărâți de data asta la ce folosesc banii (mașina, furtunurile, echipamentul de protecție, petrecerea de aniversare), premiile — adesea oferite de magazinele și firmele din zonă pe care pompierii le-au ajutat deja —, prețul biletului și data tragerii, de preferință chiar la aniversarea unității sau la o altă dată pe care comunitatea o cunoaște deja. Înainte de vânzare, verificați la primărie dacă tombola cere autorizație sau notificare: regulile depind de tipul de tombolă."),
            ("Îmbrăcați biletul în culorile unității", "În galerie alegeți modelul Bombeiros (sau Solidária) și scrieți numele unității, la ce folosesc banii și data. Adăugați emblema ca siglă (PNG sau JPG) și alegeți pentru numere aceleași culori ca uniforma sau emblema — roșu și negru, sau culorile proprii ale unității. Pentru ceva pe măsură, folosiți Editorul de șabloane."),
            ("O serie pentru fiecare pompier vânzător", "La «Prefix sau serii» scrieți, de exemplu, A-, B-, C-: fiecare pompier, tură de serviciu sau localitate primește biletele lui (A-0001, B-0001…) și fișierele lui, așa se vede ușor cine a vândut mai mult când vindeți din poartă în poartă. La «Sari peste numere» scoateți numerele rezervate, de exemplu pentru conducere."),
            ("Tipăriți la timp pentru tura pe la case", "Alegeți hârtia (A4 de obicei ajunge) și marcajele de tăiere: programul umple singur foaia cu bilete. Tipăriți cu câteva zile înainte ca pompierii să iasă în uniformă să vândă din poartă în poartă; hârtia colorată ajută să deosebiți seriile. Biletele au cotor, deci numărul rămâne scris de două ori."),
            ("Trageți la sorți de față cu comunitatea și dați socoteală", "Exportați lista biletelor (CSV) și fișa de control al vânzărilor, ca fiecare pompier să se regleze cu casierul. Activați codul QR de verificare pe fiecare bilet — cumpărătorul poate confirma astfel că acest cod vine de pe acest site (îl arată și un bilet copiat) — și faceți tragerea pe pagina «Tragere», cu un cod public al tragerii (de exemplu aleatoriul public drand): oricine din comunitate poate reface calculul și verifica rezultatul, ceea ce ajută să păstrați încrederea celor care cumpără an de an."),
        ],
        "dicas": [
            "Predați carnetele de bilete pe bază de listă și notați care pompier ia fiecare carnet și când returnează banii.",
            "Scrieți pe bilet contactul unității și data limită pentru ridicarea premiilor, ca cei câștigători să n-o rateze.",
            "Mulțumiți public, pe rețelele sociale sau la petrecerea de aniversare, celor care au donat premii, și publică rezultatul cu linkul tragerii.",
        ],
        "fim": "Serviciul este gratuit, fără înregistrare, și nu vă păstrează fișierele. Puteți începe acum.",
    },
    "el": {
        "titulo": "Κλήρωση για την πυροσβεστική",
        "intro": "Στα εθελοντικά πυροσβεστικά σώματα, η κλήρωση είναι σχεδόν θεσμός, αποφασισμένος από τη διοίκηση, για να πληρώσει ένα όχημα, μάνικες ή προστατευτικό εξοπλισμό. Με τη Γεννήτρια κληρώσεων φτιάχνετε τους αριθμημένους λαχνούς, με το έμβλημα και τα χρώματα του σώματος, σε λίγα λεπτά: χωρίς Canva και χωρίς εγκατάσταση.",
        "passos": [
            ("Αποφασίστε με τη διοίκηση τι λείπει", "Με τη διοίκηση, αποφασίστε σε τι θα χρησιμεύσουν τα χρήματα αυτή τη φορά (το όχημα, οι μάνικες, ο προστατευτικός εξοπλισμός, η γιορτή επετείου), τα δώρα — συχνά προσφερόμενα από καταστήματα και επιχειρήσεις της περιοχής που η πυροσβεστική έχει ήδη βοηθήσει —, την τιμή του λαχνού και την ημερομηνία της κλήρωσης, ιδανικά στην επέτειο του σώματος ή σε άλλη ημερομηνία που ήδη γνωρίζει η κοινότητα. Πριν πουλήσετε, ελέγξτε στον δήμο αν η κλήρωση χρειάζεται άδεια ή γνωστοποίηση: οι κανόνες εξαρτώνται από το είδος της κλήρωσης."),
            ("Ντύστε τον λαχνό με τα χρώματα του σώματος", "Στη συλλογή διαλέξτε το σχέδιο Bombeiros (ή Solidária) και γράψτε το όνομα του σώματος, σε τι θα χρησιμεύσουν τα χρήματα και την ημερομηνία. Προσθέστε το έμβλημα ως λογότυπο (PNG ή JPG) και διαλέξτε για τους αριθμούς τα ίδια χρώματα με τη στολή ή το έμβλημα — κόκκινο και μαύρο, ή τα δικά του χρώματα του σώματος. Για κάτι προσαρμοσμένο, χρησιμοποιήστε τον Επεξεργαστή προτύπων."),
            ("Μία σειρά για κάθε πυροσβέστη-πωλητή", "Στο «Πρόθεμα ή σειρές» γράψτε π.χ. A-, B-, C-: κάθε πυροσβέστης, βάρδια ή περιοχή παίρνει τους δικούς του λαχνούς (A-0001, B-0001…) και τα δικά του αρχεία, ώστε στην πώληση πόρτα-πόρτα να φαίνεται εύκολα ποιος πούλησε περισσότερο. Στο «Παράλειψη αριθμών» βγάλτε τους δεσμευμένους, π.χ. για τη διοίκηση."),
            ("Τυπώστε έγκαιρα για τη βόλτα από σπίτι σε σπίτι", "Διαλέξτε το χαρτί (συνήθως αρκεί το A4) και τα σημάδια κοπής: το πρόγραμμα γεμίζει μόνο του το φύλλο με λαχνούς. Τυπώστε λίγες μέρες πριν βγουν οι πυροσβέστες με τη στολή να πουλήσουν από σπίτι σε σπίτι· το έγχρωμο χαρτί βοηθάει να ξεχωρίζουν οι σειρές. Οι λαχνοί έχουν στέλεχος, γι' αυτό ο αριθμός γράφεται δύο φορές."),
            ("Κληρώστε μπροστά στην κοινότητα και λογοδοτήστε", "Εξαγάγετε τη λίστα λαχνών (CSV) και το φύλλο ελέγχου πωλήσεων, για να τακτοποιήσει κάθε πυροσβέστης τους λογαριασμούς με τον ταμία. Ενεργοποιήστε το QR επαλήθευσης σε κάθε λαχνό — ώστε ο αγοραστής να μπορεί να επιβεβαιώσει ότι ο κωδικός προέρχεται από αυτόν τον ιστότοπο (τον δείχνει και ένας αντιγραμμένος λαχνός) — και κάντε την κλήρωση στη σελίδα «Κλήρωση», με δημόσιο κωδικό κλήρωσης (π.χ. τη δημόσια τυχαιότητα του drand): οποιοσδήποτε στην κοινότητα μπορεί να ξανακάνει τον υπολογισμό και να ελέγξει το αποτέλεσμα, πράγμα που κρατά την εμπιστοσύνη όσων αγοράζουν χρόνο με τον χρόνο."),
        ],
        "dicas": [
            "Δίνετε τα μπλοκ λαχνών με υπογραφή σε λίστα και σημειώνετε ποιος πυροσβέστης παίρνει ποιο μπλοκ και πότε επιστρέφει τα χρήματα.",
            "Γράψτε στον λαχνό την επαφή του σώματος και την προθεσμία παραλαβής των δώρων, για να μη τη χάσουν οι νικητές.",
            "Ευχαριστήστε δημόσια, στα κοινωνικά δίκτυα ή στη γιορτή επετείου, όσους πρόσφεραν δώρα, και δημοσιεύστε το αποτέλεσμα με τον σύνδεσμο της κλήρωσης.",
        ],
        "fim": "Η υπηρεσία είναι δωρεάν, χωρίς εγγραφή, και δεν κρατά τα αρχεία σας. Μπορείτε να ξεκινήσετε τώρα.",
    },
    "ru": {
        "titulo": "Как провести лотерею для пожарной команды",
        "intro": "У добровольных пожарных команд лотерея — почти традиция, решение о которой принимает правление или командование, чтобы оплатить машину, шланги или средства защиты. С Генератором лотерей вы за несколько минут сделаете нумерованные билеты с эмблемой и цветами команды: без Canva и без установки программ.",
        "passos": [
            ("Решите с правлением, чего не хватает", "С правлением или командованием договоритесь, на что в этот раз пойдут деньги (машина, шланги, средства защиты, праздник годовщины), о призах — их часто дарят местные магазины и предприятия, которым команда уже помогала, — о цене билета и дате розыгрыша, желательно приурочив её к годовщине команды или другой дате, уже известной сообществу. Перед продажей уточните в местной администрации, нужны ли разрешение или уведомление: правила зависят от вида лотереи."),
            ("Оденьте билет в цвета команды", "В галерее выберите дизайн Bombeiros (или Solidária) и впишите название команды, на что пойдут деньги, и дату. Добавьте эмблему как логотип (PNG или JPG) и выберите для номеров те же цвета, что на форме или эмблеме, — красный и чёрный или собственные цвета команды. Если нужно что-то своё, используйте Редактор шаблонов."),
            ("Одна серия на каждого продающего пожарного", "В поле «Префикс или серии» впишите, например, A-, B-, C-: каждый пожарный, дежурная смена или район получает свои билеты (A-0001, B-0001…) и свои файлы, поэтому при продаже по домам легко видно, кто продал больше. В «Пропустить номера» убирайте зарезервированные номера, например для правления."),
            ("Распечатайте заранее, до обхода по домам", "Выберите бумагу (обычно подходит A4) и метки реза: программа сама заполняет лист билетами. Печатайте за несколько дней до того, как пожарные в форме выйдут продавать по домам; цветная бумага помогает различать серии. У билетов есть корешок, поэтому номер указан дважды."),
            ("Разыграйте при всём сообществе и отчитайтесь", "Экспортируйте список билетов (CSV) и лист контроля продаж, чтобы каждый пожарный мог рассчитаться с казначеем. Включите проверочный QR на каждом билете — покупатель сможет подтвердить, что код выдан этим сайтом (скопированный билет тоже его покажет), — и проведите розыгрыш на странице «Розыгрыш» с публичным кодом розыгрыша (например, публичной случайностью drand): любой в сообществе может повторить расчёт и проверить результат, что помогает сохранить доверие тех, кто покупает год за годом."),
        ],
        "dicas": [
            "Выдавайте блоки билетов под запись в списке и отмечайте, какой пожарный взял какой блок и когда вернул деньги.",
            "Напишите на билете контакт команды и срок получения призов, чтобы победители его не упустили.",
            "Публично поблагодарите, в соцсетях или на празднике годовщины, тех, кто дал призы, и опубликуйте результат со ссылкой на розыгрыш.",
        ],
        "fim": "Сервис бесплатный, без регистрации, и не хранит ваши файлы. Можно начинать прямо сейчас.",
    },
    "tr": {
        "titulo": "İtfaiye için çekiliş nasıl yapılır",
        "intro": "Gönüllü itfaiye birliklerinde çekiliş neredeyse bir gelenektir; buna yönetim kurulu veya komutanlık karar verir, bir araç, hortum veya koruyucu ekipman almak için. Çekiliş Oluşturucu ile birliğin armalı ve renkli numaralı biletlerini dakikalar içinde hazırlarsınız: Canva'ya ve program kurmaya gerek yok.",
        "passos": [
            ("Yönetimle neyin eksik olduğuna karar verin", "Yönetim kurulu veya komutanlıkla bu kez paranın ne için kullanılacağına (araç, hortumlar, koruyucu ekipman, yıldönümü şenliği), ödüllere — genellikle itfaiyenin zaten yardım ettiği bölgedeki esnaf ve işletmeler verir —, bilet fiyatına ve çekiliş tarihine, mümkünse birliğin yıldönümüne veya topluluğun zaten bildiği başka bir tarihe denk getirerek karar verin. Satıştan önce belediyeye danışarak çekilişin izin veya bildirim gerektirip gerektirmediğini öğrenin: kurallar çekilişin türüne göre değişir."),
            ("Bileti birliğin renkleriyle giydirin", "Galeriden Bombeiros (veya Solidária) tasarımını seçin ve birliğin adını, paranın ne için olduğunu ve tarihi yazın. Armayı logo olarak ekleyin (PNG veya JPG) ve numaralar için üniformanın veya armanın renklerini — kırmızı ve siyah, ya da birliğin kendi renklerini — seçin. Özel bir şey isterseniz Şablon düzenleyiciyi kullanın."),
            ("Satan her itfaiyeci için bir seri", "«Önek veya seriler» alanına örneğin A-, B-, C- yazın: her itfaiyeci, vardiya ekibi veya mahalle kendi biletlerini (A-0001, B-0001…) ve dosyalarını alır; böylece ev ev satışta kimin en çok sattığı kolayca görülür. «Numaraları atla» ile ayrılmış numaraları, örneğin yönetim için, çıkarın."),
            ("Ev turundan önce zamanında yazdırın", "Kâğıdı (genellikle A4 yeter) ve kesim işaretlerini seçin: program sayfayı kendiliğinden biletlerle doldurur. İtfaiyeciler üniformalarıyla ev ev satmaya çıkmadan birkaç gün önce basın; renkli kâğıt serileri ayırt etmeye yardımcı olur. Biletlerin koçanı vardır, bu yüzden numara iki kez yazılır."),
            ("Topluluğun önünde çekiliş yapın ve hesap verin", "Bilet listesini (CSV) ve satış kontrol sayfasını dışa aktarın, böylece her itfaiyeci veznedarla hesaplaşabilir. Her biletteki doğrulama QR'ını açın — böylece alıcı kodun bu siteden geldiğini (kopyalanmış bir bilet de onu gösterir) doğrulayabilir — ve çekilişi «Çekiliş» sayfasında herkese açık bir çekiliş koduyla (örneğin drand'ın herkese açık rastgeleliği) yapın: topluluktaki herkes hesaplamayı yeniden yapıp sonucu doğrulayabilir; bu da her yıl tekrar satın alanların güvenini korumaya yardımcı olur."),
        ],
        "dicas": [
            "Bilet bloklarını bir listeye imza karşılığı verin ve hangi itfaiyecinin hangi bloğu aldığını, parayı ne zaman getirdiğini not edin.",
            "Bilete birliğin iletişim bilgisini ve ödüllerin alınacağı son tarihi yazın, böylece kazananlar onu kaçırmaz.",
            "Ödül verenlere sosyal medyada veya yıldönümü şenliğinde herkesin önünde teşekkür edin ve sonucu çekiliş bağlantısıyla yayımlayın.",
        ],
        "fim": "Hizmet ücretsizdir, kayıt gerektirmez ve dosyalarınızı saklamaz. Hemen başlayabilirsiniz.",
    },
    "zh": {
        "titulo": "如何为消防队举办抽奖",
        "intro": "在志愿消防队里，抽奖几乎是一种传统：这是消防队为市政预算覆盖不到的开支——一辆车、一套水带、个人防护装备——筹款最直接的办法，通常由消防队自己的理事会或指挥部决定，常常安排在消防队成立纪念日举行。用抽奖券生成器，几分钟就能做出带消防队徽章和队伍颜色的编号奖券：不用 Canva，也不用安装任何软件。",
        "passos": [
            ("和理事会一起定下缺什么", "和理事会或指挥部商定这次这笔钱的用途（车辆、水带、防护装备、纪念日联欢），奖品——常由消防队已经帮助过的本地商店和企业提供——奖券价格和开奖日期，最好安排在消防队纪念日或社区已经熟悉的其他日子。销售前，请向当地主管部门确认抽奖是否需要许可或备案：规则因抽奖类型而异。"),
            ("给奖券穿上消防队的颜色", "在图库中选择“Bombeiros”（或“Solidária”）样式，写上消防队名称、这笔钱的用途和日期。把徽章作为徽标（PNG 或 JPG）加进去，给号码选用和制服或徽章一样的颜色——红黑配色，或消防队自己的颜色。想要定制的话，用模板编辑器。"),
            ("每位出售的消防员一个系列", "在“前缀或系列”中填写例如 A-、B-、C-：每位消防员、每个值班班组或片区都有自己的奖券（A-0001、B-0001……）和文件，这样挨家挨户销售时很容易看出谁卖得最多。在“跳过号码”里剔除预留的号码，比如留给理事会的。"),
            ("在上门走访前及时打印", "选择纸张（通常 A4 就够）和裁切标记：程序会自动把整张纸排满奖券。在消防员穿制服挨家挨户销售前几天打印；彩纸有助于区分不同系列。奖券带存根，所以编号会写两次。"),
            ("在社区面前开奖并公开交代", "导出奖券清单（CSV）和销售管理表，让每位消防员都能和财务核对账目。在每张奖券上启用验证二维码——买家由此能确认代码来自本网站（复制的奖券也会显示同样的代码）——并在“抽奖”页面用公开抽奖码（例如 drand 的公开随机数）开奖：社区里任何人都能重新计算并核实结果，这有助于留住那些年年购买的人的信任。"),
        ],
        "dicas": [
            "按名单登记后再发放奖券本，并记下哪位消防员领走了哪一本，以及何时交回款项。",
            "在奖券上写明消防队的联系方式和领奖截止日期，免得中奖者错过。",
            "在社交媒体上或在纪念日联欢会上公开感谢提供奖品的人，并附上开奖链接公布结果。",
        ],
        "fim": "该服务免费，无需注册，也不会保存您的文件。现在就可以开始。",
    },
    "ja": {
        "titulo": "消防団の抽選会のやり方",
        "intro": "ボランティアの消防団では、抽選会はほとんど恒例行事です。市の予算では出ない費用——車両、ホース一式、個人用の防護装備——を集める、いちばん直接的な方法で、普通は団の役員会や指揮部が決め、多くは団の記念日に合わせて行われます。抽選券ジェネレーターなら、消防団のエンブレムと団の色を使った番号付きの券が数分でできます。Canva もインストールも不要です。",
        "passos": [
            ("役員会で何が足りないか決める", "役員会や指揮部と、今回のお金の使い道（車両、ホース、防護装備、記念日のお祝い）、景品——団が助けたことのある地元の店や企業からの提供が多い——、券の値段、抽選日を話し合いましょう。できれば団の記念日か、地域にすでに知られている別の日に合わせます。販売の前に、自治体などに許可や届け出が必要かを確認してください。ルールは抽選の種類によって異なります。"),
            ("券を団の色で装う", "ギャラリーから「Bombeiros」（または「Solidária」）のデザインを選び、団の名前、お金の使い道、日付を入力します。エンブレムをロゴ（PNG または JPG）として加え、番号の色は制服やエンブレムと同じ色——赤と黒、あるいは団独自の色——を選びましょう。オリジナルにしたいときはテンプレートエディターを使います。"),
            ("販売する団員ごとに1シリーズ", "「接頭辞またはシリーズ」に A-、B-、C- のように入力すると、各団員・当番班・地区ごとに自分の券（A-0001、B-0001…）とファイルを持つので、各家庭を回る訪問販売でも誰が一番売ったかすぐ分かります。「番号をスキップ」で、たとえば役員会用などに取り置く番号を外します。"),
            ("家庭訪問の前に余裕を持って印刷", "用紙（たいていは A4 で十分）と切り取りマークを選ぶと、プログラムが自動で用紙いっぱいに券を並べます。団員が制服姿で各家庭を訪ねて売り歩く数日前に印刷しましょう。色付きの紙を使うとシリーズを区別しやすくなります。券には半券があるので、番号は2回書き込まれます。"),
            ("地域の前で抽選し、報告する", "券の一覧（CSV）と売上管理シートを書き出し、各団員が会計担当と帳尻を合わせられるようにしましょう。各券に検証用 QR を付けておけば、購入者はコードがこのサイトから発行されたことを確認できます（複製した券でも同じ表示になります）。「抽選」ページで、抽選の公開コード（たとえばdrandの公開乱数）を使って抽選すれば、地域の誰でも計算をやり直して結果を確かめられ、毎年買ってくれる人たちの信頼を保つことにつながります。"),
        ],
        "dicas": [
            "券の綴りは名簿と引き換えに渡し、どの団員がどの綴りを持っていき、いつ代金を返したか記録しましょう。",
            "券に団の連絡先と景品の受け取り期限を書いておき、当選者が見逃さないようにしましょう。",
            "景品を提供してくれた方には SNS や記念日のお祝いの場で公にお礼を伝え、結果は抽選ページのリンクと一緒に公表しましょう。",
        ],
        "fim": "このサービスは無料で、登録不要、ファイルも保存しません。今すぐ始められます。",
    },
    "ko": {
        "titulo": "소방대 추첨 행사 하는 방법",
        "intro": "의용소방대에서는 추첨 행사가 거의 전통입니다. 지자체 예산으로 감당하지 못하는 것—차량, 소방 호스 한 세트, 개인 보호 장비—을 마련하는 가장 직접적인 방법이고, 보통 소방대 자체 이사회나 지휘부가 결정하며 흔히 소방대 창립 기념일에 맞춰 엽니다. 추첨권 생성기로 소방대 엠블럼과 소방대 색이 들어간 번호 응모권을 몇 분 만에 만들 수 있습니다. Canva도, 설치할 프로그램도 필요 없습니다.",
        "passos": [
            ("이사회와 함께 무엇이 필요한지 정하세요", "이사회나 지휘부와 이번에 모은 돈을 어디에 쓸지(차량, 소방 호스, 보호 장비, 기념일 축제) 정하세요. 상품(소방대가 이미 도와준 지역 상점과 기업이 주는 경우가 많습니다), 응모권 가격, 추첨일도 함께요. 가능하면 소방대 창립 기념일이나 지역 사회가 이미 알고 있는 다른 날짜에 맞추세요. 판매 전에 지자체에 추첨 행사에 허가나 신고가 필요한지 확인하세요. 규정은 추첨 종류에 따라 다릅니다."),
            ("응모권에 소방대의 색을 입히세요", "갤러리에서 ‘Bombeiros’(또는 ‘Solidária’) 디자인을 고르고 소방대 이름, 돈의 용도, 날짜를 쓰세요. 엠블럼을 로고(PNG 또는 JPG)로 넣고, 번호 색은 제복이나 엠블럼과 같은 색—빨강과 검정, 또는 소방대만의 색—으로 고르세요. 직접 만들고 싶다면 템플릿 편집기를 쓰세요."),
            ("판매하는 소방대원마다 시리즈 하나", "‘접두사 또는 시리즈’에 예를 들어 A-, B-, C-를 입력하세요. 각 대원, 근무조, 지역마다 자기 응모권(A-0001, B-0001…)과 파일을 받아, 집집마다 방문 판매할 때 누가 가장 많이 팔았는지 쉽게 알 수 있습니다. ‘번호 건너뛰기’로 이사회용 등으로 남겨 둘 번호를 빼세요."),
            ("가정 방문 전에 여유 있게 인쇄하세요", "용지(보통 A4면 충분)와 재단선을 고르면 프로그램이 알아서 용지를 응모권으로 채웁니다. 대원들이 제복을 입고 집집마다 방문 판매에 나서기 며칠 전에 인쇄하세요. 색지를 쓰면 시리즈를 구분하기 쉽습니다. 응모권에는 부본이 있어 번호가 두 번 적힙니다."),
            ("지역 사회 앞에서 추첨하고 결과를 알리세요", "응모권 목록(CSV)과 판매 관리표를 내보내 각 대원이 회계 담당과 정산할 수 있게 하세요. 각 응모권에 검증 QR을 켜 두면 구매자가 코드가 이 사이트에서 나왔음을 확인할 수 있습니다(복사한 응모권도 같은 코드를 보여 줍니다). ‘추첨’ 페이지에서 추첨 공개 코드(예: drand의 공개 난수)로 추첨하면 지역 사회의 누구나 계산을 다시 해 보고 결과를 확인할 수 있어, 해마다 다시 사 주는 사람들의 신뢰를 지키는 데 도움이 됩니다."),
        ],
        "dicas": [
            "응모권 묶음은 명단과 맞바꿔 내주고 어느 대원이 어느 묶음을 가져갔는지, 돈을 언제 돌려줬는지 적어 두세요.",
            "응모권에 소방대 연락처와 상품 수령 기한을 적어 두어 당첨자가 놓치지 않게 하세요.",
            "상품을 기부한 분들께 SNS나 기념일 축제에서 공개적으로 감사를 전하고, 결과는 추첨 링크와 함께 알리세요.",
        ],
        "fim": "이 서비스는 무료이고 가입이 필요 없으며 파일을 저장하지 않습니다. 지금 바로 시작할 수 있습니다.",
    },
    "hi": {
        "titulo": "दमकल दल के लिए रैफ़ल कैसे करें",
        "intro": "स्वयंसेवी दमकल दलों में रैफ़ल लगभग एक परंपरा है: यह उस खर्च को पूरा करने का सबसे सीधा तरीका है जो नगर निगम का बजट नहीं देता — एक गाड़ी, पाइपों का एक सेट, व्यक्तिगत सुरक्षा उपकरण — और इसका फ़ैसला अक्सर दल का अपना बोर्ड या कमान करता है, अक्सर दल की वर्षगाँठ पर। रैफ़ल जनरेटर से दल के प्रतीक और रंगों वाले क्रमांकित टिकट कुछ ही मिनटों में बन जाते हैं: न Canva चाहिए, न कुछ इंस्टॉल करना।",
        "passos": [
            ("बोर्ड के साथ तय करें कि क्या चाहिए", "बोर्ड या कमान के साथ तय करें कि इस बार पैसा किस लिए है (गाड़ी, पाइप, सुरक्षा उपकरण, वर्षगाँठ का जश्न), इनाम — जिन्हें अक्सर वे स्थानीय दुकानें और कंपनियाँ देती हैं जिनकी दल पहले मदद कर चुका है —, टिकट की कीमत और ड्रॉ की तारीख़, जो हो सके तो दल की वर्षगाँठ या समुदाय को पहले से पता किसी और तारीख़ पर हो। बेचने से पहले स्थानीय प्रशासन से पूछ लें कि रैफ़ल के लिए अनुमति या सूचना चाहिए या नहीं: नियम रैफ़ल के प्रकार पर निर्भर करते हैं।"),
            ("टिकट को दल के रंग दें", "गैलरी से Bombeiros (या Solidária) डिज़ाइन चुनें और दल का नाम, पैसे का मक़सद और तारीख़ लिखें। प्रतीक को लोगो (PNG या JPG) की तरह जोड़ें और संख्याओं के लिए वही रंग चुनें जो वर्दी या प्रतीक में हैं — लाल और काला, या दल के अपने रंग। कुछ अलग चाहिए तो टेम्पलेट संपादक इस्तेमाल करें।"),
            ("हर बेचने वाले दमकलकर्मी की एक सीरीज़", "«उपसर्ग या सीरीज़» में जैसे A-, B-, C- लिखें: हर दमकलकर्मी, ड्यूटी टीम या इलाक़े को अपने टिकट (A-0001, B-0001…) और अपनी फ़ाइलें मिलती हैं, इससे घर-घर जाकर बेचते समय आसानी से पता चलता है कि किसने सबसे ज़्यादा बेचा। «संख्याएँ छोड़ें» में, जैसे बोर्ड के लिए रखी गई संख्याएँ, निकाल दें।"),
            ("घर-घर जाने से पहले समय पर प्रिंट करें", "काग़ज़ (आमतौर पर A4 काफ़ी है) और कटाई के निशान चुनें: प्रोग्राम ख़ुद पूरी शीट को टिकटों से भर देता है। दमकलकर्मियों के वर्दी पहनकर घर-घर बेचने निकलने से कुछ दिन पहले प्रिंट करें; रंगीन काग़ज़ से सीरीज़ अलग पहचानी जा सकती हैं। टिकटों में पर्ची होती है, इसलिए संख्या दो बार लिखी जाती है।"),
            ("समुदाय के सामने ड्रॉ करें और हिसाब दें", "टिकट सूची (CSV) और बिक्री नियंत्रण शीट निर्यात करें, ताकि हर दमकलकर्मी कोषाध्यक्ष के साथ हिसाब बराबर कर सके। हर टिकट पर सत्यापन QR चालू करें — ताकि ख़रीदार पुष्टि कर सके कि कोड इसी साइट से आया है (नक़ल किया गया टिकट भी यही दिखाता है) — और «ड्रॉ» पेज पर ड्रॉ के सार्वजनिक कोड (जैसे drand की सार्वजनिक यादृच्छिकता) से ड्रॉ करें: समुदाय में कोई भी हिसाब दोबारा करके नतीजा जाँच सकता है, जिससे साल-दर-साल ख़रीदने वालों का भरोसा बना रहता है।"),
        ],
        "dicas": [
            "टिकट-बंडल सूची में दर्ज करके ही दें और लिखें कि कौन-सा दमकलकर्मी कौन-सा बंडल ले गया और पैसे कब लौटाए।",
            "टिकट पर दल का संपर्क और इनाम लेने की आख़िरी तारीख़ लिखें, ताकि जीतने वाले उसे न चूकें।",
            "इनाम देने वालों का सोशल मीडिया पर या वर्षगाँठ के जश्न में सबके सामने धन्यवाद करें, और नतीजा ड्रॉ के लिंक के साथ प्रकाशित करें।",
        ],
        "fim": "सेवा मुफ़्त है, रजिस्ट्रेशन नहीं चाहिए, और यह आपकी फ़ाइलें सहेजती नहीं। आप अभी शुरू कर सकते हैं।",
    },
}
