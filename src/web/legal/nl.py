"""Voorwaarden, privacy en contact in het Nederlands: vertaling van `pt.py` (dezelfde pagina's, onderdelen, alinea's en {plaatshouders}). Zonder controle door moedertaalsprekers; het Portugees geldt."""
FRASES = {
    "responsavel_com": "De dienst wordt beheerd door {nome}.",
    "responsavel_sem": "De dienst wordt beheerd door de maker, de persoon die hem online aanbiedt.",
    "contacto_com": "U kunt ons bereiken op {email}.",
    "contacto_sem": "Er is op dit moment geen openbaar contact.",
    "contacto_pagina_com": "Voor vragen, fouten of suggesties kunt u mailen naar {email}. Vertegenwoordigt u een vereniging, een gemeente of een drukkerij? Schrijf ons ook.",
    "contacto_pagina_sem": "Er is op dit moment geen openbaar contact. U kunt op de site een reactie achterlaten; reacties zijn openbaar, schrijf er dus geen contactgegevens in.",
    "atualizado": "1 januari 2027",
}

AVISO = ("Voorlopige versie, nog na te kijken met juridische hulp. Wijkt iets hier af van wat de dienst doet, vraag ons dan het te corrigeren. "
         "Dit is een vertaling zonder controle door moedertaalsprekers: bij verschillen geldt de Portugese versie.")

