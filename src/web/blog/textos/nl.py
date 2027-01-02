ARTIGOS = {
    "passos": {
        "titulo": "Genummerde loten voor een loterij maken in 4 stappen",
        "resumo": "Complete gids voor de generator: sjabloon uploaden, nummers kiezen, de pdf maken, verkopen bijhouden en de winnaar trekken, zonder account.",
        "seccoes": [
            {"titulo": "Voordat je begint", "paragrafos": [
                "Een loterij bestaat uit drie klussen: de loten maken, bijhouden wie welk nummer heeft en de winnaar trekken zonder ruzie. Dit artikel volgt die volgorde, met een voorbeeld dat je kunt overnemen: een vereniging die 1000 loten wil voor het zomerfeest.",
                "Je hebt een computer of telefoon met een browser nodig. Een account is niet nodig. Vraag de vergunning voor een loterij aan bij de lokale overheid, want de regels verschillen per land. Controleer dit voordat je het eerste lot verkoopt.",
                "Als je je eigen ontwerp gebruikt, bereid dan twee bestanden voor: het sjabloon van het lot als pdf en een tweede bestand met de cijfers 0 tot en met 9 in hetzelfde lettertype. Heb je geen ontwerp, dan staan er op de site {desenhos} kant-en-klare ontwerpen.",
            ]},
            {"titulo": "Stap 1: het sjabloon van het lot", "paragrafos": [
                "Open de pagina {criar:om loterijen te maken}. Typ in Canva, of in een ander programma, het voorbeeldnummer 0001 op de strook en op het hoofdgedeelte van het lot, en exporteer naar pdf. Het nummer moet tekst zijn, geen afbeelding. Alleen de eerste pagina wordt gebruikt.",
                "Je kunt een los lot uploaden of een vel dat al is ingedeeld met 0001, 0002, 0003 enzovoort. Heeft het sjabloon één lot, dan vult de generator het vel met zoveel kopieën als erop passen en laat hij de velden {t:lay_papel}, {t:lay_margem} en {t:lay_por_folha} zien. Passen er meer dan 24 op, dan waarschuwt hij dat ze klein en lastig te knippen worden.",
                "Zonder ontwerp heb je in deze stap twee opties: de galerij met {modelos:kant-en-klare sjablonen} of de {editor}. In beide gevallen zijn de cijfers al geregeld en kun je stap 2 overslaan.",
            ]},
            {"titulo": "Stap 2: het lettertype van de nummers", "paragrafos": [
                "De generator schrijft de nummers in hetzelfde lettertype als je ontwerp, dus hij moet alle tien de cijfers zien. Het beste is een pdf met de tekst 0123456789, in hetzelfde lettertype en gewicht, omdat het resultaat dan op elk formaat scherp blijft. Een png of jpg werkt ook, met de cijfers op één rij en een klein tussenruimte. Elk bestand mag maximaal {upload_mb} MB zijn.",
                "Zodra je de twee bestanden hebt geüpload, laat de analyse zien hoeveel loten er per pagina gevonden zijn en welke voorbeeldnummers zijn gelezen. Vindt hij 0001 niet, controleer dan of het nummer in je ontwerp tekst is.",
            ]},
            {"titulo": "Stap 3: de nummers", "paragrafos": [
                "Voor het voorbeeld van de vereniging vul je 1 in bij {t:de} en 1000 bij {t:ate}. Het veld {t:algarismos} bepaalt het aantal cijfers: bij 4 begint het eerste lot met 0001. Wil je losse boekjes verkopen, zet dan een voorvoegsel in {t:web_prefixos}: A- geeft A-0001. Bij A- en B- herhaalt elke reeks het bereik en krijgt ze eigen pdf’s. Via {t:web_saltar} kun je nummers overslaan, bijvoorbeeld 13, 100-110.",
                "Snijd je de vellen met een snijmachine, zet dan {t:web_marcas} aan. Vul je de prijs in bij {t:web_preco_cada}, dan toont de site wat de loterij oplevert als alles verkocht wordt. Met 1000 loten van 2 euro is dat 2000 euro, vóór de kosten.",
                "Er zijn twee manieren om het resultaat te ontvangen. {t:modo_varios} verdeelt het werk over bestanden met een maximaal aantal nummers, dat een veelvoud moet zijn van de loten per vel. {t:modo_unico} zet alles in één bestand.",
            ]},
            {"titulo": "Stap 4: genereren en printen", "paragrafos": [
                "Vul de {t:nome_ficheiros} in, die verplicht is. Klik op {t:previa} om het eerste vel met echte nummers te zien en het lettertype, het formaat en de positie te controleren. Klik daarna op {t:gerar}. Elke pdf wordt aan het eind gecontroleerd, pagina voor pagina en nummer voor nummer.",
                "Bij één bestand download je een pdf. Bij meerdere bestanden download je een zip met alles. De namen volgen wat je hebt ingevuld, met het bereik erbij, bijvoorbeeld “Zomerfeest - 0001 - 0300.pdf”. Kies bij het printen “Werkelijke grootte” of 100 %, nooit “Aanpassen aan pagina”, anders veranderen de loten van formaat.",
            ]},
            {"titulo": "Verkopen bijhouden", "paragrafos": [
                "Nummeren is maar de helft van het werk. {t:web_exportar_csv} geeft een bestand dat je in Excel of Calc opent, met één regel per lot en lege kolommen voor naam, contact en betaling. {t:web_folha_controlo} geeft hetzelfde als pdf, om af te drukken en met de hand in te vullen bij een kraam zonder laptop.",
                "Met {t:web_copiar_ligacao} kopieer je een adres met de nummers en opties die je hebt gekozen. Het bevat je sjabloon en de cijfers niet: wie het opent, moet de bestanden zelf uploaden. Handig om instellingen aan een collega door te geven of om ze niet opnieuw te hoeven intypen.",
            ]},
            {"titulo": "De trekking en de andere hulpmiddelen", "paragrafos": [
                "Gebruik na afloop van de verkoop de pagina van de {sorteio:trekking}. Vul het eerste en het laatste nummer in, haal de niet-verkochte nummers eruit en gebruik een openbare code die niemand beheert. Iedereen kan de berekening herhalen en de uitslag controleren.",
                "Rond de loterij zijn er meer hulpmiddelen: de {calculadora} om de prijs vast te stellen, de {cartaz} om hem aan te kondigen, de {precario} voor de eetkraam en de {calendario}. De site is beschikbaar in {n_linguas} talen. Leer je liever met plaatjes, volg dan de {tutorial:stapsgewijze tutorial}.",
            ]},
            {"titulo": "Checklist voor de drukdag", "paragrafos": ["Neem vijf minuten voordat je alles naar de printer stuurt om dit na te lopen:"], "lista": [
                "Vergunning of melding geregeld, als die nodig is.",
                "Datum van de trekking, prijzen en contact zichtbaar op het lot.",
                "Voorbeeld gecontroleerd, met de cijfers in het juiste lettertype.",
                "Eén proefvel afgedrukt op 100 % en gemeten met een liniaal.",
                "CSV-lijst of controleblad gedownload.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Een loterijlot ontwerpen zonder software",
        "resumo": "Geen Canva? Maak je lot in de editor van de site: teksten, vormen, strook en nummer. Begin leeg of met een voorbeeld en maak de genummerde pdf.",
        "seccoes": [
            {"titulo": "Wanneer de editor de juiste keuze is", "paragrafos": [
                "De {editor} is bedoeld voor wie binnen een paar dagen een lot nodig heeft en geen ontwerpprogramma wil leren. Je werkt in de browser, met muis of vinger, en het resultaat gaat direct als jouw sjabloon naar de generator.",
                "Heb je al een Canva-ontwerp dat je bevalt, dan heb je de editor niet nodig: exporteer het als pdf en upload het. Wil je alleen de titel en de prijzen in een kant-en-klare opmaak zetten, dan is de galerij met {modelos:kant-en-klare sjablonen} sneller. De editor zit daar tussenin: je zet elk element waar je wilt, zonder iets te installeren.",
            ]},
            {"titulo": "Leeg beginnen of met een voorbeeld", "paragrafos": [
                "De knop {t:web_editor_modelo} zet een compleet lot op het scherm: naam en plaats van de vereniging, titel, twee prijzen, de datum van de trekking, het nummer op zijn plek en een strook voor wie verkoopt. Het zijn voorbeeldteksten om te vervangen. Voor de meeste loterijen is het makkelijker dit lot aan te passen dan helemaal opnieuw te beginnen.",
                "Wil je liever leeg beginnen, dan zijn er maar een paar bouwstenen, en die zijn genoeg:",
            ], "lista": [
                "{t:web_editor_texto}, met grootte, kleur, vet en uitlijning.",
                "{t:web_editor_retangulo}, voor kaders en kleurbanden.",
                "{t:web_editor_linha}, bijvoorbeeld om aan te geven waar de strook wordt afgescheurd.",
                "{t:web_editor_numero}, het voorbeeldnummer dat de generator gaat vervangen.",
                "{t:web_editor_imagem}, voor een logo, als png of jpg van maximaal 1 MB.",
            ]},
            {"titulo": "Het nummer en de strook", "paragrafos": [
                "Er is één regel die je moet onthouden. Het nummer 0001 komt één keer voor, of twee keer als het lot een strook heeft. Met een strook staat hetzelfde nummer aan beide kanten: de ene helft blijft bij de verkoper, de andere gaat mee met de koper. Op de dag van de trekking los je daarmee de twijfel op.",
                "Andere teksten mogen geen reeksen als 0123 bevatten, want de generator zou die voor het lotnummer houden. Datums zijn geen probleem. In een telefoonnummer wordt een losse groep die met een nul begint, zoals de 000 in “06 000 123 45”, geweigerd: schrijf het nummer zonder spaties.",
            ]},
            {"titulo": "De onderdelen schikken", "paragrafos": [
                "Sleep elk onderdeel naar zijn plek. Staat er iets achter een rechthoek, gebruik dan {t:web_editor_frente}. Om een prijsregel te herhalen, gebruik je {t:web_editor_duplicar} en verander je alleen de tekst. Als je iets verkeerd doet, zijn er {t:web_editor_desfazer} en {t:web_editor_refazer}. Je kunt ook de achtergrondkleur kiezen, een tekst 90 graden draaien (handig op een smalle strook) en het formaat van het lot wijzigen.",
                "Een praktische tip: weinig kleuren en grote letters. Een loterijlot wordt in de hand gelezen, vaak haastig. Zet de hoofdprijs in de kijker, zorg dat de datum goed zichtbaar is en laat ruimte rond het nummer.",
            ]},
            {"titulo": "Doorgeven aan de generator", "paragrafos": [
                "Als je tevreden bent, klik je op {t:web_galeria_usar}. De opmaak wordt je sjabloon, de cijfers zijn klaar en je hoeft alleen nog {criar:de nummers te kiezen}. Vanaf daar werkt het als elke andere loterij: bereik, optioneel voorvoegsel, snijmarkeringen, voorbeeld en pdf.",
                "Stel dat een klas 200 loten wil. Je ontwerpt het lot met strook, kiest 1 tot 200, controleert het vel in het voorbeeld en genereert. Passen er 5 loten op een vel, dan print je 40 vellen. Passen er 8, dan print je 25.",
                "Voordat je alles print, print je het eerste vel op 100 %, knip je één lot uit en kijk je of het formaat goed voelt en de kleine tekst leesbaar is. Dat is het moment om terug te gaan naar de editor, niet nadat je alle 40 vellen hebt geknipt.",
            ]},
            {"titulo": "Wat op een lot moet", "paragrafos": [
                "De editor dwingt je tot niets, dus houd tijdens het ontwerpen een lijstje bij de hand. Op het deel dat de koper meeneemt, zet je wie de organisatie is, de titel van de loterij, de prijs, de prijzen, de datum, het tijdstip en de plaats van de trekking, en het nummer. Heeft de vergunning een nummer, zet dat er dan ook op; vraag bij de lokale overheid na wat het lot moet vermelden.",
                "Op de strook zijn het nummer en een witte ruimte om met de hand de naam en het contact van de koper in te vullen het belangrijkst. Teken daarvoor twee lange lijnen. Houd een marge tussen de teksten en de rand, zodat een wat scheve snede geen letters afsnijdt.",
            ]},
            {"titulo": "Het ontwerp bewaren voor later", "paragrafos": [
                "Waar de dienst dat toestaat, kopieert de knop {t:web_editor_partilhar} een link naar je ontwerp. Het blijft 90 dagen bewaard, zonder de afbeeldingen, en iedereen met de link kan het openen. Zet er dus geen persoonlijke gegevens in. Het is een goede manier om een collega de teksten te laten nalezen.",
                "Gaat het om een grote oplage, lees dan ook de {graficas:gids voor drukken bij een drukkerij}: een paar controles op marges en snede kunnen een herdruk voorkomen.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Kant-en-klare loterijsjablonen, zonder Canva",
        "resumo": "In de generator staan {desenhos} loterijontwerpen met strook klaar. Kies er één, vul titel, prijzen en datum in en haal een genummerde pdf om te printen.",
        "seccoes": [
            {"titulo": "Een af ontwerp, niets om te exporteren", "paragrafos": [
                "Een lot helemaal zelf maken kost tijd, en de strook goed krijgen kost nog meer. Daarom bevat de generator {desenhos} originele ontwerpen, al met strook en het nummer op de juiste plek. Je hebt geen Canva nodig, geen geëxporteerde pdf en geen bestand met cijfers: de galerij regelt het.",
                "Er zijn ontwerpen voor Kerstmis, Pasen, carnaval, zomerfeesten en oogstfeesten, andere voor scholen, de brandweer en voetbal, en enkele neutralere, zoals Gala of Minimalista. Je kunt ze allemaal bekijken op de pagina met {modelos:loterijsjablonen}.",
            ]},
            {"titulo": "De galerij openen en kiezen", "paragrafos": [
                "Klik in de {criar:generator om loterijen te maken} op {t:web_galeria}. Blader door de ontwerpen en kies degene die bij de gelegenheid past. Denk ook aan je printer: lichte achtergronden gebruiken minder inkt, en bij zwart-wit houdt een ontwerp met veel contrast het beter.",
            ]},
            {"titulo": "Je gegevens invullen", "paragrafos": ["Elk ontwerp vraagt maar om een paar dingen:"], "lista": [
                "{t:web_galeria_titulo}: bijvoorbeeld “Kerstloterij”.",
                "{t:web_galeria_organizacao}: de vereniging, de klas of de parochie.",
                "{t:web_galeria_premios}: van 3 tot 10 vakjes, afhankelijk van je keuze bij {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: gekozen in de kalender of met de hand ingevoerd.",
                "De prijs van het lot en het nummer van de vergunning, als je die afgedrukt wilt hebben.",
            ]},
            {"titulo": "Datum, prijzen en letters", "paragrafos": [
                "De datum kan in het datumformaat van je taal staan, met een tekst ervoor, zoals “Trekking op”. Alle prijzen krijgen dezelfde lettergrootte, die kleiner wordt als er veel zijn of ze lang zijn. Houd het dus kort: “Kerstmand” leest beter dan een hele zin. De teksten kunnen in het Latijnse, Griekse of Cyrillische alfabet, en ook in Chinees, Japans of Koreaans. In het Hindi, Arabisch of Hebreeuws verschijnt een waarschuwing, omdat de ontwerpen die letters niet hebben.",
                "Het nummer van de vergunning is optioneel en wordt klein afgedrukt. De site controleert het niet: vraag de lokale overheid wat het lot moet vermelden.",
            ]},
            {"titulo": "Hoeveel loten per vel", "paragrafos": [
                "Bij {t:web_galeria_tamanho} zijn er drie keuzes. Met 5 per A4-vel is elk lot ongeveer 189 bij 54 mm, ruim genoeg om een naam en telefoonnummer op het lot te schrijven. Met 8 zijn ze ongeveer 98 bij 70 mm en met 10 ongeveer 98 bij 56 mm, wat papier bespaart.",
                "Voor 500 loten betekent dat: 100 vellen bij 5 per vel, 63 bij 8 en 50 bij 10. Bij een kleine loterij maakt het weinig uit; bij een grote is het de moeite van het nadenken waard.",
                "Een detail als je 8 per vel kiest: het maximale aantal nummers per bestand moet een veelvoud van 8 zijn, en de gebruikelijke waarde, 300, is dat niet. De site waarschuwt daarvoor en stelt 296 voor.",
            ]},
            {"titulo": "Van ontwerp naar pdf", "paragrafos": [
                "Bekijk het voorbeeld en klik, als alles klopt, op {t:web_galeria_usar}. Het ontwerp wordt je lot, precies alsof je een eigen pdf had geüpload. Kies daarna {t:de} en {t:ate}, een voorvoegsel als je per boekje verkoopt, {t:web_marcas} als je met de hand snijdt, de bestandsnaam en {t:gerar}.",
                "Laat je de tekstvelden leeg, dan vraagt de site of je de voorbeeldtekst wilt gebruiken. Lees die vraag goed: niemand wil 500 loten met verzonnen prijzen laten drukken.",
                "Print op “Werkelijke grootte” of 100 %. Voor loten die in een zak gaan, houdt papier van 160 g/m² beter stand dan gewoon papier; controleer wat je printer aankan.",
            ]},
            {"titulo": "Een voorbeeld van begin tot eind", "paragrafos": [
                "Het comité van een buurtfeest wil 400 loten verkopen voor 1 euro, met een mand, een ham en een fles wijn als prijzen. Het opent de galerij, kiest Arraial, vult de titel en de naam van het comité in, de drie prijzen, de datum van de laatste feestdag en de prijs. Het kiest 5 loten per vel.",
                "Na het gebruik van het ontwerp vraagt het de nummers 1 tot 400 op, zet het de snijmarkeringen aan en noemt het de bestanden “Arraial”. Er komen 80 vellen uit in twee pdf’s, de eerste met 300 nummers en de tweede met 100, in een zip. Het print, snijdt één vel tegelijk en geeft elke verkoper een boekje van 20 loten, en op het controleblad wordt genoteerd wie welk boekje heeft.",
            ]},
            {"titulo": "Als de galerij niet genoeg is", "paragrafos": [
                "Met de kant-en-klare ontwerpen kun je de tekst, de kleur van de nummers en een logo veranderen, maar de onderdelen niet verplaatsen. Heb je dat nodig, gebruik dan de {editor} om je eigen ontwerp te maken, of maak het in het programma van je keuze en upload de pdf.",
                "Als de loten klaar zijn, helpt een {cartaz} met dezelfde prijzen en dezelfde datum om ze te verkopen.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Duizenden loten nummeren zonder pagina’s te kopiëren",
        "resumo": "Zo nummer je 5000 loten of meer: aparte bestanden, het aantal vellen, reeksen voor verkopers, snijden, verkoop bijhouden en drukkerij.",
        "seccoes": [
            {"titulo": "Het probleem van grote loterijen", "paragrafos": [
                "Bij vijftig loten kun je de nummers nog met de hand schrijven. Bij 5000 kost het uren om pagina’s in een ontwerpprogramma te dupliceren en nummer voor nummer te wijzigen, en één moment van onoplettendheid is genoeg voor twee identieke loten. Op de dag van de trekking is het ergste wat kan gebeuren dat twee mensen eigenaar zijn van hetzelfde nummer.",
                "De generator doet het omgekeerd: hij tekent het lot één keer en zet elk nummer op zijn plek. Hij verwerkt tot {max_numeros} nummers per aanvraag.",
            ]},
            {"titulo": "De opdracht voorbereiden", "paragrafos": [
                "Upload in de {criar:generator om loterijen te maken} het sjabloon als pdf en het bestand met de cijfers, of kies een ontwerp uit de galerij. Vul daarna 1 in bij {t:de} en 5000 bij {t:ate}. Controleer {t:algarismos}: bij 4 begint het eerste lot met 0001 en eindigt het laatste op 5000. Wil je vijf cijfers op elk lot, vul dan 5 in.",
                "Voordat je genereert, laat de samenvatting onder de velden zien hoeveel nummers, pdf’s en vellen er komen. Dat is de plek om een extra nul op te merken.",
            ]},
            {"titulo": "Hoeveel vellen en bestanden", "paragrafos": [
                "Het aantal vellen hangt af van hoeveel loten er op elk vel passen. Voor 5000 loten:",
            ], "lista": [
                "5 per vel: 1000 vellen.",
                "8 per vel: 625 vellen.",
                "10 per vel: 500 vellen.",
            ]},
            {"titulo": "Waarom er meerdere pdf’s komen", "paragrafos": [
                "Standaard is {t:modo_varios} geselecteerd, met maximaal 300 nummers per bestand. Bij 5000 loten en 5 per vel komen er 17 bestanden: zestien met 300 nummers en een laatste met de laatste 200, van 4801 tot 5000. De nummering loopt door van het ene bestand naar het volgende, en alles wordt in één zip gedownload.",
                "Kleine bestanden zijn handig: geef er één aan elke vrijwilliger, print alleen opnieuw de vellen die vastliepen in de printer en open elk bestand zonder te wachten. Verkiest de drukkerij één document, kies dan {t:modo_unico}. Het maximum per bestand moet een veelvoud zijn van de loten per vel; als dat niet zo is, zegt de site dat en stelt hij een waarde voor.",
                "Qua tijd: bij onze metingen op de huidige hosting waren 5000 nummers na een tiental seconden klaar. Het kan langer duren, omdat de server maar één generatie tegelijk doet en er misschien iemand vóór je staat.",
            ]},
            {"titulo": "Reeksen voor meerdere verkopers", "paragrafos": [
                "Typ bij {t:web_prefixos} bijvoorbeeld A-, B-, C-. Elke reeks herhaalt het bereik en heeft eigen pdf’s: A-0001, B-0001, C-0001. Let op met de rekensom: drie reeksen van 1 tot 1000 zijn 3000 loten. Het voorvoegsel accepteert letters, spatie, punt, koppelteken en schuine streep, tot 6 tekens, zonder cijfers.",
                "Wil je liever één doorlopende nummering, laat het voorvoegsel dan weg en verdeel bereiken: 1 tot 100 aan de ene persoon, 101 tot 200 aan de volgende. De trekking wordt daarna eenvoudiger.",
            ]},
            {"titulo": "Snijden zonder door elkaar te halen", "paragrafos": [
                "Zet {t:web_marcas} aan als je sjabloon uit één lot bestaat: de generator zet de loten uit elkaar en tekent korte streepjes in de marges voor de snijmachine. Er is minstens 3 mm marge nodig.",
                "De nummers volgen de leesvolgorde van elk vel: het eerste heeft 0001 tot 0005, het tweede 0006 tot 0010. Snijd je een hele stapel tegelijk, dan heeft elke stapel nummers met tussenpozen van vijf. Voor opeenvolgende boekjes snijd je één vel tegelijk, of reken je op de tijd om de stapels weer in de juiste volgorde te leggen.",
            ]},
            {"titulo": "Een proefvel bespaart een hele stapel papier", "paragrafos": [
                "Print voordat je honderden vellen maakt het eerste en het laatste vel. Meet een lot, knip het uit, lees het nummer op de strook en op het hoofdgedeelte en kijk of de printer niets vlak bij de rand heeft afgesneden. Controleer ook of het laatste bestand eindigt op het nummer dat je had gevraagd.",
                "Bewaar de zip tot de trekking. Wordt een pakketje nat of kwijt, dan print je alleen het bestand van dat bereik opnieuw, zonder alles opnieuw te genereren en zonder dubbele nummers.",
            ]},
            {"titulo": "Controleren en naar de drukkerij", "paragrafos": [
                "Download de lijst met {t:web_exportar_csv} en het {t:web_folha_controlo}, dat 36 loten per pagina bevat. Met reeksen en overgeslagen nummers volgen beide dezelfde opdracht.",
                "Voor een drukkerij maakt de knop {t:web_ficha_descarregar} een besteloverzicht dat je invult en met de pdf’s meestuurt. De nummering zit er al in: zeg erbij dat ze niet opnieuw moeten nummeren. Vraag om een proef en controleer of ze op 100 % printen.",
                "Wie veel sets maakt vanuit een eigen programma, kan de {api:openbare API} gebruiken.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Loterijen met het logo en de kleuren van je club",
        "resumo": "Zet het logo op elk lot, verander de kleur van de nummers en onderscheid reeksen op kleur. Werkt met sjablonen uit Canva, de galerij of de editor.",
        "seccoes": [
            {"titulo": "Waarom het de moeite waard is", "paragrafos": [
                "In een klein dorp kunnen in dezelfde week drie loterijen rondgaan. Een lot met het clubembleem en de kleuren van de club herken je nog voordat je het nummer leest, en het geeft kopers meer vertrouwen.",
                "Je hoeft daarvoor je ontwerp niet opnieuw te maken. De generator legt kleur en logo over het sjabloon dat je al hebt, zonder de positie van de nummers te verschuiven. Het sjabloon kan uit Canva komen, uit de galerij of uit de {editor}.",
            ]},
            {"titulo": "De kleur van de nummers", "paragrafos": [
                "In de stap van de nummers staat het veld {t:web_cor_numeros}. Kies een kleur en alle nummers worden in die kleur afgedrukt in plaats van in de oorspronkelijke. Dat werkt met elk sjabloon, ook met vellen die al zijn ingedeeld.",
                "Kies een donkere tint. Geel of lichtoranje op wit is slecht leesbaar, zeker ’s avonds op een feest. Is de clubkleur licht, gebruik die dan in het ontwerp en houd de nummers donker.",
            ]},
            {"titulo": "Het logo", "paragrafos": [
                "Het veld {t:web_logotipo} verschijnt als het sjabloon uit één lot bestaat dat op het vel herhaald wordt. Dat is het geval bij de ontwerpen uit de galerij, bij de editor en bij veel Canva-sjablonen. Het accepteert png of jpg tot 2 MB, en png behoudt de transparantie, dus een embleem zonder achtergrond ziet er beter uit.",
                "Onder {t:web_logo_posicao} zoekt de optie {t:web_precario_auto} een plek waar het embleem het nummer niet afdekt; je kunt ook een hoek kiezen. Stel het formaat in bij {t:web_logo_tamanho}, tussen 10 % en 40 % van de hoogte van het lot. Het logo komt op alle loten, niet alleen op het eerste.",
                "Heeft je pdf al meerdere loten per pagina, dan verschijnt het veld niet. Zet in dat geval het embleem in het ontwerp voordat je exporteert, of exporteer één lot en laat de generator het vel samenstellen.",
            ]},
            {"titulo": "Een kleur per reeks", "paragrafos": [
                "Verkoop je verschillende boekjes, typ dan de voorvoegsels bij {t:web_prefixos}, bijvoorbeeld A- en B-, en zet {t:web_cor_serie} aan. Elke reeks krijgt zijn kleur in het voorvoegsel en in de cijfers. In dat geval wint de kleur van de reeks van de kleur van de nummers.",
                "Dat is nuttig om loten voor volwassenen en kinderen te onderscheiden, twee afdelingen van de club of twee trekkingen op dezelfde dag. Wie aan de kraam staat, ziet meteen bij welke reeks de strook in zijn hand hoort.",
            ]},
            {"titulo": "Controleren voordat je print", "paragrafos": [
                "Klik na elke wijziging op {t:previa}. Controleer of het embleem het nummer, de prijs of de datum niet afdekt. Als het een nummer afdekt, waarschuwt de site je; kies een andere hoek of maak het kleiner. Een klein beeld dat je vergroot wordt op papier wazig, dus gebruik het originele bestand en geen screenshot van sociale media.",
                "Print je in zwart-wit, denk dan aan het resultaat: twee verschillende kleuren kunnen dezelfde grijstint worden. Vertrouw in dat geval op het voorvoegsel, niet op de kleur, om de reeksen te onderscheiden.",
            ]},
            {"titulo": "Drie voorbeelden", "paragrafos": [
                "Een voetbalclub met blauwe shirts kiest een licht ontwerp uit de galerij, donkerblauwe nummers en het embleem rechtsboven. Dat zijn 800 loten, 160 vellen bij 5 per vel, allemaal met dezelfde uitstraling.",
                "Een school verkoopt loten voor het feest en voor de schoolreis. Ze gebruiken hetzelfde sjabloon, de voorvoegsels F- en P-, een kleur per reeks en het logo van de oudervereniging. Aan de kraam verwart niemand de boekjes, en het geld van elk onderdeel wordt apart geteld.",
                "Een parochie heeft het ontwerp al klaar in Canva, met het glas-in-loodraam van de kerk. Ze willen niets aan het ontwerp veranderen: ze kiezen alleen een donkerrood voor de nummers, passend bij de titel, en genereren.",
            ]},
            {"titulo": "Wat bewaard blijft", "paragrafos": [
                "Het logo dient om te genereren en volgt dezelfde regels als de andere bestanden van de sessie: het verdwijnt van de server bij {t:limpar} of na {min} minuten zonder activiteit. De gekopieerde link bevat de gekozen kleur, maar nooit het logo.",
                "Er is ook een optioneel vakje, {t:web_assinatura}, dat standaard uit staat. Wil je een lot met alleen de naam van de club, laat het dan zo.",
                "Om de loterij met hetzelfde beeld aan te kondigen, maak je een {cartaz} en gebruik je daar ook het embleem, zodat mensen het meteen herkennen. Daarna {criar:maak je de loten}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Welke prijs voor de loterij? Reken eerst na",
        "resumo": "Bereken opbrengst, winst en de loten die nodig zijn om de kosten te dekken voordat je print, met voorbeelden en een marge voor niet-verkochte loten.",
        "seccoes": [
            {"titulo": "De vraag die je overslaat", "paragrafos": [
                "Je kiest een prijs, zegt “we verkopen voor 2 euro” en laat de loten drukken. Pas aan het eind blijkt dat je bijna alles moest verkopen om de prijs te betalen. De {calculadora} antwoordt vooraf: hoeveel loten moet je verkopen om geen geld te verliezen en wat er overblijft als het goed gaat.",
                "Alles wordt in je browser berekend. Geen van die getallen wordt naar de server gestuurd, en je kunt de valuta kiezen.",
            ]},
            {"titulo": "Wat je invult", "paragrafos": [
                "Er zijn vijf velden:",
            ], "lista": [
                "{t:web_calc_custo_premios}: wat je voor de prijzen betaalt. Geschonken prijzen tellen als nul.",
                "{t:web_calc_outros_custos}: drukwerk, papier, vergunning, huur van de kraam.",
                "{t:web_calc_preco_bilhete}: de prijs die je in gedachten hebt.",
                "{t:web_calc_n_bilhetes}: hoeveel je te koop aanbiedt.",
                "{t:web_calc_percentagem}: welk deel je denkt te verkopen.",
            ]},
            {"titulo": "Een voorbeeld met getallen", "paragrafos": [
                "Een vereniging besteedt 250 euro aan prijzen en 50 euro aan drukwerk en vergunning. Ze rekent op 500 loten van 2 euro. De kosten zijn 300 euro. Als alles verkocht wordt, is de opbrengst 1000 euro en de winst 700 euro. Slechts 150 loten dekken de kosten.",
                "Nu de voorzichtige versie. Bij 70 % verkocht zijn dat 350 loten, 700 euro opbrengst en 400 euro winst. Dit is het getal waarmee je moet rekenen als je iets belooft, zoals nieuwe shirts of een uitje. Al het andere is een meevaller.",
            ]},
            {"titulo": "Als de rekensom niet klopt", "paragrafos": [
                "Nog een voorbeeld: 600 euro aan prijzen, 50 euro aan andere kosten en 500 loten van 1 euro. Als alles verkocht wordt, komt er 500 euro binnen en gaat er 650 euro uit. De rekenmachine waarschuwt voor het verlies, in plaats van een negatief getal onopgemerkt te laten. Om de kosten te dekken zou je 650 loten nodig hebben, meer dan er zijn.",
                "Er zijn drie uitwegen: de prijs naar 2 euro verhogen (325 loten zijn dan genoeg), de kosten van de prijzen verlagen of de winkels in de buurt vragen om de prijzen te schenken. Probeer elke optie; de uitkomsten veranderen terwijl je typt.",
            ]},
            {"titulo": "De prijs kiezen", "paragrafos": [
                "De juiste prijs is de prijs die mensen daar zonder veel nadenken betalen. Een euro verkoopt snel, maar vraagt veel mensen. Vijf euro vraagt om een prijs die je ziet. Denk ook aan het wisselgeld: ronde prijzen voorkomen gedoe aan de kraam.",
                "Voor het aantal loten tel je verkopers en tijd. Tien mensen die elk 40 loten verkopen zijn 400, niet 2000. Te veel printen kost papier en laat meer nummers over zonder eigenaar bij de trekking.",
            ]},
            {"titulo": "De kosten die je vergeet", "paragrafos": [
                "Rekensommen lopen bijna altijd aan de lage kant mis. Denk naast de prijzen aan papier en inkt of de rekening van de drukkerij, aan de vergunning of melding, als die verplicht is, en aan eventuele betaalkosten. Tel alles op bij {t:web_calc_outros_custos}.",
                "Een geschonken prijs kost niets, maar spreek af wie hem overhandigt en tot wanneer. Valt de schenking weg, dan moet de vereniging hem kopen; reken daarom een tweede keer met dat bedrag erbij.",
                "Vergelijk ook een paar scenario’s voordat je beslist. Met de 300 euro aan kosten uit het voorbeeld blijven er bij 500 loten van 1 euro die voor 70 % verkocht worden 50 euro over. Bij 2 euro en hetzelfde percentage blijft er 400 euro over. Denk je dat je bij 2 euro maar de helft verkoopt, dan blijft er 200 euro over, nog altijd vier keer zoveel.",
            ]},
            {"titulo": "Na de verkoop: het geld controleren", "paragrafos": [
                "Op dezelfde pagina vergelijkt het gedeelte {t:web_reconciliar_titulo} het ingeleverde geld met wat je verwacht. Vul de prijs in, hoeveel loten de persoon heeft verkocht en hoeveel hij heeft ingeleverd. Heeft iemand 40 loten van 2 euro verkocht, dan verwacht je 80 euro; levert hij 76 euro in, dan ontbreken er 4.",
                "Doe dit verkoper voor verkoper, op het moment van inleveren. Dan hoef je het verschil niet aan het eind te zoeken, wanneer niemand zich het meer herinnert.",
            ]},
            {"titulo": "Van de rekenmachine naar de loten", "paragrafos": [
                "Als de getallen kloppen, brengt de knop om loten te maken je naar de {criar:generator} met het bereik al ingevuld. Daar zie je, als je {t:web_preco_cada} invult, opnieuw wat de loterij oplevert.",
                "De rekenmachine houdt geen rekening met belasting en kent de regels van je gemeente niet. Praat bij een grote loterij met degene die de boeken van de vereniging doet en controleer de vergunning.",
                "Bewaar de getallen die je gebruikt hebt bij het verslag of de boeken. Volgend jaar weet je wat je hebt uitgegeven, hoeveel loten je te koop hebt aangeboden en hoeveel je er echt hebt verkocht, en wordt het percentage geen gok meer. Heb je het eerste jaar 310 van de 500 verkocht, begin dan het tweede jaar met 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Verificatie-QR-code op elk loterijlot",
        "resumo": "Wat de QR-code van de generator bevestigt bij het scannen, wat niet, hoe je hem aanzet en hoe je gedoe bij de deur en bij de trekking voorkomt.",
        "seccoes": [
            {"titulo": "Wat het is", "paragrafos": [
                "De generator kan in een hoek van elk lot een QR-code zetten. Elke code is anders en ondertekend: hij combineert de loterij, de reeks en het nummer. Wie hem scant met de camera van zijn telefoon, opent een eenvoudige pagina die laat zien bij welke loterij en welk nummer hij hoort, en of de code geldig is.",
                "Als iemand een nummer verzint of de inhoud van de code wijzigt, past de handtekening niet meer en meldt de pagina dat de code ongeldig is of gewijzigd. Er is geen app of speciale apparatuur nodig.",
            ]},
            {"titulo": "Wat het niet bevestigt", "paragrafos": [
                "Wees met iedereen duidelijk hierover. De pagina zegt niet dat het lot is betaald en ook niet dat het gewonnen heeft: dat blijft aan de organisator. Een gekopieerd of door iemand anders nagemaakt lot toont dezelfde code, dus de QR-code alleen beslist niet wie gelijk heeft.",
                "Bij twijfel beslissen de strook en de verkooplijst: wie dat nummer had, wanneer die betaalde en aan wie. De QR-code helpt de gegevens van het lot te bevestigen, maar vervangt die administratie niet.",
            ]},
            {"titulo": "Zo zet je hem aan", "paragrafos": [
                "Kies in de {criar:generator voor loterijen} het sjabloon en de nummers zoals gewoonlijk. Als het sjabloon uit één lot bestaat dat op het vel herhaald wordt, verschijnt het vakje {t:web_qr} tussen de opties. Vink het aan. Onder {t:web_qr_posicao} blijft de optie {t:web_precario_auto} bij de nummers vandaan; je kunt ook een hoek kiezen en {t:web_qr_tamanho} wijzigen. Controleer altijd het voorbeeld, zodat de code niets belangrijks afdekt.",
                "Er is een eigen grens: tot {max_qr} nummers per aanvraag met QR, minder dan de {max_numeros} zonder. Verschijnt het vakje niet, dan heeft het sjabloon al meerdere loten per pagina, of staat de optie niet aan op de dienst.",
            ]},
            {"titulo": "De kenmerk van de loterij", "paragrafos": [
                "Als je de QR aanzet, wordt het veld {t:web_qr_id} gevuld met acht tekens. Het verschijnt op de pagina die de code opent en onderscheidt jouw loterij van andere met dezelfde naam: er zijn veel “kerstloterijen”.",
                "Plaats hem op de affiche of op de sociale media van de vereniging, zodat kopers kunnen vergelijken. Een overeenkomst bewijst alleen dat het dezelfde loterij is, niet dat het lot echt is. Houd hem ook voor jezelf: om dezelfde loterij opnieuw te printen, gebruik je dezelfde kenmerk.",
            ]},
            {"titulo": "Eerst testen voordat je alles print", "paragrafos": [
                "Print één vel op 100 % en scan twee of drie codes met verschillende telefoons. Zijn ze moeilijk leesbaar, maak de QR-code dan groter of verplaats hem naar een lichte plek. Glanzend papier en weinig licht maken het lezen lastig.",
                "Controleer of het nummer op de pagina gelijk is aan het nummer dat op het lot is afgedrukt. Dat kost een minuut en vangt bijvoorbeeld een oud vel op dat tussen de nieuwe is terechtgekomen.",
            ]},
            {"titulo": "Gebruik op de dag zelf", "paragrafos": [
                "Scan bij een drukke deur alleen de loten die vragen oproepen, niet alle. Vergelijk drie dingen: de naam van de loterij, de kenmerk en het nummer. Zoek daarna het nummer op je controleblad.",
                "Als je een prijs uitreikt, vraag je om het lot, controleer je de bijbehorende strook en pas daarna de QR-code. Voor de trekking zelf is er de pagina van de {sorteio:trekking}. Komen er twee loten met hetzelfde nummer voor, beslis dan op basis van het verkoopregister, niet op wie zijn code het eerst laat zien.",
            ]},
            {"titulo": "Opnieuw printen zonder verwarring", "paragrafos": [
                "Soms ontbreekt een boekje, of de printer bederft een vel. Genereer dan alleen het ontbrekende bereik opnieuw, met dezelfde bestandsnamen, dezelfde voorvoegsels en dezelfde kenmerk. Zo zegt de pagina waar de code naartoe verwijst hetzelfde als de loten die al zijn uitgedeeld.",
                "Vernietig de beschadigde vellen. Twee identieke loten in omloop zijn precies de discussie die je wilde voorkomen, met of zonder QR-code.",
            ]},
            {"titulo": "Heb je de QR-code echt nodig?", "paragrafos": [
                "Voor een klassenloterij met 100 loten die aan klasgenoten en familie worden verkocht, is de strook ruim voldoende. De QR-code heeft meer zin als loten langs veel handen gaan, aan onbekenden worden verkocht of een waardevolle prijs hebben, en als iemand ze bij de deur controleert.",
                "Gebruik je hem, leg dan aan je verkopers uit wat hij doet en wat niet. Eén zin is genoeg: hij bevestigt de gegevens van het lot, niet de betaling. Zo belooft niemand de koper meer dan dat.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Een loterijtrekking die iedereen zelf kan controleren",
        "resumo": "Hoe je loternummers op een herhaalbare manier trekt: de openbare code van drand, niet-verkochte nummers, meerdere prijzen en een link om het na te kijken.",
        "seccoes": [
            {"titulo": "Waarom er wantrouwen ontstaat", "paragrafos": [
                "Iemand haalt een briefje uit een zak, de neef van de penningmeester wint, en sommigen geloven het niet. Ook als alles eerlijk ging, kan wie er niet bij was dat niet weten. De oplossing is niet om vertrouwen te vragen, maar om een trekking te doen die je kunt herhalen.",
                "De pagina van de {sorteio:trekking} werkt zo. Het resultaat hangt alleen af van vier dingen: het nummerbereik, de nummers die worden uitgesloten, hoeveel er getrokken worden en een openbare code van de trekking. Met dezelfde gegevens komen altijd dezelfde nummers uit, op elke telefoon. De berekening gebeurt in de browser.",
            ]},
            {"titulo": "De openbare code van de trekking", "paragrafos": [
                "Wie de code vrij zou kunnen kiezen, zou er meerdere kunnen proberen tot de gewenste eruit komt. De code mag daarom pas bekend worden na het sluiten van de verkoop, en niemand mag hem kunnen beheersen.",
                "Onze suggestie is drand, een openbare bron van willekeurige getallen die met regelmatige tussenpozen een nieuwe waarde publiceert. De knop {t:web_sorteio_drand} schrijft iets dat begint met “drand:”, gevolgd door het rondenummer en de waarde ervan. Met die knop verbind je je browser met een externe dienst, die je IP-adres ontvangt.",
                "Het belangrijkste is het vooraf aankondigen: “de trekking gebruikt drand op zaterdag om 21.00 uur, na het sluiten van de verkoop”. Typ je een code met de hand in, dan moet het iets zijn wat niemand kan beheersen.",
            ]},
            {"titulo": "Stap voor stap", "paragrafos": ["In het voorbeeld zijn de nummers 1 tot en met 500 in de verkoop gegaan, behalve enkele, en zijn er drie prijzen."], "lista": [
                "Vul 1 in bij {t:de} en 500 bij {t:ate}.",
                "Vul bij {t:web_sorteio_quantos} 3 in.",
                "Vul bij {t:web_saltar} de niet-verkochte nummers in, bijvoorbeeld 13, 100-110.",
                "Laat deze lijst aan de deelnemers zien voordat je de code opvraagt.",
                "Klik op het aangekondigde tijdstip op {t:web_sorteio_drand}.",
                "Klik op {t:web_sorteio_sortear} en lees de nummers voor in de volgorde waarin ze verschijnen.",
            ]},
            {"titulo": "Eén prijs tegelijk", "paragrafos": [
                "Wil je spanning opbouwen en elke prijs op een ander moment trekken, zet dan {t:web_sorteio_premios} aan. Elke prijs krijgt dan zijn eigen code en wordt apart gecontroleerd. De knop {t:web_sorteio_ler_voz} leest het nummer hardop voor, wat helpt in een lawaaierige zaal.",
                "Heeft de loterij reeksen, zoals A- en B-, spreek dan vooraf af of er per reeks getrokken wordt. De pagina trekt nummers, geen letters.",
            ]},
            {"titulo": "Een voorbeeld van de aankondiging", "paragrafos": [
                "Zet op de affiche en op de sociale media een zin als deze: “Verkoop tot zaterdag om 20.00 uur. Trekking om 21.00 uur in het clubhuis, met de drand-code die op dat moment wordt opgehaald. Niet-verkochte nummers vallen buiten de trekking en de lijst wordt vooraf gepubliceerd.” Alles is afgesproken voordat er een winnaar is, en dat geeft het resultaat zijn gewicht.",
            ]},
            {"titulo": "Wat deze trekking niet doet", "paragrafos": [
                "Een pagina die nummers trekt, geeft een loterij geen juridische geldigheid en vervangt geen vergunning. De vergunning verleent de lokale overheid, die een andere trekkingsmethode of de aanwezigheid van getuigen kan eisen. Stem de methode vóór de verkoop met haar af.",
                "Hij weet ook niet wie wat heeft gekocht. Er komen nummers binnen, er komen nummers uit. De lijst van wie heeft betaald blijft van jou, op het controleblad of in het csv-bestand. Vergelijk voordat je een prijs overhandigt de strook met het nummer.",
            ]},
            {"titulo": "Delen en controleren", "paragrafos": [
                "Deel na de trekking de link met {t:web_sorteio_partilhar}. Wie hem opent, ziet dezelfde gegevens en hetzelfde resultaat, ook als hij er niet bij was. Publiceer ook het bereik, de lijst van uitgesloten nummers en de code.",
                "Wie verder wil gaan, kan de waarde van die ronde bij drand controleren en de berekening herhalen met de methode die op de pagina zelf wordt beschreven, zonder van deze site afhankelijk te zijn.",
                "Voor de plechtigheid kun je ook een {t:web_cartao_titulo} downloaden, met de prijs en het getrokken nummer, om op het podium te laten zien.",
            ]},
            {"titulo": "Wat je in de zaal zegt", "paragrafos": [
                "Leg de trekking in drie zinnen uit voordat je op de knop drukt: dit zijn de verkochte nummers, de code komt van een bron die niemand van de organisatie beheert, en iedereen kan de trekking thuis herhalen met de link. Projecteer daarna het scherm of laat je telefoon zien aan de mensen in de buurt.",
                "Trek niet opnieuw omdat de winnaar er niet is. Wat eruit is gekomen, geldt. Schrijf vóór de verkoop in het reglement op wat er gebeurt met een prijs die niemand komt halen en tot wanneer die opgehaald kan worden. Nog geen loten? {criar:Maak ze hier}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Loterijgenerator zonder account: wat er bewaard blijft",
        "resumo": "Geen registratie en geen wachtwoord. Lees wat er met je sjabloon, de pdf’s en de gegevens in je browser gebeurt en hoe je alles aan het eind wist.",
        "seccoes": [
            {"titulo": "Zonder registratie", "paragrafos": [
                "Voor loterijlotten zou je geen e-mailadres moeten hoeven achterlaten. De generator heeft geen accounts en geen wachtwoorden: je opent de pagina, uploadt je bestanden, kiest de nummers en downloadt. Een school, een vereniging of een drukkerij gebruiken hem op dezelfde manier.",
                "Zonder account geldt een gevolg dat je moet weten: de site heeft geen archief van jou. De pdf die je hebt gedownload, is je kopie. Bewaar hem.",
            ]},
            {"titulo": "Wat er met je bestanden gebeurt", "paragrafos": [
                "Het sjabloon en de cijfers gaan naar een tijdelijke sessie op de server, omdat de pdf’s daar worden gemaakt. Ze worden verwijderd na {min} minuten zonder activiteit, of zodra je op {t:limpar} klikt. De site waarschuwt je als de sessie bijna verloopt en laat je doorgaan.",
                "Sluit je de pagina per ongeluk en kom je kort daarna terug in dezelfde browser, dan kan de sessie misschien worden hervat. Na die termijn upload je de bestanden opnieuw.",
            ]},
            {"titulo": "Alles wissen", "paragrafos": [
                "De knop {t:limpar} verwijdert het sjabloon, de cijfers en de gegenereerde bestanden en zet de velden terug. Hij verwijdert ook de kopie van de cijfers die in de browser is bewaard. Gebruik hem op een gedeelde computer, zoals die van het wijkcentrum, de bibliotheek of de school.",
                "Download eerst je pdf’s. Na het wissen kunnen ze niet meer worden hersteld.",
            ]},
            {"titulo": "Wat in je browser blijft", "paragrafos": [
                "Om jezelf niet te herhalen, onthoudt de browser de taal, het thema, de laatste formuliergegevens en kan hij het bestand met de cijfers bewaren. Niets daarvan gaat naar een account.",
                "Als je op {t:web_guardados_guardar} klikt, worden het sjabloon, de cijfers en de opties onder een naam opgeslagen in de sectie {t:web_guardados_titulo}, alleen in die browser. Wil je ze naar een ander apparaat brengen, dan kun je een code aanvragen: alleen de naam en de opties reizen mee, nooit de bestanden, en de code blijft 90 dagen geldig.",
                "Twee soorten links bewaren ook iets. {t:web_copiar_ligacao} zet de nummers en opties in het adres zelf. Het delen van een ontwerp uit de {editor} bewaart het, waar beschikbaar, 90 dagen zonder de afbeeldingen.",
            ]},
            {"titulo": "Wat de site telt", "paragrafos": [
                "Om te weten of de dienst wordt gebruikt, worden tellers bijgehouden: bezoeken, generaties, downloads, taal, thema, schermtype en landcode. Het privacybeleid zegt dat er geen IP-adressen, bestandsnamen of de inhoud daarvan worden bewaard. Het IP-adres wordt even in het geheugen gebruikt om verzoeken te beperken en misbruik tegen te gaan, en de hostingprovider kan het in zijn technische logboeken vastleggen.",
                "Het {privacidade:privacybeleid} is de tekst die telt. Lees het, vooral als je een school of een organisatie met eigen gegevensregels vertegenwoordigt.",
                "In de blogartikelen komt het beeld van de video van deze site. De YouTube-speler opent pas nadat je erop klikt, en vanaf dat moment praat je browser met YouTube.",
            ]},
            {"titulo": "Samen werken", "paragrafos": [
                "Zonder accounts gebeurt samenwerken met bestanden. Wie de loterij voorbereidt, stuurt de pdf naar wie drukt, en de csv-lijst naar wie de verkopen bijhoudt. Wil een ander het werk herhalen, stuur dan het sjabloon, het bestand met de cijfers en de gekopieerde link mee, die de nummers en opties bevat.",
                "Elk browsertabblad heeft een eigen sessie, dus je kunt twee verschillende loterijen naast elkaar voorbereiden zonder dat de ene de andere vervangt.",
            ]},
            {"titulo": "De grenzen", "paragrafos": [
                "Gratis en zonder account betekent niet onbeperkt. Elk bestand mag maximaal {upload_mb} MB zijn, elke aanvraag maximaal {max_numeros} nummers, er is een maximum aantal aanvragen per minuut en de server doet één generatie tegelijk. Voor het normale gebruik van een loterij merk je dat nauwelijks.",
                "Maak je je zorgen over de gegevens van kopers: de generator vraagt er niet naar. De lijst met namen en contacten is van jou: die staat in het csv-bestand of op papier. Behandel haar zorgvuldig, verzamel alleen wat nodig is en vernietig haar als ze niet meer nodig is.",
                "Ben je klaar, {criar:begin hier}. Heb je vragen, dan zijn er de {faq:veelgestelde vragen}.",
            ]},
            {"titulo": "Een routine voor een computer van iedereen", "paragrafos": [
                "In het clubhuis van een vereniging wordt dezelfde computer door meerdere mensen gebruikt. Een korte routine voorkomt dat het werk van de een in dat van de volgende terechtkomt:",
            ], "lista": [
                "Genereer de pdf’s en download de zip.",
                "Kopieer de bestanden naar een usb-stick of stuur ze naar degene die gaat printen.",
                "Klik op {t:limpar}.",
                "Verwijder de zip uit de downloadmap; die hoort bij de computer, niet bij de site.",
            ]},
        ],
    },
}
