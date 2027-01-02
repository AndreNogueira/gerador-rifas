ARTIGOS = {
    "passos": {
        "titulo": "Numrerade lotter till lotteri på 4 steg",
        "resumo": "Hela guiden till generatorn: ladda upp mallen, välj nummer, skapa PDF, håll koll på försäljningen och dra vinnaren, utan konto.",
        "seccoes": [
            {"titulo": "Innan du börjar", "paragrafos": [
                "Ett lotteri består av tre uppgifter: att göra lotterna, att veta vem som har vilket nummer och att dra vinnaren utan gnissel. Den här artikeln följer samma ordning, med ett exempel som du kan kopiera: en förening som behöver 1000 lotter till sommarfesten.",
                "Du behöver en dator eller en telefon med webbläsare. Konto krävs inte. Reglerna skiljer sig åt mellan länder, så kolla med de lokala myndigheterna innan du säljer din första lott.",
                "Om du vill använda en egen design förbereder du två filer: lottmallen som PDF och en andra fil med siffrorna 0 till 9 i samma typsnitt. Om du inte har någon design alls finns {desenhos} färdiga på webbplatsen.",
            ]},
            {"titulo": "Steg 1: lottmallen", "paragrafos": [
                "Öppna sidan {criar:för att skapa lotteriet}. I Canva eller något annat program skriver du exempelnumret 0001 på talongen och på huvuddelen av lotten och sparar som PDF. Numret måste vara text, inte en bild. Bara första sidan används.",
                "Du kan ladda upp en enda lott eller ett färdigt ark med 0001, 0002, 0003 och så vidare. När mallen har en enda lott fyller generatorn arket med så många kopior som får plats och visar fälten {t:lay_papel}, {t:lay_margem} och {t:lay_por_folha}. Om det får plats fler än 24 varnar den för att lotterna blir små och svåra att klippa.",
                "Utan design har du två alternativ i samma steg: galleriet med {modelos:färdiga mallar} eller {editor:editorn}. I båda fallen är siffrorna redan förberedda och du kan hoppa över steg 2.",
            ]},
            {"titulo": "Steg 2: typsnittet för numren", "paragrafos": [
                "Generatorn skriver numren i samma typsnitt som din design, så den måste se alla tio siffror. Bäst är en PDF med texten 0123456789 i samma typsnitt och tjocklek, eftersom resultatet blir skarpt i alla storlekar. En PNG- eller JPG-fil går också bra, med siffrorna på en rad och ett litet mellanrum. Varje fil kan vara upp till {upload_mb} MB.",
                "När du har laddat upp båda filerna berättar analysen hur många lotter den hittade per sida och vilka exempelnummer den läste. Om den inte hittar 0001 går du tillbaka till designen och kontrollerar att numret är text.",
            ]},
            {"titulo": "Steg 3: numren", "paragrafos": [
                "I exemplet med föreningen skriver du 1 i {t:de} och 1000 i {t:ate}. Fältet {t:algarismos} anger antalet siffror: med 4 blir den första lotten 0001. Om du vill sälja olika block skriver du ett prefix i {t:web_prefixos}: A- ger A-0001. Med A- och B- upprepar varje serie intervallet och får egna PDF-filer. I {t:web_saltar} kan du utelämna nummer, till exempel 13, 100-110.",
                "Om du ska klippa arken med en skärmaskin slår du på {t:web_marcas}. Om du skriver ett pris i {t:web_preco_cada} visar webbplatsen hur mycket lotteriet ger om allt säljs. Med 1000 lotter à 20 kr blir det 20 000 kr, innan kostnaderna dras av.",
                "Det finns två sätt att få resultatet. {t:modo_varios} delar upp arbetet i filer med högst så här många nummer, och antalet måste vara jämnt delbart med lotterna per ark. {t:modo_unico} lägger allt i en enda fil.",
            ]},
            {"titulo": "Steg 4: skapa och skriv ut", "paragrafos": [
                "Fyll i {t:nome_ficheiros}, det är obligatoriskt. Tryck på {t:previa} för att se första arket med riktiga nummer och kontrollera typsnitt, storlek och placering. Tryck sedan på {t:gerar}. Varje PDF kontrolleras till sist: sidor och nummer.",
                "Om det blir en fil laddas en PDF ner. Om det blir flera laddas en ZIP-fil med alla. Namnen följer det du skrev, med intervallet, till exempel ”Sommarfest - 0001 - 0300.pdf”. Välj ”Verklig storlek” eller 100 % när du skriver ut, aldrig ”Anpassa till sidan”, annars ändras lotternas storlek.",
            ]},
            {"titulo": "Håll koll på försäljningen", "paragrafos": [
                "Att numrera är bara halva jobbet. {t:web_exportar_csv} ger en fil som öppnas i Excel eller Calc, med en lott per rad och tomma kolumner för namn, kontakt och betalning. {t:web_folha_controlo} ger samma sak som PDF, som du kan skriva ut och fylla i för hand vid ett bord utan dator.",
                "Knappen {t:web_copiar_ligacao} kopierar en adress med numren och de alternativ du valt. Den innehåller inte din mall eller dina siffror: den som öppnar den måste ladda upp filerna. Det är bra för att skicka inställningarna till en kollega eller för att slippa skriva dem igen.",
            ]},
            {"titulo": "Dragningen och de andra verktygen", "paragrafos": [
                "När försäljningen är klar använder du sidan {sorteio:dragning}. Skriv in första och sista nummer, ta bort de som inte såldes och använd en offentlig kod som ingen kontrollerar. Vem som helst kan göra om beräkningen och kontrollera resultatet.",
                "Runt lotteriet finns fler verktyg: {calculadora:kalkylatorn} för att välja pris, {cartaz:affischen} för att annonsera, {precario:prislistegeneratorn} för matståndet och {calendario:aktivitetskalendern}. Webbplatsen finns på {n_linguas} språk. Om du lär dig bäst med bilder kan du följa {tutorial:steg-för-steg-guiden}.",
            ]},
            {"titulo": "Lista för utskriftsdagen", "paragrafos": ["Innan du skickar allt till skrivaren, lägg fem minuter på det här:"], "lista": [
                "Tillstånd eller anmälan bekräftad, om det krävs.",
                "Dragningens datum, vinster och en kontakt synliga på lotten.",
                "Förhandsvisningen kontrollerad, med siffrorna i rätt typsnitt.",
                "Ett provark utskrivet i 100 % och uppmätt med linjal.",
                "CSV-listan eller kontrollbladet nedladdat.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Rita en lott utan att installera program",
        "resumo": "Har du inte Canva? Rita lotten i webbplatsens editor: texter, former, talong och nummer. Börja från noll eller från ett exempel och skapa en numrerad PDF.",
        "seccoes": [
            {"titulo": "När editorn är det bästa valet", "paragrafos": [
                "{editor:Editorn} är till för dig som behöver en lott om några dagar och inte vill lära dig ett designprogram. Du ritar i webbläsaren med mus eller finger, och resultatet går direkt till generatorn som mall.",
                "Om du redan har en Canva-design som du gillar behöver du inte editorn: exportera PDF och ladda upp den. Om du bara vill skriva in titel och vinster i en färdig layout är galleriets {modelos:färdiga mallar} snabbare. Editorn ligger mitt emellan: du placerar varje sak där du vill, utan att installera något.",
            ]},
            {"titulo": "Börja från noll eller från ett exempel", "paragrafos": [
                "Knappen {t:web_editor_modelo} lägger en färdig lott på skärmen: namn och plats för föreningen, titel, två vinster, dragningsdatum, numret på sin plats och en talong för säljaren. Det är exempeltexter som ska bytas ut. För de flesta lotterier är det enklare att ändra den här än att börja från början.",
                "Om du hellre vill börja med en tom yta finns det få byggklossar, och de räcker:",
            ], "lista": [
                "{t:web_editor_texto}, med storlek, färg, fetstil och justering.",
                "{t:web_editor_retangulo}, för ramar och färgband.",
                "{t:web_editor_linha}, till exempel för att markera var talongen ska klippas av.",
                "{t:web_editor_numero}, exempelnumret som generatorn ersätter.",
                "{t:web_editor_imagem}, för en logotyp, som PNG eller JPG upp till 1 MB.",
            ]},
            {"titulo": "Numret och talongen", "paragrafos": [
                "En regel är viktig. Numret 0001 syns en gång, eller två gånger om lotten har en talong. Med talong skrivs samma nummer på båda sidorna: en del stannar hos säljaren och den andra följer med köparen. På dragningsdagen är det här som avgör tvister.",
                "Annan text får inte innehålla sekvenser som 0123, eftersom generatorn skulle förväxla dem med lottnumret. Datum är inga problem. I ett telefonnummer avvisas en egen grupp som börjar med noll, till exempel 000 i ”070 000 123”: skriv numret utan mellanslag.",
            ]},
            {"titulo": "Ordna delarna", "paragrafos": [
                "Dra varje del till rätt plats. Om något har hamnat bakom en rektangel använder du {t:web_editor_frente}. För att upprepa en vinstrad trycker du på {t:web_editor_duplicar} och ändrar bara texten. Om du gör fel finns {t:web_editor_desfazer} och {t:web_editor_refazer}. Du kan också välja bakgrundsfärg, vrida en text 90 grader (bra på en smal talong) och ändra lottens storlek.",
                "Ett praktiskt tips: få färger och stor text. En lott läses i handen, ofta i brådska. Framhäv huvudvinsten, låt datumet synas tydligt och lämna luft runt numret.",
            ]},
            {"titulo": "Skicka vidare till generatorn", "paragrafos": [
                "När du är nöjd trycker du på {t:web_galeria_usar}. Layouten blir din mall, siffrorna är klara och det enda som återstår är att {criar:välja numren}. Därifrån fungerar det som alla andra lotterier: intervall, valfritt prefix, klippmärken, förhandsvisning och PDF.",
                "Säg att en klass vill ha 200 lotter. De ritar en lott med talong, väljer 1 till 200, kontrollerar arket i förhandsvisningen och skapar. Om 5 lotter får plats på ett ark skriver de ut 40 ark. Om 8 får plats skriver de ut 25.",
                "Innan du skriver ut hela upplagan skriver du ut det första arket i 100 %, klipper ut en lott och kontrollerar att storleken känns rätt och att den lilla texten går att läsa. Då är det dags att gå tillbaka till editorn, inte efter att du har klippt alla 40 ark.",
            ]},
            {"titulo": "Vad du ska skriva på lotten", "paragrafos": [
                "Editorn tvingar dig inte till något, så det lönar sig att ha en lista till hands innan du ritar. På den del som köparen tar med sig skriver du vem som arrangerar, lotteriets titel, priset, vinsterna, datumet, tiden och platsen för dragningen samt numret. Om tillståndet har ett nummer skriver du det också; fråga den som utfärdar det vad lotten måste innehålla.",
                "På talongen är det viktigaste numret och utrymme för att för hand skriva köparens namn och kontakt. Rita två långa linjer för det. Låt det vara en marginal mellan texten och kanten, så att en lite sned klippning inte tar med sig bokstäver.",
            ]},
            {"titulo": "Spara designen till senare", "paragrafos": [
                "När tjänsten tillåter det kopierar knappen {t:web_editor_partilhar} en länk till designen. Den sparas i 90 dagar, utan bilderna, och den som har länken kan öppna den, så skriv inga personuppgifter i den. Det är ett bra sätt att be en kollega granska texterna.",
                "Om upplagan är stor, läs även {graficas:guiden för tryck hos tryckeri}: några råd om marginaler och klippning kan spara en omtryckning.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Färdiga lottmallar för dig som inte använder Canva",
        "resumo": "Generatorn har {desenhos} färdiga lottdesigner med talong. Välj en, skriv titel, vinster och datum och få en numrerad PDF att skriva ut.",
        "seccoes": [
            {"titulo": "En färdig design utan att exportera något", "paragrafos": [
                "Att göra en lott från början tar tid, och en korrekt talong tar ännu längre. Därför innehåller generatorn {desenhos} originaldesigner, var och en med talong och numret på rätt plats. Du behöver varken Canva, exporterade PDF-filer eller en siffrofil: galleriet sköter allt.",
                "Det finns designer för jul, påsk, fastlagen, midsommar, skörd och sommar, andra för skolor, brandkår och fotboll, och några neutrala, som Gala och Minimalista. Du kan se alla på sidan {modelos:lottmallar}.",
            ]},
            {"titulo": "Öppna galleriet och välj", "paragrafos": [
                "På sidan {criar:för att skapa lotteriet} trycker du på {t:web_galeria}. Bläddra bland designerna och välj den som passar tillfället. Tänk också på skrivaren: ljusa bakgrunder använder mindre bläck, och vid svartvit utskrift tål en design med hög kontrast mer.",
            ]},
            {"titulo": "Fyll i dina uppgifter", "paragrafos": ["Varje design kräver bara några saker:"], "lista": [
                "{t:web_galeria_titulo}: till exempel ”Julens lotteri”.",
                "{t:web_galeria_organizacao}: föreningen, klassen eller församlingen.",
                "{t:web_galeria_premios}: 3 till 10 rutor, beroende på vad du väljer i {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: vald i kalendern eller skriven för hand.",
                "Lottpriset och tillståndsnumret, om du vill ha dem tryckta.",
            ]},
            {"titulo": "Datum, vinster och bokstäver", "paragrafos": [
                "Datumet kan visas i ditt språks format, med en text före, till exempel ”Dragning”. Alla vinster får samma teckenstorlek, som minskar när det är många eller långa vinster, så skriv kort: ”Julkorg” läses bättre än en hel mening. Texterna kan vara i latinska, grekiska eller kyrilliska bokstäver, och även på kinesiska, japanska eller koreanska. På hindi, arabiska eller hebreiska visas en varning, eftersom designerna saknar de bokstäverna.",
                "Tillståndsnumret är frivilligt och skrivs med liten text. Webbplatsen kontrollerar det inte: fråga den som utfärdar tillståndet vad lotten måste innehålla.",
            ]},
            {"titulo": "Hur många lotter per ark", "paragrafos": [
                "I {t:web_galeria_tamanho} finns tre val. Med 5 per A4-ark är varje lott cirka 189 × 54 mm, bra utrymme för namn och telefonnummer på lotten. Med 8 blir de cirka 98 × 70 mm och med 10 cirka 98 × 56 mm, vilket sparar papper.",
                "För 500 lotter innebär det 100 ark med 5 per ark, 63 ark med 8 och 50 ark med 10. För ett litet lotteri är skillnaden liten; för ett stort är det värt att fundera på.",
                "En detalj vid 8 per ark: det högsta antalet nummer per fil måste vara jämnt delbart med 8, och det vanliga värdet 300 är det inte. Webbplatsen varnar och föreslår 296.",
            ]},
            {"titulo": "Från design till PDF", "paragrafos": [
                "Kontrollera förhandsvisningen och när allt stämmer trycker du på {t:web_galeria_usar}. Designen blir mall, precis som om du hade laddat upp en egen PDF. Därefter väljer du {t:de} och {t:ate}, ett prefix om du säljer i block, {t:web_marcas} om du ska klippa, filnamnet och {t:gerar}.",
                "Om du lämnar textfälten tomma frågar webbplatsen om du vill använda exempeltexten. Läs frågan noga: ingen vill skriva ut 500 lotter med påhittade vinster.",
                "Skriv ut i ”Verklig storlek” eller 100 %. För lotter som ska ligga i fickor håller papper på 160 g/m² bättre än vanligt papper; kontrollera vad din skrivare klarar.",
            ]},
            {"titulo": "Ett exempel från början till slut", "paragrafos": [
                "Kommittén för ett gatufest vill sälja 400 lotter à 10 kr, med en korg, en skinka och en flaska vin som vinster. De öppnar galleriet, väljer Arraial, skriver titel och kommitténs namn, de tre vinsterna, datumet för festens sista kväll och priset. De behåller 5 lotter per ark.",
                "Efter att ha tryckt på knappen för att använda designen anger de numren 1 till 400, slår på klippmärkena och döper filerna till ”Arraial”. Det blir 80 ark i två PDF-filer, den första med 300 nummer och den andra med 100, i en ZIP-fil. De skriver ut, klipper ett ark i taget och delar ut block med 20 lotter till varje säljare, och antecknar på kontrollbladet vem som har vilket block.",
            ]},
            {"titulo": "Om galleriet inte räcker", "paragrafos": [
                "De färdiga designerna låter dig ändra texten, siffrornas färg och lägga till en logotyp, men inte flytta delarna. Om du behöver det, använd {editor:editorn} och rita din egen lott, eller gör den i ditt favoritprogram och ladda upp PDF-filen.",
                "När lotterna är klara hjälper en {cartaz:affisch} med samma vinster och datum till att sälja dem.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numrera tusentals lotter utan att kopiera sidor",
        "resumo": "Så numrerar du 5000 lotter eller fler: separata filer, arkberäkning, serier för säljare, klippning, försäljningskontroll och tryckeri.",
        "seccoes": [
            {"titulo": "Problemet med stora lotterier", "paragrafos": [
                "Med femtio lotter går det fortfarande att skriva numren för hand. Med 5000 tar det timmar att duplicera sidor i ett designprogram och ändra nummer för nummer, och ett enda ögonblick av ouppmärksamhet ger två identiska lotter. På dragningsdagen är två ägare till samma nummer det värsta som kan hända.",
                "Generatorn gör tvärtom: den ritar lotten en gång och skriver varje nummer på sin plats. Den tar emot upp till {max_numeros} nummer per begäran.",
            ]},
            {"titulo": "Förbered beställningen", "paragrafos": [
                "På sidan {criar:för att skapa lotteriet} laddar du upp mallen som PDF och siffrofilen, eller väljer en design från galleriet. Skriv sedan 1 i {t:de} och 5000 i {t:ate}. Kontrollera fältet {t:algarismos}: med 4 blir den första lotten 0001 och den sista 5000. Om du vill ha fem siffror på varje lott skriver du 5.",
                "Innan du skapar visar sammanfattningen under fälten hur många nummer, PDF-filer och ark som blir resultatet. Det är rätt ställe att upptäcka en extra nolla.",
            ]},
            {"titulo": "Hur många ark och filer", "paragrafos": ["Antalet ark beror på hur många lotter som får plats på varje. För 5000 lotter:"], "lista": [
                "5 per ark: 1000 ark.",
                "8 per ark: 625 ark.",
                "10 per ark: 500 ark.",
            ]},
            {"titulo": "Varför det blir flera PDF-filer", "paragrafos": [
                "Som standard är {t:modo_varios} valt, med högst 300 nummer per fil. Med 5000 lotter och 5 per ark blir det 17 filer: sexton med 300 nummer och en sista med de sista 200, från 4801 till 5000. Numreringen fortsätter från en fil till nästa, och allt laddas ner i en ZIP-fil.",
                "Små filer är bra: en ger du till varje volontär, du skriver bara ut om den som fastnade i skrivaren och öppnar varje fil utan att vänta. Om tryckeriet föredrar ett enda dokument väljer du {t:modo_unico}. Maxantalet per fil måste vara jämnt delbart med lotterna per ark; om inte, säger webbplatsen det och föreslår ett värde.",
                "När det gäller tiden: i våra mätningar på den nuvarande webbhotellet var 5000 nummer klara på cirka tio sekunder. Det kan ta längre tid, eftersom servern gör en skapning åt gången och någon kan vara före dig i kön.",
            ]},
            {"titulo": "Serier för flera säljare", "paragrafos": [
                "I {t:web_prefixos} skriver du till exempel A-, B-, C-. Varje serie upprepar intervallet och har egna PDF-filer: A-0001, B-0001, C-0001. Var noga med räkningen: tre serier från 1 till 1000 är 3000 lotter. Prefixet tar bokstäver, mellanslag, punkt, bindestreck och snedstreck, upp till 6 tecken, utan siffror.",
                "Om du hellre vill ha en sammanhängande numrering låter du bli prefixet och delar ut intervall: 1 till 100 till en person, 101 till 200 till nästa. Det blir enklare att dra sedan.",
            ]},
            {"titulo": "Klipp utan att blanda", "paragrafos": [
                "Slå på {t:web_marcas} om mallen är en enda lott: generatorn placerar lotterna med avstånd och ritar korta streck i marginalerna för skärmaskinen. Det behövs en marginal på minst 3 mm.",
                "Numren följer läsordningen på varje ark: det första har 0001 till 0005, det andra 0006 till 0010. Om du klipper hela högen på en gång får varje hög nummer med fem emellan. För sammanhängande block klipper du ett ark i taget, eller planerar tid för att lägga högarna i ordning.",
            ]},
            {"titulo": "Ett provark sparar en ris", "paragrafos": [
                "Innan du skriver ut hundratals ark skriver du ut det första och det sista. Mät en lott, klipp ut den, läs numret på talongen och på huvuddelen och kontrollera att skrivaren inte klippte något vid kanten. Bekräfta också att den sista filen slutar på det nummer du bad om.",
                "Spara ZIP-filen fram till dragningen. Om ett paket blir vått eller försvinner skriver du bara ut om filen för det intervallet, utan att skapa allt igen och utan att få dubbletter.",
            ]},
            {"titulo": "Kontroll och tryckeri", "paragrafos": [
                "Ladda ner listan med {t:web_exportar_csv} och {t:web_folha_controlo}, som har 36 lotter per sida. Med serier och överhoppade nummer följer båda samma beställning.",
                "Om det är för ett tryckeri skapar knappen {t:web_ficha_descarregar} en beställningssammanfattning som du fyller i och skickar tillsammans med PDF-filerna. Numreringen ingår redan: säg åt dem att inte numrera igen. Begär ett provtryck och kontrollera att de skriver ut i 100 %.",
                "Om du skapar många uppsättningar från ett eget program kan du använda det {api:offentliga API:et}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Lotteri med din klubbs logotyp och färger",
        "resumo": "Sätt logotypen på varje lott, ändra nummerfärgen och skilj serierna åt med färg. Fungerar med mallar från Canva, galleriet och editorn.",
        "seccoes": [
            {"titulo": "Varför det lönar sig", "paragrafos": [
                "I en liten stad kan tre lotterier cirkulera samma vecka. En lott med klubbens emblem och hemmafärgerna känns igen innan någon läser numret, och köparna litar mer på den.",
                "Du behöver inte göra om designen för det. Generatorn lägger färgen och logotypen ovanpå mallen du redan har, utan att flytta numren. Mallen kan komma från Canva, från galleriet eller från {editor:editorn}.",
            ]},
            {"titulo": "Nummerfärgen", "paragrafos": [
                "I numersteget finns fältet {t:web_cor_numeros}. Välj en färg, så skrivs alla nummer i den i stället för i originalfärgen. Det fungerar med alla mallar, även med färdiga ark.",
                "Välj en mörk nyans. Gult eller ljusorange på vitt är svårt att läsa, särskilt på kvällen under en fest. Om klubbens färg är ljus, använd den i designen och låt numren vara mörka.",
            ]},
            {"titulo": "Logotypen", "paragrafos": [
                "Fältet {t:web_logotipo} visas när mallen är en enda lott som upprepas på arket. Det gäller designerna i galleriet, editorn och många Canva-filer. Det tar PNG eller JPG upp till 2 MB; PNG behåller transparensen, så ett emblem utan bakgrund ser bättre ut.",
                "Under {t:web_logo_posicao} letar alternativet {t:web_precario_auto} efter en plats där emblemet inte täcker numret; du kan också välja ett hörn. Storleken ställer du in under {t:web_logo_tamanho}, mellan 10 % och 40 % av lottens höjd. Logotypen syns på varje lott, inte bara den första.",
                "Om din PDF redan har flera lotter per sida visas inte fältet. Lägg då emblemet i designen innan du exporterar, eller exportera en enda lott och låt generatorn sätta ihop arket.",
            ]},
            {"titulo": "Färger per serie", "paragrafos": [
                "Om du säljer olika block skriver du prefixen i {t:web_prefixos}, till exempel A- och B-, och slår på {t:web_cor_serie}. Varje serie får sin egen färg i prefixet och i siffrorna. I så fall går seriens färg före nummerfärgen.",
                "Det är bra för att skilja lotter för vuxna från lotter för barn, två sektioner i klubben eller två dragningar samma dag. Den som står vid ståndet ser direkt vilken serie talongen i handen tillhör.",
            ]},
            {"titulo": "Kontrollera innan du skriver ut", "paragrafos": [
                "Tryck på {t:previa} efter varje ändring. Kontrollera att emblemet inte täcker numret, priset eller datumet. Om det täcker ett nummer varnar webbplatsen; flytta det till ett annat hörn eller gör det mindre. En liten bild som sträcks ut över hela lotten blir suddig på papper, så använd originalfilen och inte en skärmdump från sociala medier.",
                "Om du ska skriva ut i svartvitt, föreställ dig resultatet: två olika färger kan bli samma grå. I så fall förlitar du dig på prefixet, inte färgen, för att skilja serierna åt.",
            ]},
            {"titulo": "Tre exempel", "paragrafos": [
                "En fotbollsklubb i blå tröjor väljer en ljus design från galleriet, mörkblå nummer och emblemet i övre högra hörnet. Det är 800 lotter, 160 ark med 5 per ark, alla med samma utseende.",
                "En skola säljer lotter till festen och till studenternas utflykt. Den använder samma design, prefixen F- och P-, en färg för varje serie och föräldraföreningens logotyp. Vid ståndet blandar ingen ihop blocken, och varje pengapåse räknas för sig.",
                "En församling har redan en design gjord i Canva, med kyrkans fönster. De vill inte ändra något i designen: de väljer bara en mörk röd för numren, samma som i rubriken, och skapar.",
            ]},
            {"titulo": "Vad som sparas", "paragrafos": [
                "Logotypen används för att skapa och följer samma regler som övriga filer i sessionen: den försvinner från servern med {t:limpar} eller efter {min} minuter utan aktivitet. En kopierad länk bär den valda färgen, men aldrig logotypen.",
                "Det finns också en valfri ruta, {t:web_assinatura}, avstängd som standard. Om du vill ha en lott bara med klubbens namn, lämna den avstängd.",
                "För att annonsera lotteriet med samma bild gör du en {cartaz:affisch} och använder emblemet även där, så att folk känner igen det direkt. Sedan {criar:skapar du lotterna}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Vilket pris ska lotten ha? Räkna först",
        "resumo": "Räkna ut intäkter, vinst och antalet lotter som behövs för att täcka kostnaderna före tryck, med exempel och en marginal för lotter som inte säljs.",
        "seccoes": [
            {"titulo": "Frågan som man hoppar över", "paragrafos": [
                "Man väljer en vinst, säger ”vi säljer för 20 kr” och skriver ut lotterna. Först på slutet inser man att nästan alla måste säljas för att betala vinsten. {calculadora:Kalkylatorn} svarar i förväg: hur många lotter du måste sälja för att inte förlora pengar, och hur mycket som blir kvar om det går bra.",
                "Allt beräknas i din webbläsare. Inga av dessa värden skickas till servern, och du kan välja valuta.",
            ]},
            {"titulo": "Vad du ska fylla i", "paragrafos": ["Det är fem fält:"], "lista": [
                "{t:web_calc_custo_premios}: vad du betalar för vinsterna. Donerade vinster räknas som noll.",
                "{t:web_calc_outros_custos}: tryck, papper, tillstånd, hyra av ståndet.",
                "{t:web_calc_preco_bilhete}: priset du tänker ta.",
                "{t:web_calc_n_bilhetes}: hur många lotter du ska ställa ut till försäljning.",
                "{t:web_calc_percentagem}: hur stor andel du tror att du säljer.",
            ]},
            {"titulo": "Ett exempel med räkning", "paragrafos": [
                "En förening lägger 2 500 kr på vinster och 500 kr på tryck och tillstånd. De planerar 500 lotter à 20 kr. Kostnaderna är 3 000 kr. Säljs allt blir intäkterna 10 000 kr och vinsten 7 000 kr. För att täcka kostnaderna räcker 150 lotter.",
                "Nu den försiktiga versionen. Säljs 70 % blir det 350 lotter, 7 000 kr i intäkter och 4 000 kr i vinst. Det är den siffran du bör använda när du lovar något, till exempel ny utrustning eller en resa. Allt över den är en bonus.",
            ]},
            {"titulo": "När räkningen inte går ihop", "paragrafos": [
                "Ett annat exempel: vinster för 6 000 kr, 500 kr i andra kostnader och 500 lotter à 10 kr. Säljs allt kommer 5 000 kr in och 6 500 kr ut. Kalkylatorn varnar för att det blir förlust, i stället för att låta ett negativt tal passera obemärkt. För att täcka kostnaderna skulle det krävas 650 lotter, fler än det finns.",
                "Det finns tre utvägar: höja priset till 20 kr (då räcker 325 lotter), sänka kostnaden för vinsterna eller be lokala butiker att skänka dem. Prova varje alternativ; resultaten ändras medan du skriver.",
            ]},
            {"titulo": "Att välja priset", "paragrafos": [
                "Rätt pris är det som folk på platsen betalar utan att tänka efter. Tio kronor säljs snabbt men kräver många köpare. Femtio kronor kräver en vinst som folk ser värdet i. Tänk också på växeln: runda priser undviker förvirring vid ståndet.",
                "När det gäller antalet lotter räknar du säljare och tid. Tio personer som säljer 40 lotter var är 400, inte 2000. Att skriva ut för mycket kostar papper och ger fler nummer utan ägare vid dragningen.",
            ]},
            {"titulo": "Kostnaderna som glöms bort", "paragrafos": [
                "Räkningarna brukar gå fel nedåt. Utöver vinsterna ska du tänka på papper och bläck eller tryckeriets faktura, tillståndet om det krävs och eventuella betalningsavgifter du använder. Lägg ihop allt i {t:web_calc_outros_custos}.",
                "En donerad vinst kostar inga pengar, men kom överens om vem som lämnar den och till när. Om gåvan uteblir måste föreningen köpa den, så gör en andra beräkning med det beloppet med.",
                "Jämför scenarier innan du bestämmer dig. Med kostnaderna på 3 000 kr från exemplet ger 500 lotter à 10 kr som säljs till 70 % en kvarvarande summa på 500 kr. Till 20 kr, med samma andel, blir det 4 000 kr. Tror du att bara hälften säljs till 20 kr, blir det ändå 2 000 kr, fyra gånger mer.",
            ]},
            {"titulo": "Efter försäljningen: kontrollera pengarna", "paragrafos": [
                "På samma sida jämför avsnittet {t:web_reconciliar_titulo} de inlämnade pengarna med de förväntade. Skriv priset, hur många lotter personen sålde och hur mycket den lämnade in. Sålde någon 40 till 20 kr väntar du dig 800 kr; lämnar hen in 760 kr saknas 40 kr.",
                "Att göra det säljare för säljare, när de lämnar in, sparar letandet efter differensen på slutet, när ingen längre minns.",
            ]},
            {"titulo": "Från kalkylatorn till lotterna", "paragrafos": [
                "När siffrorna stämmer tar knappen för att skapa lotterna dig till {criar:generatorn} med intervallet redan ifyllt. Där ser du, om du fyller i {t:web_preco_cada}, igen vad lotteriet ger.",
                "Kalkylatorn tar inte med skatter och känner inte till reglerna där du bor. För ett stort lotteri bör du prata med den som sköter föreningens bokföring och kontrollera tillståndet hos de lokala myndigheterna.",
                "Spara värdena du använde tillsammans med protokollet eller bokföringen. Nästa år vet du vad du spenderade, hur många lotter som sattes ut och hur många som faktiskt såldes, och procenten slutar vara en gissning. Sålde ni 310 av 500 det första året, börja det andra med 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Verifierings-QR-kod på varje lott",
        "resumo": "Vad generatorns QR-kod bekräftar när den skannas, vad den inte bekräftar, hur du slår på den och hur du undviker bråk vid dörren och vid dragningen.",
        "seccoes": [
            {"titulo": "Vad det är", "paragrafos": [
                "Generatorn kan lägga en QR-kod i ett hörn på varje lott. Varje kod är unik och signerad: den kopplar samman lotteriet, serien och numret. Den som skannar den med telefonens kamera öppnar en enkel sida som visar vilket lotteri och vilket nummer den tillhör och om koden är giltig.",
                "Om någon hittar på ett nummer eller ändrar innehållet i koden stämmer inte signaturen, och sidan säger att koden är ogiltig eller har ändrats. Ingen app eller speciell utrustning behövs.",
            ]},
            {"titulo": "Vad den inte bekräftar", "paragrafos": [
                "Var tydlig mot alla. Sidan säger inte att lotten är betald eller att den har vunnit: det är fortfarande arrangörens sak. En lott som kopierats eller gjorts om av någon annan visar samma kod, så QR-koden ensam kan inte avgöra vem som har rätt.",
                "Vid tvivel är det talongen och försäljningsregistret som avgör: vem som fick numret, när hen betalade och till vem. QR-koden hjälper till att bekräfta uppgifterna på lotten, men den ersätter inte registret.",
            ]},
            {"titulo": "Så slår du på den", "paragrafos": [
                "På sidan {criar:för att skapa lotteriet} väljer du mall och nummer som vanligt. Om mallen är en enda lott som upprepas på arket visas rutan {t:web_qr} bland alternativen. Bocka i den. Under {t:web_qr_posicao} håller alternativet {t:web_precario_auto} sig undan numren; du kan också välja ett hörn och ändra {t:web_qr_tamanho}. Kontrollera alltid förhandsvisningen, så att koden inte täcker något viktigt.",
                "Det finns en egen gräns: upp till {max_qr} nummer per begäran med QR-koder, färre än de {max_numeros} som gäller utan. Om rutan inte visas har mallen redan flera lotter per sida, eller så är alternativet inte aktiverat i tjänsten.",
            ]},
            {"titulo": "Lotteriets identifierare", "paragrafos": [
                "När du slår på QR fylls fältet {t:web_qr_id} i med åtta tecken. Det visas på sidan som koden öppnar och skiljer ditt lotteri från andra med samma namn: det finns gott om ”Julens lotterier”.",
                "Ange den på affischen eller i föreningens sociala medier, så att köparna kan jämföra. En matchning visar bara att det är samma lotteri, inte att lotten är äkta. Spara den också för dig själv: för att skriva ut om samma lotteri måste du använda samma identifierare.",
            ]},
            {"titulo": "Testa innan du skriver ut allt", "paragrafos": [
                "Skriv ut ett ark i 100 % och läs två eller tre koder med olika telefoner. Om de är svåra att läsa, gör QR-koden större eller flytta den till en ljus yta. Blankt papper och svagt ljus gör skanningen svårare.",
                "Kontrollera att numret på sidan är detsamma som det tryckta på lotten. Det tar en minut och fångar till exempel ett gammalt ark som har blandats med de nya.",
            ]},
            {"titulo": "Så använder du den på dagen", "paragrafos": [
                "Vid en trängsel dörr skannar du koderna på de lotter som väcker frågor, inte alla. Jämför tre saker: lotteriets namn, identifieraren och numret. Sedan letar du upp numret på kontrollbladet.",
                "När du lämnar ut en vinst ber du om lotten, kontrollerar motsvarande talong och först därefter QR-koden. För dragningen i sig finns {sorteio:dragningssidan}. Om två lotter dyker upp med samma nummer avgör försäljningsregistret, inte vem som visar koden först.",
            ]},
            {"titulo": "Skriv om utan förvirring", "paragrafos": [
                "Ibland saknas ett block eller skrivaren förstör ett ark. Skapa bara det saknade intervallet igen, med samma filnamn, samma prefix och samma identifierare. Då säger sidan bakom koden samma sak som de lotter som redan har delats ut.",
                "Förstör de förstörda arken. Två identiska lotter i omlopp är precis den konflikt du ville undvika, med eller utan QR-kod.",
            ]},
            {"titulo": "Behöver du verkligen QR?", "paragrafos": [
                "För ett klasslotteri med 100 lotter sålda till klasskamrater och familj räcker talongen gott. En QR-kod är värd besväret när lotterna går genom många händer, säljs till främlingar eller har en värdefull vinst, och när någon kontrollerar dem vid dörren.",
                "Om du använder den, förklara för säljarna vad den gör och vad den inte gör. En mening räcker: den bekräftar lottens uppgifter, inte betalningen. Då lovar ingen köparen mer än så.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "En lottdragning som vem som helst kan kontrollera",
        "resumo": "Så drar du lottens nummer på ett upprepbart sätt: en offentlig kod från drand, osålda nummer som utesluts, flera vinster och en länk för att kontrollera.",
        "seccoes": [
            {"titulo": "Varför det uppstår misstankar", "paragrafos": [
                "Någon drar en lapp ur en påse, skattmästarens brorson vinner, och några tror inte på det. Även när allt var ärligt har de som inte var där inget sätt att veta. Lösningen är inte att be om förtroende, utan en dragning som kan upprepas.",
                "Sidan {sorteio:dragning} fungerar så. Resultatet beror bara på fyra saker: nummerintervallet, de nummer som lämnas ute, hur många som dras och en offentlig dragningskod. Med samma uppgifter blir resultatet alltid detsamma, på vilken telefon som helst. Beräkningen görs i webbläsaren.",
            ]},
            {"titulo": "Den offentliga dragningskoden", "paragrafos": [
                "Den som fritt valde koden kunde prova flera tills resultatet passade. Därför ska koden bara vara känd efter att försäljningen stängt, och ingen ska kunna styra den.",
                "Vårt förslag är drand, en offentlig källa för slumpmässiga tal som publicerar ett nytt värde med jämna mellanrum. Knappen {t:web_sorteio_drand} fyller i något som börjar med ”drand:”, med rundans nummer och dess värde. Om du använder knappen kopplas din webbläsare till en extern tjänst, som tar emot din IP-adress.",
                "Det viktiga är att tillkännage det i förväg: ”dragningen görs på lördag kl. 21, efter att försäljningen stängt, med drand”. Om du skriver en kod för hand måste det vara något som ingen kontrollerar.",
            ]},
            {"titulo": "Steg för steg", "paragrafos": ["I exemplet såldes numren 1 till 500, med några undantag, och det finns tre vinster."], "lista": [
                "Skriv 1 i {t:de} och 500 i {t:ate}.",
                "I {t:web_sorteio_quantos} skriver du 3.",
                "I {t:web_saltar} skriver du de osålda, till exempel 13, 100-110.",
                "Visa listan för deltagarna innan du hämtar koden.",
                "Vid den utlysta tiden trycker du på {t:web_sorteio_drand}.",
                "Tryck på {t:web_sorteio_sortear} och läs numren i den ordning de kommer.",
            ]},
            {"titulo": "En vinst i taget", "paragrafos": [
                "Om du vill skapa spänning och dra varje vinst vid ett eget tillfälle bockar du i {t:web_sorteio_premios}. Varje vinst får då sin egen kod och kontrolleras för sig. Knappen {t:web_sorteio_ler_voz} läser upp numret, vilket hjälper i en bullrig lokal.",
                "Om lotteriet har serier, som A- och B-, kom överens i förväg om varje serie ska ha en egen dragning. Sidan drar nummer, inte bokstäver.",
            ]},
            {"titulo": "Ett exempel på ett tillkännagivande", "paragrafos": [
                "Sätt något i stil med detta på affischen och i de sociala medierna: ”Försäljningen stänger på lördag kl. 20. Dragningen kl. 21 i föreningslokalen, med drand-koden som hämtas i just det ögonblicket. Osålda nummer lämnas ute och listan sätts upp i förväg.” Allt är överenskommet innan det finns en vinnare, och det är det som ger resultatet tyngd.",
            ]},
            {"titulo": "Det här gör inte dragningen", "paragrafos": [
                "En webbsida som drar nummer ger inte lotteriet någon rättslig giltighet och ersätter inte ett tillstånd. Där ett tillstånd krävs kan myndigheten som utfärdar det kräva en annan dragningsmetod eller oberoende vittnen. Kom överens om metoden med den innan du säljer.",
                "Den vet inte heller vem som köpt vad. Nummer går in, nummer kommer ut. Listan över vem som betalat är fortfarande din, på kontrollbladet eller i CSV-filen. Innan du lämnar ut en vinst stämmer du av talongen mot numret.",
            ]},
            {"titulo": "Dela och kontrollera", "paragrafos": [
                "Efter dragningen kopierar eller delar du länken med {t:web_sorteio_partilhar}. Den som öppnar den ser samma uppgifter och samma resultat, även om hen inte var i lokalen. Publicera också intervallet, listan över de lämnade numren och koden.",
                "Den som vill gå längre kan kontrollera rundans värde på drand och göra om beräkningen med metoden som beskrivs på sidan, utan att behöva den här webbplatsen.",
                "Till ceremonin kan du också ladda ner ett {t:web_cartao_titulo}, med vinsten och det dragna numret, att visa på scenen.",
            ]},
            {"titulo": "Vad du ska säga i lokalen", "paragrafos": [
                "Förklara dragningen på tre meningar innan du trycker på knappen: det här är de sålda numren, koden kommer från en källa som ingen av arrangörerna kontrollerar och vem som helst kan göra om dragningen hemma med länken. Visa sedan skärmen eller din telefon för de närmaste.",
                "Dra inte om för att vinnaren inte är på plats. Det som kom ut gäller. Skriv i reglerna, innan du säljer, vad som händer med en vinst som ingen hämtar och hur länge den kan hämtas. Har du inga lotter än? {criar:Skapa dem här}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Lottgenerator utan konto: vad som sparas",
        "resumo": "Ingen registrering och inget lösenord. Ta reda på vad som händer med mallen, PDF-filerna och det som stannar i webbläsaren, och hur du raderar allt.",
        "seccoes": [
            {"titulo": "Ingen registrering", "paragrafos": [
                "För att göra lotter borde det inte krävas att man lämnar en e-postadress. Generatorn har inga konton och inga lösenord: du öppnar sidan, laddar upp filerna, väljer numren och laddar ner. En skola, en förening eller ett tryckeri använder den på samma sätt.",
                "Att det inte finns något konto har en konsekvens som är bra att känna till: det finns inget arkiv för dig på webbplatsen. PDF-filen du laddade ner är din kopia. Spara den.",
            ]},
            {"titulo": "Vad som händer med dina filer", "paragrafos": [
                "Mallen och siffrorna går till en tillfällig session på servern, eftersom PDF-filerna skapas där. De raderas efter {min} minuter utan aktivitet, eller direkt när du trycker på {t:limpar}. Webbplatsen varnar när sessionen snart går ut och låter dig fortsätta.",
                "Om du stänger sidan av misstag och kommer tillbaka strax efteråt i samma webbläsare kan sessionen återupptas. Efter tidsgränsen laddar du upp filerna igen.",
            ]},
            {"titulo": "Rensa allt", "paragrafos": [
                "Knappen {t:limpar} raderar mallen, siffrorna och de skapade filerna och återställer fälten. Den tar också bort kopian av siffrorna som sparats i webbläsaren. Använd den på en delad dator, till exempel på biblioteket, i skolan eller på föreningens kontor.",
                "Ladda ner PDF-filerna först. När allt är rensat kan de inte återställas.",
            ]},
            {"titulo": "Vad som stannar i din webbläsare", "paragrafos": [
                "För att du inte ska behöva göra om arbetet minns webbläsaren språket, temat och de senaste värdena i formuläret och kan spara siffrofilen. Inget av det hamnar på ett konto.",
                "Om du trycker på {t:web_guardados_guardar} sparas mallen, siffrorna och alternativen under ett namn i avsnittet {t:web_guardados_titulo}, bara i den här webbläsaren. För att flytta dem till en annan enhet kan du begära en kod: det är bara namnet och alternativen som följer med, aldrig filerna, och koden gäller i 90 dagar.",
                "Två typer av länkar sparar också något. {t:web_copiar_ligacao} lägger numren och alternativen i själva adressen. Att dela en design från {editor:editorn}, där det finns, sparar den i 90 dagar utan bilderna.",
            ]},
            {"titulo": "Vad webbplatsen räknar", "paragrafos": [
                "För att veta om tjänsten används räknas: besök, skapanden, nedladdningar, språk, tema, skärmtyp och landskod. Policyn säger att IP-adresser, filnamn och deras innehåll inte lagras. IP-adressen används i minnet en stund för att begränsa anrop och stoppa missbruk, och webbhotellet kan registrera den i sina tekniska loggar.",
                "Det som gäller är {privacidade:integritetspolicyn}. Läs den, särskilt om du företräder en skola eller en organisation med egna regler för uppgifter.",
                "I artiklarna på bloggen kommer videobilden från den här webbplatsen. YouTube-spelaren öppnas först när du klickar på den, och från den stunden pratar din webbläsare med YouTube.",
            ]},
            {"titulo": "Att arbeta i flera händer", "paragrafos": [
                "Utan konton delar man via filer. Den som förbereder lotteriet skickar PDF-filen till den som skriver ut och CSV-listan till den som registrerar försäljningen. För att någon annan ska kunna göra samma arbete skickar du med mallen, siffrofilen och den kopierade länken, som bär numren och alternativen.",
                "Varje webbläsarflik har sin egen session, så du kan förbereda två olika lotterier bredvid varandra utan att det ena ersätter det andra.",
            ]},
            {"titulo": "Gränserna", "paragrafos": [
                "Gratis och utan konto betyder inte obegränsat. Varje fil kan vara upp till {upload_mb} MB, varje begäran upp till {max_numeros} nummer, det finns en gräns för antal begäranden per minut, och servern gör en skapning i taget. För ett vanligt lotteri märker du knappt av det.",
                "Om du oroar dig för köparnas uppgifter kan du notera att generatorn inte frågar efter dem. Listan med namn och kontakter är din: den ligger i CSV-filen eller på papper. Hantera den varsamt, samla bara in det du behöver och förstör den när den inte längre behövs.",
                "När du är redo, {criar:börja här}. Om du har frågor finns de {faq:vanliga frågorna}.",
            ]},
            {"titulo": "En rutin för en gemensam dator", "paragrafos": [
                "På en föreningslokal används samma dator av flera personer. En kort rutin förhindrar att en persons arbete dyker upp för nästa:",
            ], "lista": [
                "Skapa PDF-filerna och ladda ner ZIP-filen.",
                "Kopiera filerna till en minnespinne eller skicka dem till den som ska skriva ut.",
                "Tryck på {t:limpar}.",
                "Radera ZIP-filen från mappen för nedladdningar, eftersom den tillhör datorn och inte webbplatsen.",
            ]},
        ],
    },
}