TEXTOS = {
    "termos": {
        "titulo": "Gebruiksvoorwaarden",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Wat deze dienst is",
             "paragrafos": ["De Loten\u00adgenerator maakt genummerde loten en ander materiaal voor feesten en inzamelingsacties, zoals prijslijsten, bonnen, etiketten, affiches en kalenders. Er is ook een pagina om nummers te trekken. Hij verkoopt geen loten, ontvangt het geld van de verloting niet en bewaart geen deelnemerslijsten. De trekking heeft op zichzelf geen juridische waarde.",
                            "{responsavel}"]},
            {"titulo": "Wie de verloting organiseert, is er verantwoordelijk voor",
             "paragrafos": ["Verlotingen, tombola's en trekkingen vallen onder wettelijke regels (bijvoorbeeld vergunningen van de gemeente en regels voor verenigingen) die per geval verschillen. "
                            "Wie de verloting organiseert, is als enige verantwoordelijk voor het naleven van de wet, het innen van betalingen en het uitreiken van de prijzen. Deze dienst geeft geen juridisch advies."]},
            {"titulo": "Toegestaan gebruik",
             "paragrafos": ["De dienst is gratis en voor redelijk gebruik. Hij mag niet worden gebruikt om loten voor fraude te maken of om de server te overbelasten: er zijn grenzen aan de "
                            "bestandsgrootte, aan nummers per opdracht ({max_numeros}) en aan opdrachten per minuut, en slechts één generatie tegelijk."]},
            {"titulo": "Uw bestanden",
             "paragrafos": ["Het sjabloon en de cijfers dienen alleen om uw loten te maken en worden na {validade} minuten zonder activiteit van de server verwijderd, of als u op ‘Alles wissen’ drukt. "
                            "We gebruiken ze nergens anders voor. Ze blijven van u: u hoeft alleen het recht te hebben te gebruiken wat u uploadt (afbeeldingen, lettertypen, logo's)."]},
            {"titulo": "Geen garanties",
             "paragrafos": ["De dienst wordt geleverd ‘zoals hij is’, zonder garantie dat hij altijd beschikbaar of foutloos is. Controleer de pdf's altijd voor het printen (de dienst controleert "
                            "de gemaakte nummers, maar de eindcontrole is van u). Voor zover de wet het toestaat, zijn wij niet aansprakelijk voor verlies door het gebruik van de dienst."]},
            {"titulo": "Wijzigingen",
             "paragrafos": ["Deze voorwaarden kunnen veranderen; de datum van de laatste wijziging is {atualizado}. Als de dienst ooit betaald wordt, wordt dat duidelijk gezegd voordat er iets wordt gerekend."]},
            {"titulo": "Contact", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Privacybeleid",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Samenvatting",
             "paragrafos": ["Er zijn geen accounts, geen advertenties en geen volgtools van derden. Uw bestanden worden binnen {validade} minuten van de server verwijderd. "
                            "De gebruiksstatistieken zijn alleen totalen."]},
            {"titulo": "Welke gegevens we verwerken",
             "paragrafos": ["De bestanden die u uploadt (sjabloon en cijfers) worden alleen verwerkt om de loten te maken, staan in een tijdelijke map op de server en worden na {validade} minuten "
                            "zonder activiteit verwijderd, of als u op ‘Alles wissen’ drukt."
                            " De teksten die u voor de loten schrijft, zoals die op de achterkant, dienen alleen om de pdf's te maken en worden samen daarmee verwijderd; ze komen niet in statistieken of logboeken, en de tekst op de achterkant gaat ook niet mee in de code voor een ander apparaat."
                            " Als u op elk lot een andere tekst zet (bijvoorbeeld namen van gasten), gaat de gekozen kolom alleen naar de server om het voorbeeld en de pdf te maken. De kolom wordt in het geheugen verwerkt en na het antwoord niet bewaard: niet op schijf en niet in logboeken, statistieken of foutmeldingen.",
                            "Om te weten hoe de dienst wordt gebruikt, registreren we tellingen: hoeveel bezoeken, generaties en downloads, de gekozen taal en het gekozen thema en het schermtype. "
                            "We registreren ook het land van het bezoek (alleen de code, bijvoorbeeld «PT»), dat het hostingnetwerk afleidt uit het IP-adres; het IP zelf bewaren we niet. We registreren nooit IP-adressen, bestandsnamen, de inhoud van bestanden of de volledige browseraanduiding.",
                            "Het IP-adres wordt alleen kortstondig in het geheugen gebruikt om het aantal opdrachten per minuut te beperken en wordt door ons niet bewaard. De hostingaanbieder "
                            "(Render, in Frankfurt, Europese Unie) kan IP-adressen in zijn technische logboeken vastleggen.",
                            "Bij naambadges, oorkondes en tafelkaartjes gaan de namenlijst en de teksten alleen naar de server om de pdf te maken en worden ze niet bewaard. In de tellingen komen alleen het gekozen ontwerp en ongeveer hoeveel namen het waren (in klassen)."]},
            {"titulo": "In uw browser",
             "paragrafos": ["We bewaren in uw browser (lokale opslag) uw voorkeuren: de taal, het thema, de lichte of donkere modus en de laatste formulierwaarden. "
                            "Om het werk van jaar tot jaar niet te herhalen kan ook het cijferbestand in uw browser blijven (nooit op onze server); ‘Alles wissen’ verwijdert het. "
                            "We gebruiken geen advertentie- of volgcookies.",
                            "Trekkingen die u op de trekkingspagina doet (datum, titel, getrokken nummers en link) staan in een lijst in uw browser, alleen op dit apparaat en zonder namen van kopers; u kunt ze daar afzonderlijk of allemaal wissen.",
                            "De video’s op de blog staan op YouTube, van Google. De speler opent pas wanneer u op de video klikt; vanaf dat moment ontvangt YouTube uw IP-adres en gelden de eigen privacyregels van YouTube."]},
            {"titulo": '‘Mijn opgeslagen instellingen’',
             "paragrafos": ['De knop ‘Opslaan voor de volgende keer’ slaat de sjabloon, de cijfers en de opties op, onder de naam die u kiest, uitsluitend in uw eigen browser; ze bereiken onze server nooit, en u kunt ze op elk moment in hetzelfde venster verwijderen.',
                            'Vraagt u een code aan om dezelfde opgeslagen instellingen op een ander apparaat te gebruiken, dan blijven alleen de opties en de naam die u eraan gaf (nooit bestanden) 90 dagen op de server staan; daarna werkt de code vanzelf niet meer.']},
            {"titulo": "Rechtsgrond en bewaartermijn",
             "paragrafos": ["We verwerken deze gegevens op grond van ons gerechtvaardigd belang om de dienst te leveren en veilig te houden (AVG, artikel 6, lid 1, onder f). Bestanden duren minuten; "
                            "de samengevoegde tellingen identificeren niemand."]},
            {"titulo": "Nummerbord",
             "paragrafos": ["Op de pagina ‘Nummerbord’ worden de bezette nummers, de namen die u schrijft en de naam van de loterij alleen in uw browser bewaard (lokale opslag), tot u op ‘Alles wissen’ drukt of de gegevens van deze site wist; sommige browsers wissen ze vanzelf na een tijd zonder bezoek. We sturen ze niet naar onze server en ze tellen niet mee in de statistieken.",
                            "De namen verlaten de pagina alleen als u ze meeneemt: in het bestand of de lijst die u opslaat, of in de afbeelding als u ervoor kiest ze te tonen. Naar de trekking gaan alleen nummers. Het zijn gegevens van andere mensen: wie de loterij organiseert, moet ze niet langer bewaren dan nodig en alleen tonen aan wie ze mag zien."]},
            {"titulo": "Bingokaarten",
             "paragrafos": ["Op de pagina “Bingokaarten” gaan de woorden en de naam van het feest alleen naar de server om de pdf te maken en worden ze daar niet bewaard. In de tellingen komen alleen het soort bingo en ongeveer hoeveel kaarten het waren (een bereik). Uw keuzes, de woorden en wat al getrokken is, blijven in uw browser (lokale opslag), zodat het spel niet verloren gaat, totdat u op “Opnieuw beginnen” drukt of de gegevens van deze site wist."]},
            {"titulo": "Feestlijsten",
             "paragrafos": ["Bij de feestlijsten (aanwezigheid, taken en wie wat brengt) gaat wat u invult alleen naar de server om de pdf te maken en wordt het niet bewaard. In de tellingen komen alleen de gekozen lijst en of ze leeg was."]},
            {"titulo": "Tafelindeling",
             "paragrafos": ["Op de pagina ‘Tafelindeling’ worden de geplakte namen, de naam van het diner en de tafels alleen in uw browser bewaard (lokale opslag), tot u op ‘Alles wissen’ drukt of de gegevens van deze site wist. We sturen ze niet naar onze server en ze komen niet in de statistieken. De namen verlaten de browser alleen als u ze afdrukt. Het zijn gegevens van anderen: bewaar ze niet langer dan nodig."]},
            {"titulo": "Uw rechten",
             "paragrafos": ["U hebt recht op inzage, rectificatie, wissing en bezwaar, en het recht een klacht in te dienen bij uw gegevensbeschermingsautoriteit (in Portugal de CNPD, cnpd.pt). "
                            "Omdat we geen gegevens bewaren die u identificeren, valt er in de praktijk weinig in te zien of te wissen; bij vragen kunt u contact met ons opnemen."]},
            {"titulo": "Wie verantwoordelijk is", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Actualisering", "paragrafos": ["Laatst bijgewerkt: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Contact",
        "aviso": "",
        "seccoes": [
            {"titulo": "Neem contact op",
             "paragrafos": ["{contacto_pagina}",
                            "Vindt u een fout, vertel ons dan wat u deed en wat u verwachtte; stuur uw sjabloon niet mee als het persoonsgegevens bevat."]},
        ],
    },
}
