"""Villkor, integritet och kontakt på svenska: översättning av `pt.py` (samma sidor, avsnitt, stycken och {platshållare}). Utan granskning av modersmålstalare; den portugisiska gäller."""
FRASES = {
    "responsavel_com": "Tjänsten drivs av {nome}.",
    "responsavel_sem": "Tjänsten drivs av sin upphovsperson, den som gör den tillgänglig på nätet.",
    "contacto_com": "Du kan kontakta oss på {email}.",
    "contacto_sem": "För tillfället finns ingen offentlig kontakt.",
    "contacto_pagina_com": "För frågor, fel eller förslag, skriv till {email}. Företräder du en förening, en kommun eller ett tryckeri? Skriv till oss du också.",
    "contacto_pagina_sem": "För tillfället finns ingen offentlig kontakt. Du kan lämna en kommentar på webbplatsen; kommentarer är offentliga, så skriv inga kontaktuppgifter där.",
    "atualizado": "1 januari 2027",
}

AVISO = ("Preliminär version, ska granskas med juridiskt stöd. Om något här skiljer sig från vad tjänsten gör, be oss rätta det. "
         "Detta är en översättning utan granskning av modersmålstalare: vid skillnader gäller den portugisiska versionen.")

TEXTOS = {
    "termos": {
        "titulo": "Användarvillkor",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Vad tjänsten är",
             "paragrafos": ["Lottgeneratorn skapar numrerade lotter och annat material till fester och insamlingar, till exempel prislistor, kuponger, etiketter, affischer och kalendrar. Den har också en sida för att dra nummer. Den säljer inga lotter, tar inte emot lotteriets pengar och sparar inga deltagarlistor. Dragningen har inte i sig någon rättslig verkan.",
                            "{responsavel}"]},
            {"titulo": "Den som anordnar lotteriet ansvarar för det",
             "paragrafos": ["Lotterier, tombolor och dragningar omfattas av lagregler (till exempel tillstånd från kommunen och regler för föreningar) som varierar från fall till fall. "
                            "Den som anordnar lotteriet är ensam ansvarig för att följa lagen, ta betalt och dela ut vinsterna. Tjänsten ger inga juridiska råd."]},
            {"titulo": "Tillåten användning",
             "paragrafos": ["Tjänsten är gratis och för rimlig användning. Den får inte användas för att skapa lotter till bedrägerier eller för att överbelasta servern: det finns gränser för "
                            "filstorlek, nummer per beställning ({max_numeros}) och beställningar per minut, och en skapning i taget."]},
            {"titulo": "Dina filer",
             "paragrafos": ["Mallen och siffrorna används bara för att skapa dina lotter och raderas från servern efter {validade} minuter utan aktivitet, eller när du trycker på ”Rensa allt”. "
                            "Vi använder dem inte till något annat. De förblir dina: du behöver bara ha rätt att använda det du laddar upp (bilder, typsnitt, logotyper)."]},
            {"titulo": "Inga garantier",
             "paragrafos": ["Tjänsten tillhandahålls ”i befintligt skick”, utan garanti för att den alltid är tillgänglig eller felfri. Kontrollera alltid PDF:erna före utskrift (tjänsten kontrollerar "
                            "de skapade numren, men slutkontrollen är din). I den mån lagen tillåter ansvarar vi inte för förluster som hänger ihop med användningen av tjänsten."]},
            {"titulo": "Ändringar",
             "paragrafos": ["Dessa villkor kan ändras; datumet för senaste uppdatering är {atualizado}. Om tjänsten någon gång blir betald sägs det tydligt innan något debiteras."]},
            {"titulo": "Kontakt", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Integritetspolicy",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Sammanfattning",
             "paragrafos": ["Det finns inga konton, inga annonser och inga spårningsverktyg från tredje part. Dina filer raderas från servern inom {validade} minuter. "
                            "Användningsstatistiken är bara sammanlagda tal."]},
            {"titulo": "Vilka uppgifter vi behandlar",
             "paragrafos": ["Filerna du laddar upp (mall och siffror) behandlas bara för att skapa lotterna, ligger i en tillfällig mapp på servern och raderas efter {validade} minuter "
                            "utan aktivitet eller när du trycker på ”Rensa allt”."
                            " Texterna du skriver för lotterna, till exempel den på baksidan, används bara för att skapa PDF-filerna och raderas tillsammans med dem; de tas inte med i statistik eller loggar, och texten på baksidan följer inte heller med i koden till en annan enhet."
                            " Om du sätter olika text på varje lott (till exempel gästers namn) skickas den valda kolumnen till servern bara för att skapa förhandsvisningen och PDF-filen. Den behandlas i minnet och sparas inte efter svaret: varken på disk eller i loggar, statistik eller felmeddelanden.",
                            "För att veta hur tjänsten används registrerar vi räkningar: hur många besök, skapanden och nedladdningar, valt språk och tema samt skärmtyp. "
                            "Vi registrerar också besökets land (bara koden, till exempel «PT»), som värdnätverket härleder från IP-adressen; själva IP-adressen sparar vi inte. Vi registrerar aldrig IP-adresser, filnamn, filernas innehåll eller webbläsarens fullständiga identifiering.",
                            "IP-adressen används bara i minnet, ett ögonblick, för att begränsa antalet beställningar per minut, och sparas inte av oss. Värdleverantören "
                            "(Render, i Frankfurt, Europeiska unionen) kan registrera IP-adresser i sina tekniska loggar.",
                            "För namnbrickor, diplom och bordskort skickas namnlistan och texterna till servern bara för att göra pdf-filen och sparas inte. I statistiken ingår bara vald mall och ungefär hur många namn det var (i intervall)."]},
            {"titulo": "I din webbläsare",
             "paragrafos": ["Vi sparar dina inställningar i din webbläsare (lokal lagring): språk, tema, ljust eller mörkt läge och formulärets senaste värden. "
                            "För att du inte ska upprepa arbetet från år till år kan även siffrofilen finnas kvar i din webbläsare (aldrig på vår server); ”Rensa allt” tar bort den. "
                            "Vi använder inga reklam- eller spårningskakor.",
                            "Dragningar som du gör på dragningssidan (datum, titel, dragna nummer och länk) sparas i en lista i webbläsaren, bara på den här enheten och utan köparnas namn; du kan radera dem en i taget eller alla på sidan.",
                            "Bloggens videor ligger på YouTube, som ägs av Google. Spelaren öppnas först när du klickar på videon; från och med då får YouTube din IP-adress och tillämpar sina egna integritetsregler."]},
            {"titulo": '”Mina sparade”',
             "paragrafos": ['Knappen ”Spara till nästa gång” sparar mallen, siffrorna och inställningarna, under det namn du väljer, bara i din egen webbläsare; de når aldrig vår server, och du kan radera dem när som helst i samma fönster.',
                            'Om du begär en kod för att använda samma sparade inställning på en annan enhet stannar bara inställningarna och namnet du gav (aldrig filerna) på servern, i 90 dagar; efter det slutar koden fungera av sig själv.']},
            {"titulo": "Rättslig grund och lagring",
             "paragrafos": ["Vi behandlar uppgifterna med stöd av berättigat intresse att tillhandahålla tjänsten och hålla den säker (GDPR, artikel 6.1 f). Filerna finns i minuter; "
                            "de sammanlagda räkningarna identifierar ingen."]},
            {"titulo": "Nummertavla",
             "paragrafos": ["På sidan ”Nummertavla” sparas de upptagna numren, namnen du skriver och lotteriets namn bara i din webbläsare (lokal lagring), tills du trycker på ”Radera allt” eller rensar webbplatsens data; vissa webbläsare raderar dem själva efter en tid utan besök. Vi skickar dem inte till vår server och de ingår inte i statistiken.",
                            "Namnen lämnar sidan bara när du tar med dem: i filen eller listan som du sparar, eller på bilden om du väljer att visa dem. Till dragningen går bara nummer. Det är andra personers uppgifter: den som ordnar lotteriet ansvarar för att bara spara dem så länge de behövs och bara visa dem för dem som ska se dem."]},
            {"titulo": "Bingobrickor",
             "paragrafos": ["På sidan ”Bingobrickor” skickas orden och festens namn till servern bara för att göra pdf-filen och sparas inte där. I räkningarna ingår bara typen av bingo och ungefär hur många brickor det var (ett intervall). Dina val, orden och det som redan dragits stannar i din webbläsare (lokal lagring), så att spelet inte går förlorat, tills du trycker på ”Börja om” eller rensar webbplatsens data."]},
            {"titulo": "Listor för festen",
             "paragrafos": ["På festlistorna (närvaro, uppgifter och vem tar med vad) skickas det du skriver till servern bara för att skapa pdf-filen och sparas inte. I räkningen ingår bara vald lista och om den var tom."]},
            {"titulo": "Bordsplacering",
             "paragrafos": ["På sidan ”Bordsplacering” sparas namnen du klistrar in, middagens namn och borden bara i din webbläsare (lokal lagring), tills du trycker på ”Radera allt” eller rensar den här webbplatsens data. Vi skickar dem inte till vår server och de ingår inte i statistiken. Namnen lämnar webbläsaren bara om du skriver ut dem. Det är andras uppgifter: spara dem bara så länge det behövs."]},
            {"titulo": "Dina rättigheter",
             "paragrafos": ["Du har rätt till tillgång, rättelse, radering och invändning, och att klaga hos din dataskyddsmyndighet (i Portugal CNPD, cnpd.pt). "
                            "Eftersom vi inte sparar uppgifter som identifierar dig finns i praktiken lite att få del av eller radera; hör av dig om du undrar något."]},
            {"titulo": "Vem som ansvarar", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Uppdatering", "paragrafos": ["Senast uppdaterad: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Kontakt",
        "aviso": "",
        "seccoes": [
            {"titulo": "Hör av dig",
             "paragrafos": ["{contacto_pagina}",
                            "Om du hittar ett fel, berätta vad du gjorde och vad du väntade dig; skicka inte din mall om den innehåller personuppgifter."]},
        ],
    },
}
