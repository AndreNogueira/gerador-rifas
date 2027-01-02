# Changelog (sammanfattning på svenska)

Översatt sammanfattning av `../CHANGELOG.md`: samma versioner, avsnitt och punkter, kortare. Hela texten finns på portugisiska.

## 4.0.0 — 2026-12-19

- Nu kan du [göra dragningen](/sorteio), dela resultatet och ladda ner vinnarkortet.
- Nu kan du [göra festaffischen](/cartaz), i A4, A3 eller A2.
- Nu kan du [planera en aktivitetskalender](/calendario-de-atividades), klar att skriva ut.
- Nu kan du [spara mallen och inställningarna under ett namn](/criar), i ”Mina sparade”.
- Nu kan du [välja lottens design i ett galleri](/criar), utan att öppna Canva.

### Nytt
- **[Guide med löst exempel](/exemplo-de-rifa-resolvido)**: ny sida med ett fullständigt, påhittat fall från början till slut — en skolas jullotteri, med målet, priset, upplagan, en serie per klass, tre veckors försäljning och dragningen, allt med konkreta siffror.
- **[Guide «lotteri eller annat sätt»](/rifa-ou-outra-forma-de-angariar-fundos)**: ny sida som jämför ett lotteri med kakförsäljning, crowdfunding och extra avgift — insats, avkastning och redovisning för varje metod.
- **Kampanjlänk på QR-kontrollsidan**: sidan som bekräftar en lotts kod visar nu även en länk till webbplatsen, med en inbjudan att skapa ett eget lotteri gratis.
- **Valfri signatur på lotten**: ny kryssruta (avstängd som standard) som visar webbplatsens adress på en liten rad längst ner på varje lott, så att den som fotograferar eller sparar lotten också hittar generatorn.
- **Ny startsida**: `/` förklarar nu tjänsten; generatorn flyttar till `/criar`, med omdirigeringar från gamla länkar.
- **Omorganiserad toppmeny** efter kategori (Skapa, Lär dig, Verktyg), nu över hela sidhuvudets bredd.
- **Cookiemeddelande**: språk, tema och kontrast sparas nu i cookies, med ett diskret meddelande första gången.
- **Aktivitetskalender**: nytt verktyg för att planera flera veckodagar, var och en med egen inställning.
- **Numrerade etiketter med egen mall**: storlek och format valbart, automatisk numrering.
- **Blogg**: sida på `/blog`, på 23 språk, med en lång artikel för var och en av kanalens nio videor. Videon kopplas till YouTube först när man klickar på den.
- **Festaffisch**: ny generator i A4/A3/A2, med festens program, egen bakgrundsbild och en QR-kod (till exempel till prislistan).
- **Läsa upp det dragna numret**: knapp på Dragningens sida.
- **Vinnarkort**: PDF med priset, det dragna numret och verifierings-QR-koden.
- **Beställningsblankett för tryckeriet**: ensidig PDF med partiets specifikationer.
- **Färdigt WhatsApp-meddelande** till köparen, med lottnumret och dragningstiden.
- **Avstämning av kontantförsäljning** i lönsamhetskalkylatorn.
- **Lotteri med flera priser**, var och en med en egen verifierbar offentlig kod.
- **API: självbetjäningsanslutning** till nycklar med liten kvot, utan att kontakta ägaren.
- **API: callback när partiet är klart**, istället för bara periodisk avfrågning.
- **API: förfrågningsfönster, idempotensnyckel, kostnadsfri validering, kuponger och etiketter per parti**.
- **API-presentationssida** (`/api-publica`, länkad i sidfoten) som förklarar vad den är till för och länkar till Swagger-dokumentationen, där en nyckel redan kan begäras.
- **Mina sparade**: en ny knapp sparar mallen, siffrorna och alla inställningar under ett namn, för återanvändning senare — allt stannar i webbläsaren. Bara om du begär en kod (giltig i 90 dagar) för att föra över inställningarna (inte filerna) till en annan enhet sparar servern de inställningarna och namnet.
- **API-nyckel utan att vänta på någon:** den som begär en nyckel får en kod och hämtar den själv, en enda gång, efter godkännande. Utan konto eller e-post.
- **Guider med författare och datum:** varje guide anger vem som skrev den och när den uppdaterades.
- **Ägarens panel:** genererade lotterier per storlek, robotar räknade för sig och en varning när genereringar misslyckas, även om databasen ligger nere.
- **Dela dragningens resultat:** en knapp skickar numren och länken så att vem som helst kan kontrollera dem.
- **Blad till kommunen:** guiden om dragningen beskriver metoden på ett blad, att skriva ut och bifoga tillståndsansökan.
- **Hur många lotter får plats på ett A4-ark:** guiden om antalet lotter har en tabell med flera storlekar.
- **Canva och Word:** vanliga frågor förklarar hur man numrerar lotter gjorda i de programmen.
- **Redigeraren i mobilen:** en lista väljer valfritt element på lotten, utan att du behöver träffa det med fingret på bilden.
- **Mindre lotter:** välj 5, 8 eller 10 lotter per A4-ark i galleriet och se direkt hur många ark som går åt.
- **Pris och tillstånd på lotten:** två valfria fält i galleriets designer. Tillståndsnumret skrivs ut med liten stil.
- **Hur mycket ni får in:** skriv priset per lott och se summan, om ni säljer alla.
- **Börja med en design:** tryck på en design på startsidan för att öppna generatorn med den redan vald.
- **Lotteriets id-kod i QR-koden:** skiljer ert lotteri från andra med samma namn. Spara den för att kunna trycka om samma lotteri.
- **Citera en kommentar:** när ni kommenterar kan ni låta oss citera den. Det är valfritt och avstängt från början.
- **Lottmallar att skriva ut:** en ny sida med de 25 designerna efter tillfälle; var och en öffnar generatorn med designen redan vald.
- **Lottlista med 100 rutor:** ett A4-ark med 100 rutor, från 00 till 99 eller från 1 till 100, för att för hand skriva namnet på den som tar varje nummer. Längst ner länkar det till dragningen.
- **Guide för tryckerier:** en sida för dem som trycker lotterier åt kunder, från beställning till leverans, länkad från startsidan, från API:t och från beställningsblanketten.
- **Numrera per bunt:** skär arken i varje PDF tillsammans så ligger varje bunt lotter redan i ordning. Väljs under ”Nummerordning”.
- **Utlämningsblad för häften:** ange hur många lotter varje häfte har och ladda ner en PDF med en rad per häfte och plats för säljare, datum, sålda, återlämnade och signatur.
- **Dra bara bland sålda lotter:** öppna lottlistan eller klistra in numren i [dragningen](/sorteio), så är bara de med. Namnen lämnar inte din enhet, och den som får länken kan kontrollera vilken lista som användes.
- **Dragning i helskärm:** att visa på festen. I [dragningen](/sorteio) visas titeln, en kort nedräkning och vinstnumret jättestort, ett pris i taget.
- **Numrera i steg om 2 och suffix:** räkna i steg om 2, 5 eller något annat tal och lägg till en text efter siffrorna (0001-A). Finns under ”Steg mellan numren” och ”Suffix”.
- **[Namnbrickor, diplom och bordskort](/crachas-e-certificados):** klistra in en namnlista och ladda ner en enda A4-pdf; långa namn krymper och listan sparas inte.
- **Tavla med lediga och upptagna nummer:** på [tavlan](/quadro-de-numeros) markerar du nummer som är tagna, delar en bild med bara nummer och drar till sist bland de upptagna. Namnen stannar på din enhet.
- **Text på lottens baksida:** skriv reglerna, hämtningen av vinster eller kontaktuppgifterna i ”Text på baksidan”, så har PDF-filen efter varje ark dess baksida, klar för dubbelsidig utskrift.
- **Bild av dragningen:** gör i [dragningen](/sorteio) en kvadratisk eller stående bild av resultatet för sociala medier. Dina dragningar sparas i en lista bara på den här enheten.
- **Lottkvitto som bild:** i meddelandet till köparen kan du göra en bild med lotteriets namn, numret och dragningsdatumet att dela eller ladda ned. Utan köparens namn och pris, och med uppgiften att den inte ersätter papperslotten.
- **Dra namn:** klistra in en namnlista i [dragningen](/sorteio) och snurra hjulet, eller se namnen rulla förbi om listan är lång. Du kan ta bort dem som redan dragits, och namnen lämnar inte enheten om du inte ber om det.
- **[Bingobrickor och dragning](/cartoes-de-bingo):** brickor med 75 eller 90 nummer, eller med ord, alla olika och i en enda pdf. Dra numren i helskärm, med röst, och kontrollera vinnarens bricka. Inga penningbelopp.
- **Färdigperforerade ark:** välj format efter mått, skriv ut testsidan och rätta till skrivarens förskjutning: varje lott hamnar på sitt kort.
- **Dragningen på din webbplats:** i [dragningen](/sorteio) ger ”Visa på min webbplats” HTML-koden för att visa resultatet, eller en tom dragning, på föreningens sida. Den använder inga kakor och sparar inget.
- **Streckkod på lotten:** numret i Code 128, så att en läsare skriver in det åt dig, på gallerimallarna och de numrerade etiketterna. Den ersätter inte QR-koden för äkthetskontroll.
- **Numrerade armband:** de numrerade etiketterna har nu storleken ”Pappersarmband” (19 × 256 mm, 10 per A4-ark), med tom klisterände och väl synligt nummer.
- **[Listor för festen](/folhas-de-organizacao):** fyll i på skärmen, eller skriv ut tomma, listor för närvaro, uppgifter och ”vem tar med vad” som A4-pdf.
- **Bordsplacering:** klistra in namnen i [bordsplaceringen](/mapa-de-mesas), fördela dem på borden och skriv ut planen och listan. Den varnar när platser saknas, och namnen stannar på din enhet.
- **Lag, par och hemlig julklapp:** klistra in namnen i [lottningen](/sorteio) och bilda lag eller par, eller lotta hemlig julklapp med regler för vem som inte får dra vem. Var och en får sin länk och namnen skickas inte till vår server.
- **Inbjudan för mobilen och kalender:** i [festaffischen](/cartaz) kan du ladda ner en kvadratisk eller stående bild och en fil för Googles, Apples eller Outlooks kalender.
- **Ett namn på varje lott:** öppna ett kalkylblad som CSV och välj kolumn och läge: varje rad blir en lott. Långa namn krymper, du får veta om det är för många eller för få rader och listan sparas inte.
- Vid dragningen kan du nu hämta exakt den tid eller runda i drand som du meddelat, och resultatet visar runda och tid.

### Förbättrat
- **Handledning och Hjälp slogs samman** till ett enda avsnitt.
- **Adminpanel**: tabellen med dagliga poster är nu paginerad.
- **Rapportmejl förenades**; fler länder och botar visas med namn i statistiken.
- **Uppskattning av pappersark** i sammanfattningen, innan generering.
- **Licensmeddelande** i generatorns första steg.
- **API: rubriker för förfrågningsgräns** i alla svar.
- **Varning om snart utgången session**: i steget "Skapa" varnar en diskret notis när bara några minuter återstår innan sessionen upphör på grund av inaktivitet, med en knapp för att fortsätta utan att förlora arbetet.
- **Mer utförlig startsida**: så fungerar det i tre steg, användningsfall med länkar till guiderna och en sammanfattning av vanliga frågor.
- **Startsida med bilder**: det numrerade arket, ett utsnitt av varje steg och designer från galleriet, på valt språk. Texterna är kortare.
- **Inget Microsoft Clarity längre**: webbplatsen använder inte längre detta besöksanalysverktyg, som satte tredjepartscookies.
- **Offentlig dragningskod**: guider, hjälp och vanliga frågor rekommenderar nu drands offentliga slump i stället för lotteriet.
- **Sidorna visas snabbare:** sidhuvudet syns på under en sekund, även på långsamt nät, och sidorna hoppar inte längre när de laddas.
- **Installerad app:** öppnar direkt i generatorn, på valt språk, och fungerar utan nät redan efter första besöket.
- **Menyn ”Skapa” syns på bärbara datorer:** i sidhuvudet blir språket en jordglob med kod.
- **Kalkylatorn:** resultaten framhävs, värden som ”1 500” eller ”2 €” förstås, och den varnar när något inte förstås.
- **Affischen:** A3 och A2 har samma uppbyggnad som A4, med stor text, och en lång rubrik bryts på två rader.
- **Varning innan exemplet används:** galleriet och affischen frågar innan man går vidare med exempeltexterna när inget har skrivits.
- **Öppet API:** dagskvoten kommer tillbaka när en sats misslyckas, och i dokumentationen kan man ladda upp filer och få felen förklarade.
- **Guider för skolor och föreningar:** de anger gränsen på 30 000 nummer, och skolguiden börjar med en sammanfattning av stegen.
- **Dragningen är lättare att förstå:** ”fröet” heter nu ”offentlig dragningskod”, och att hämta den från drand är första steget.
- **Frågar innan något raderas:** ”Börja om” och ”Rensa allt” ber om bekräftelse när det finns arbete att förlora.
- **Nedladdning:** knapparna visar att filen förbereds och laddar inte ner den två gånger.
- **Delning:** knappen i sidhuvudet skickar sidan du är på, och länkarna öppnas på ditt språk.
- **Guider länkade till verktygen:** stegen leder till dragningen, redigeraren, kalkylatorn och de andra sidorna.
- **Tillstånd i Portugal:** vanliga frågor säger att det söks hos kommunen (câmara municipal), med en länk till författningen.
- **Fel intill fältet:** i ”Skapa” visas förklaringen under det som behöver rättas, och ”Skapa PDF:er” utan namn tar er direkt till fältet.
- **Resultatet i sikte:** förloppet och de färdiga filerna hamnar direkt under ”Skapa PDF:er”, och skärmen tar er dit.
- **Skriv ut i rätt storlek:** vid nedladdning påminner vi om att välja ”Verklig storlek” eller 100 %.
- **Beställningsblad till tryckeriet:** det säger att numreringen redan finns i PDF-filen och har plats för perforeringen och blocken.
- **Integritetspolicy:** den säger hur länge allt sparas, vad som finns kvar i säkerhetskopiorna och när dragningen ansluter till en extern tjänst.
- **Fel i er webbläsare:** webbplatsen får veta att en sida har slutat fungera enbart genom tre koder, utan något som identifierar er.
- **Dragningen förklarad:** sidan säger hur man drar, varför resultatet går att kontrollera och hur man utelämnar osålda lotter.
- **Sammankopplade verktyg:** från prislistan, affischen, kalendern och kalkylatorn kommer man till generatorn, och kalkylatorn tar med antalet lotter.
- **Webbläsarfältet:** på mobilen får det det valda temats färg.
- **”Modelo” i stället för ”template”:** i den portugisiska versionen har Canva-filen nu samma namn på alla sidor.
- **Felmeddelanden:** de säger vad du ska göra härnäst, med namnen på Canvas knappar på ditt språk.
- **Startsidan, ”Om” och vanliga frågor:** alla anger 23 språk och förklarar bättre vad som händer med din mall.
- **Kontrollblad för försäljningen:** lotteriets namn och rubrikerna går att läsa på ryska, grekiska, polska, tjeckiska, kinesiska, japanska och koreanska.
- **Kalkylatorn:** över gränsen för antal nummer per beställning säger den hur många beställningar du ska dela upp i och förbereder den första.
- **Sökresultat:** sidbeskrivningarna är fylligare på flera språk.
- **Logotyp och QR på rätt plats:** med läget ”Automatiskt” hamnar de i ett ledigt utrymme på lotten. Om de täcker ett nummer varnar förhandsvisningen.
- **Priser som man skriver dem:** lottens pris och kalkylatorn känner igen fler valutor, som ”kr. 5” eller ”50.000đ”. Ett felskrivet pris avvisas i stället för att gissas.
- **Kuponger efter storlek:** i en prislista med två storlekar blir det en kupong för varje, med sitt eget pris.
- **Dragning och tillstånd:** guiden och vanliga frågor förklarar drand och påminner om att metoden i Portugal ska stämmas av med kommunen innan försäljningen.
- **Vinnarkortet:** tar emot lotteriets identifierare, och bildtexterna går bra att läsa på alla språk.
- **Ägarens panel:** målen som håller på att skrivas går inte längre förlorade, och ett kort databasavbrott lämnar inga hål i statistiken.
- **Enklare att skapa lotter:** det viktigaste syns; resten finns under ”Fler alternativ” och ”Listor och delning”, som öppnas av sig själva vid behov. Varje klart steg bockas av, du ser vad som saknas och efter nedladdningen föreslås kontrollblad och dragning.
- **Lugnare högst upp:** kommentarer och felrapporter finns i menyn och sidfoten länkar till licenserna.
- Startsidan visar nu i fyra kort vad du kan göra, fördelarna för sig och en beskrivning av varje verktyg.
- Titlarna och beskrivningarna i sökmotorer sätter nu lottgeneratorn först och nämner Canva mindre.

### Åtgärdat
- **Galleriets lotter på det valda språket**: ”Nr”, ”Namn:”, ”Tel.:” och exempeltexten kom alltid på portugisiska. Bokstäverna ”Đ”, ”Ď” och ”ď” skrivs inte längre ut som en ruta. Miniatyrerna i designväljaren följer också språket.
- **En säkrare webbplats**: nya gränser för enorma filer och bilder, trasiga PDF-filer och för många förfrågningar. IP-adresser syns inte längre i serverloggarna, och QR-sidan varnar för att en kopierad lott visar samma kod.
- **Två lotterier samtidigt:** varje flik har sitt eget jobb och designerna blandas inte längre.
- **Ladda om sidan:** prefix, nummer att hoppa över, namn och alla andra val finns kvar.
- **Nätet försvinner halvvägs:** genereringen säger till och återupptas själv, och ett fel tömmer inte längre sidan eller raderar det skrivna.
- **Meddelanden utan nät:** verktygen säger vad som misslyckades, och förhandsvisningarna kommer tillbaka med anslutningen.
- **Meddelandet om utgången session:** visas bara för den som förlorat filer, aldrig på sidor som inte genererar något.
- **Galleriets lotter:** en lång rubrik hamnar inte längre under numret, och alla vinster har samma text, läsbar även med 10.
- **Tydligare affisch:** föreningens namn och de fria raderna syns bra i alla designer, och utan rubrik anges vad som saknas.
- **Aktivitetskalendern:** varje dag har en jämn rad och valen använder temats färg.
- **Stor text och mobil:** att trycka i ett fält på iPhone zoomar inte längre sidan, och med dubbel textstorlek behöver man inte dra i sidled.
- **Tangentbordsnavigering:** fokusramen syns tydligt i sidhuvudet i alla teman, och sidhuvudet bryts inte längre på två rader.
- **Säkerhetskopian:** innehåller koderna från ”Mina sparade” och designer som delats via länk.
- **Dragningslänken:** leder alltid till resultatet som visades på skärmen, även om fälten ändras efteråt.
- **Sessionens filer:** försvinner inte längre efter 30 minuter medan sidan används.
- **Byta mall när servern är upptagen:** antingen byts allt eller så blir det som förut; de två blandas inte längre.
- **”Mina sparade”:** sparar alltid det som visas på skärmen och återställer alla inställningar, även QR-koden, signaturen och skärmärkena.
- **Prislistan:** varnar vid fältet när ett pris inte är giltigt, och att byta tillfälle raderar inte längre artiklar med pris eller foto.
- **Delad prislista eller design:** att öppna länken raderar inte längre det du höll på med; du kan gå tillbaka till ditt.
- **Vinnarkortet:** långa priser och nummer klipps inte längre av.
- **Skärmläsare och tangentbord:** de dragna numren läses upp, och ett foto till en artikel i prislistan läggs till utan mus.
- **Redigeraren på andra språk:** startmallen visas på webbplatsens språk.
- **Löst exempel:** guiden säger att fallet är påhittat och uträkningarna stämmer.
- **Stödsidor:** ändringsloggen fäller ihop äldre versioner, ”Kontakt” anger alltid en väg som fungerar, och ”Sidan hittades inte” leder till startsidan och guiderna.
- **Nummer bland andra ord:** om exempelnumret står i samma textruta som andra ord ligger de kvar på sin plats, och numret skrivs inte längre över dem.
- **Siffror med en färdig design:** den som använder galleriet ser dem inte längre som obligatoriska.
- **Texter med ”0001”:** galleriet förklarar vad som ska ändras när en text kan förväxlas med lottnumret.
- **Beställningsblad till tryckeriet:** det säger inte längre ”endast svart” när lotterna är i färg, och går att läsa på ryska, grekiska, kinesiska, japanska och koreanska.
- **Säkerhetskopior:** även över årsskiftet ersätts de efter 8 veckor.
- **Handledning:** alla ämnen ligger kvar på sidan, så webbläsarens sökning hittar dem.
- **Videor:** de som såg vita ut före uppspelning har nu en omslagsbild.
- **Singular och plural:** med en enda lott står det nu ”1 nummer” och ”1 sida”, och filstorleken använder decimaltecknet på ditt språk.
- **Pengar i kalkylatorn:** i Portugal skrivs det ”1500,00 €”, och vinsten visar den procent som använts i beräkningen.
- **Aktivitetskalendern:** den börjar på dagens datum där du befinner dig, och ”Lägg till dag” upprepar inte längre dagar.
- **Affischens titel:** den går att läsa med vilka färger du än väljer.
- **Länkar och koder:** när det inte går att spara eller öppna säger meddelandet just det, och en länk som inte gäller en design ger inte längre ett oväntat fel i redigeraren.
- **Utan JavaScript:** meddelandet visas på sidans språk, och länkarna till Villkor, Integritet och ändringsloggen finns också där.
- **Integritetspolicyn:** den säger att namnet på en sparad post också ligger kvar på servern när du begär en kod.
- **Tillstånd i Brasilien:** i brasiliansk portugisiska hänvisar guider, vanliga frågor och generatorns varning till Ministério da Fazenda, och inte till kommunen.
- **Sessionen har gått ut:** sidan varnar och tar bort nedladdningen som inte längre fungerade.
- **Förhandsvisning:** rubriken visar siffrorna som finns på arket, även vid hopp och serier, och när servern är upptagen försöker den igen av sig själv.
- **Många lotter per ark:** med fler än 24 frågar ”Skapa PDF:er” alltid efter bekräftelse.
- **Mallar med sidan roterad 90 grader eller beskurna:** siffrorna blir raka, eller så säger sidan varför PDF:en inte duger.
- **Liknande serier:** ”a-” och ”A-” raderar inte längre varandras filer, och ett prefix med snedstreck fungerar nu.
- **Lotterinamnet i QR:** bokstäver med accenter behålls, utan accenter, i stället för att försvinna.
- **Ogiltiga värden:** vissa gav ett oväntat fel; nu säger meddelandet vad som ska rättas.
- **Lotteriredigeraren:** konturen följer de roterade texterna, och ”Duplicera” respekterar gränsen för bilder.
- **Affischexemplet:** följer formatet, färgerna, logotypen och bakgrunden du valde.
- **Prislistan utan förluster:** det du skriver medan ett foto förbereds finns kvar, och rubriken och kombinationerna följer språket.
- **Dragning med flera vinster:** drand-koden går till rätt vinst, och ett tomt fält räknas inte längre som noll.
- **En enda lott:** i beloppet som ska samlas in står ”1 lott”, och varningarna innehåller inte längre ord med ”(s)”.
- **Windows-appen (nästa version):** att byta tema eller språk stänger inte längre prislistan, affischen, kalendern eller redigeraren, och att avsluta med osparade ändringar frågar först. Sparade filer öppnas som förut.
- **Integritetspolicyn:** säger vad som händer när du tittar på en YouTube-video i bloggen.
- **Serier i färdiga mallar:** prefixet (”A-”) får plats i nummerrutan och på kontrolldelen utan att täcka ”Nr”.
- **Sessionsmeddelandet:** ”upphör snart” visas inte längre medan du skriver i generatorn.
- **Bilder i affischen och redigeraren:** meddelandet om en nekad bild anger rätt gräns, och redigeraren går aldrig över 5 bilder.
- **Prislistan i Windows-appen (nästa version):** att öppna en fil eller välja ett annat tillfälle raderar inte längre ditt arbete utan att fråga.
- **Texter:** rättade är brasiliansk portugisiska, hämtningsetiketterna på ryska, polska och ukrainska och det guiden säger om utfall.
- **Tillgänglighet och utseende:** bättre kontrast i vissa teman, val som är lättare att trycka på i mobilen, bättre stöd för skärmläsare och tangentbord, och sidan glider inte längre i sidled med långa namn i kommentarerna eller i Safari.
- **Generator och QR:** felmeddelandena anger rätt gräns, du varnas när lotteriets namn tappar bokstäver på QR-sidan, en ändrad kod ser inte längre bekräftad ut, galleriet säger hur många PDF-filer det blir och förhandsvisningen uppdateras när du laddar om en mall.
- **Nedladdade filer:** namnet är på webbplatsens språk.
- **Prislista, kalender och redigerare:** med två storlekar överlappar inget längre, tider och etiketter är lättare att läsa, på hindi öppnas sidorna utan fel, en ny aktivitet börjar på en dag som räknas, varje flik behåller sin prislista, den gamla länken försvinner efter ändringar och i redigeraren kan du skriva bredd, höjd och textstorlek.
- **Texter:** knappnamn rättade på ukrainska, tyska och svenska, brasiliansk portugisiska utan rester från Portugal, kinesiska meddelanden utan ”statligt lotteri”, ”1 artikel” i singular och guider med prefix som generatorn godtar.
- Windows-appen: i redigeraren rättas ett omöjligt mått direkt i stället för att layouten fryser; i kalendern börjar en ny aktivitet den första dagen som räknas och etiketten ”Räknas inte” syns i sin helhet.
- På nederländska, italienska, rumänska och katalanska tilltalar texten nu läsaren på samma sätt överallt: i gränssnittet, guiderna och hjälpsidorna.

## 3.104.0 — 2026-12-04

### Nytt
- **Felordlista i administrationspanelen** (fliken "Erros"): varje signatur i felboken får nu en förklaring på enkelt språk om vad den vanligtvis betyder och om ägaren kan ignorera den eller måste kontrollera koden, bredvid typ, rutt, klass och plats som redan visades. Inga nya data: det tolkar bara det panelen redan hade.

## 3.103.0 — 2026-12-03

### Förbättrat
- **Fler länder och namngivna bottar i statistiken:** dagsrapporten och adminpanelen visar nu namnet på alla länder (tidigare hade bara ett tjugotal ett namn) och, för bottbesök, namnet på kända bottar (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot eller "Annan bot"). Den råa user-agent-strängen sparas aldrig: bara detta namn från en sluten lista når statistiken.

## 3.102.0 — 2026-12-03

### Nytt
- **Ny sida «Vanliga frågor»** (`/perguntas-frequentes`, i menyn «Hjälp»): 12 riktiga frågor och svar om tjänsten — om den är gratis, konton, vad som händer med uppladdade filer, nummer- och storleksgränser, vad QR-koden på lotten bevisar, hur dragningen är kontrollerbar, mobil och app-installation, språk, Windows-appen och tillstånd för lotteri. På alla 23 språk, med strukturerad `FAQPage`-data.

## 3.101.0 — 2026-12-03

### Nytt
- **Lönsamhetskalkylator för lotteriet** (`/calculadora-de-rifa`): ett planeringsverktyg, bara i webbläsaren, för att räkna ut vinsten innan du bestämmer lottpriset — ange kostnaden för vinsterna, andra kostnader, lottpriset och hur många du räknar med att sälja, och se intäkten, vinsten och hur många lotter du måste sälja bara för att täcka kostnaderna.

## 3.100.0 — 2026-12-03

### Nytt
- **Ny ordlista för lotteritermer** (`/glossario-de-rifas`): en referenssida som enkelt förklarar termerna från sajten och generatorn — serie och prefix, talong, utfall, kontrollblad, verifierbar dragning och dess frö, galleri med mallar, mall, skärmarkeringar, kontroll-QR-kod, nummer att hoppa över, ark och lott, sats i API:et, prislista, pollettvärdebevis, siffrorfilen, uthämtningslappar och malleditorn. Länkad från menyn «Hjälp» och indexet «Så gör du».

## 3.98.0 — 2026-11-28

### Förbättrat
- **Guiden ”Så ordnar du ett lotteri för föreningen” omskriven**: nämner inte längre andra målgrupper (klubbar, brandkårer) i sin egen inledning; handlar nu om styrelsen som redovisar för årsmötet, stadgarna, medlemsavgifterna och kassören som kontrollerar räkenskaperna före mötet.

## 3.97.0 — 2026-11-27

### Förbättrat
- **Guiderna "Så ordnar du ett lotteri för skolan" och "…för brandkåren" omskrivna**: de delar inte längre struktur och meningar med de andra guiderna per målgrupp. Skolguiden handlar nu om vem som bestämmer (föräldraföreningen eller skolans styrelse), skolkalendern (föräldramöte, terminsslut), och betonar, i själva texten och inte bara i ett tips, att aldrig skriva ett barns namn eller andra personuppgifter på lotten. Brandkårsguiden handlar om kårens egen styrelse eller ledning, en konkret anledning (ett fordon, slangar, skyddsutrustning), dörrknackningsförsäljning i uniform och verifierings-QR-koden som hjälper att behålla förtroendet hos dem som köper år efter år.

## 3.96.0 — 2026-11-27

### Förbättrat
- **Guiderna för klubben och grannskapsfesten har nu eget innehåll**: `/rifas-para-clubes` och `/rifas-para-festas` upprepar inte längre nästan samma text som de andra målgruppsguiderna; de handlar nu om vad som är specifikt för var och en — klubbens styrelse och färger, sponsorer; grannkommittén (eller bara en grupp grannar, utan formell förening) och vem som ansvarar för pengarna till dragningen.

## 3.95.0 — 2026-11-27

### Åtgärdat
- **Startsidans titel efter inläsning**: visade bara ”Gerador de Rifas” istället för den fullständiga titeln servern redan skickar till den som inte kör JavaScript; React återställer nu den rätta titeln.
- **Visuell förskjutning i sidhuvudet**: att mäta vad som får plats bredvid appens namn kunde för ett ögonblick få sidhuvudet att gå till två rader och trycka ner resten av sidan; den verkliga orsaken hittades (inte annonserna) och åtgärdades.

### Förbättrat
- **Startsidan tappar inte förklaringen eller guiderna efter montering**: ”Så fungerar det”, handledningen, videon, ”Om oss” och ”Så gör du”-guiderna finns nu också i själva sidan, inte bara i menyn ”Hjälp”.
- **Språk läses in parallellt**: att hämta gränssnittstexterna väntar inte längre på språklistan bara för att avgöra sidans språk, vilket snabbar upp det första innehållet på mobiler och långsamma uppkopplingar.
- **Guiden ”Så ordnar du ett lotteri för församlingen” med egnare röst**: beslut tillsammans med kyrkorådet, den verifierbara dragningen som svar på köparnas förtroende, och nämner inte längre en bestämd lokal myndighet (det varierar per region).

## 3.94.0 — 2026-11-26

### Åtgärdat
- **Liten text i mallgalleriet, på mobilen**: i panelen ”Ingen mall? Välj en från galleriet” visade listan ”Hur många vinster”, datumformatet och fältet ”text före datumet” text på 14 px, precis som de tre fält som redan åtgärdades i föregående version. Nu minst 16 px.
- **Steg 2 säger ”(krävs)” bara när det verkligen saknas**: när en mall väljs från galleriet (som redan har siffrorna klara) slutar steg 2:s rubrik att säga ”(krävs)” medan fältet är ifyllt.

### Förbättrat
- **Startsidans beskrivning kräver inte längre Canva**: beskrivningen som visas i sökmotorer nämnde bara Canva-mallen; nu säger den också att man kan välja en färdig mall från galleriet i stället.

## 3.93.0 — 2026-11-26

### Åtgärdat
- **Liten text i tre fält på mobilen**: fälten för max antal per fil, sifferfärg och filnamn visade text under 16 px, vilket gör att iOS Safari zoomar automatiskt vid fokus. Nu har de samma storlek som fälten bredvid.

### Förbättrat
- **"Om" säger nu vem som gör Lottgeneratorn**: när tjänstens ansvarige är angiven (samma inställning som för Villkor och Integritet) säger sidan "Om" nu vem som skapat och underhåller den, och att Windows-appen kom först.

## 3.92.0 — 2026-11-26

### Åtgärdat
- **Text för steg 4 (”Mål”) på webbplatsen**: handledningen och startsidan sa ”välj mappen där PDF-filerna sparas”, vilket bara stämmer i Windows-appen — på webbplatsen laddas filerna ner automatiskt via webbläsaren. Webbplatsens text nämner nu ingen mapp.

## 3.91.0 — 2026-11-26

### Förbättrat
- **Mallgalleriet har nu samma visuella vikt som att ladda upp mallen**: på startsidan är det att välja en redan klar design (utan Canva) inte längre en sekundär länk gömd under pdf-uppladdningen — den har nu en lika framhävd ruta.
- **Fler länkar mellan sidorna**: guiderna för dragningen och prislistan länkar nu till sitt eget verktyg (`/sorteio`, `/precario`) istället för till lottgeneratorn, och startsidan länkar nu också till guideindexet "Så gör du" (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Åtgärdat
- **Den portugisiska sidan byter inte längre språk själv**: att besöka en adress utan prefix (`/`, `/tutorial`, …) utan att webbläsaren anger portugisiska som språk — vanligt hos många sökmotorrobotar och vissa webbläsare — fick sidan att själv skriva om URL:en och allt innehåll till engelska. Utan prefix betyder nu alltid portugisiska, som avsett; de 21 språken med prefix fungerar som förut. `robots.txt` slutar också blockera `/api/linguas`, `/api/textos`, `/api/guia(s)` och dokumentationen för det publika API:et (`/api/v1/docs`) helt, så sökmotorer kan rendera och indexera sidan ordentligt.

### Förbättrat
- **Snabbare språkväljare**: språkens egna namn i väljaren (som «Tiếng Việt» eller «Čeština») använder nu systemets typsnitt istället för varumärkets, så sidan behöver inte längre hämta extra glyfer bara för att visa dem — det brukade försena huvudtexten och ibland flytta den.

## 3.89.0 — 2026-11-26

### Förbättrat
- **Tre bildbibliotek till med konturikoner i prislistan: Tabler Icons, Lucide och Material Symbols** (utan krav på kreditering): över 100 artiklar fick alternativ från dessa bibliotek, valda en och en för att verkligen representera artikeln (till skillnad från de tidigare finns det inget automatiskt sätt att hitta dem). Till skillnad från färgbilderna målas dessa i textens aktuella färg — på webbplatsen, i Windows-appen eller på det valda PDF-papperet — så att de aldrig blir osynliga i ett mörkt tema eller på mörkt papper.

## 3.88.0 — 2026-11-21

### Förbättrat
- **Två bibliotek till med bilder i prislistan: Twemoji och OpenMoji**: de ansluter till Noto Emoji och Fluent Emoji 3D, utan att byta ut någon befintlig bild — väljaren grupperar nu bilderna efter bibliotek, med namnet på varje. Twemoji (CC BY 4.0) och OpenMoji (CC BY-SA 4.0) kräver kreditering av upphovsmännen, vilket visas i Integritetspolicyn och, bara när en av dessa bilder verkligen används, i sidfoten på den genererade PDF-filen och på upphämtningsetiketterna.

## 3.87.0 — 2026-11-21

### Förbättrat
- **Fler bilder att välja mellan i prislistan, från Microsofts Fluent Emoji 3D (MIT-licens, inget krav på kreditering)**: alla 93 katalogartiklar fick, utöver de vanliga Noto Emoji-bilderna, ett alternativ i 3D-stil där det finns för den koden — ingen av de befintliga bilderna byttes ut.

## 3.86.0 — 2026-11-21

### Förbättrat
- **Mellanrum mellan lotterna och skärmärken mellan varje**: när skärmärken slås på blir utrymmet som förut bara gjorde marginalen större nu mellanrum mellan lotterna, och märkena (förut bara i arkets marginaler) visas nu även mellan varje lott.

## 3.85.0 — 2026-11-21

### Åtgärdat
- **Riktig 404-sida**: en felaktig länk visade generatorn dold under 404-statusen. Nu visas en riktig, översatt sida "Sidan hittades inte" med en länk tillbaka.
- **Reservikon (favicon.ico)**: för gamla verktyg som bara kollar den sökvägen.

## 3.84.0 — 2026-11-21

### Nytt
- **Design «Födelsedag» i galleriet och i prislistan**: ballonger, vimplar och konfetti i rosa, turkos och gult — den 25:e designen som sällar sig till de befintliga, så att ett födelsedagskalas får sin egen stil på lotterna, prislistan och polletterna.

## 3.83.0 — 2026-11-21

### Förbättrat
- **Fler bilder att välja mellan per artikel i prislistan**: varje artikel i katalogen kan nu ha upp till 8 bilder (tidigare 5) — alla 93 fick minst ett nytt, passande alternativ (vatten en våg, kaffe en mate, tårta konfetti…).

## 3.82.0 — 2026-11-20

### Åtgärdat
- **Ojämna marginaler vid fyllning av arket med färre lotter än det rymde**: att be om färre lotter per ark än maximum lämnade dem uppe till vänster, med allt utrymme nere till höger — ett rakt skär med pappersskäraren passade inte längre. Nu centreras de alltid, med samma marginal på alla fyra sidor.

## 3.81.0 — 2026-11-20

### Nytt
- **Hämtningsetiketter**: betalar man på ett ställe och hämtar på ett annat? På prislistesidan blir varje artikel en etikett med bild, namn, pris (om du vill) och den zon där den hämtas (baren, köket …), i det antal kopior du väljer, 24 per A4-ark med klippguider och en färg per zon. En kombo ger en etikett per artikel, var och en i zonen för sin avdelning (webbplatsen och Windows-appen; med guide och videor).

## 3.80.0 — 2026-11-20

### Nytt
- **Kombos över avdelningar i prislistan**: slå ihop 2 till 4 katalogartiklar, även från olika avdelningar (till exempel en macka och en dryck), till ett pris. Kombon visas i en ny avdelning, «Kombos och menyer», med artiklarnas bilder bredvid varandra, och kan få ett eget namn (webbplatsen och Windows-appen).

## 3.79.0 — 2026-11-20

### Nytt
- **Färger och logotyp i prislistan**: du kan ändra motivets huvud-, accent- och pappersfärg (priserna anpassar sig själva så att de alltid går att läsa) och sätta din förenings logotyp (PNG eller JPG) i sidhuvudet, till vänster eller höger, eller i sidfoten (webbplatsen och Windows-appen). Färgerna och platsen sparas i prislistans fil och i den delade länken; logotypen används bara för att rita förhandsvisningen och PDF:en och sparas aldrig.

## 3.78.0 — 2026-11-20

### Nytt
- **Upp till 5 bilder att välja mellan per artikel**: klicka på bilden för en artikel i katalogen i prislistan och välj den du gillar bäst bland upp till 5 (vatten kan vara en droppe, en kran, is eller ett glas…). Valet syns i PDF:en och sparas i prislistans fil och i den delade länken (webbplatsen och Windows-appen).

## 3.77.0 — 2026-11-20

### Förbättrat
- **Snyggare listor och rader i prislistan**: alla rullgardinslistor på webbplatsen ser nu ut som de andra fälten, med en pil som följer motivet (ljust och mörkt). I prislistan tar × för att ta bort en artikel och fotoknappen mycket mindre plats, priserna hoppar inte längre till en andra rad och på mobilen står namnet överst med fälten under.

## 3.76.0 — 2026-11-20

### Nytt
- **Egna foton i prislistan**: på varje artikel kan du trycka på «Foto» och sätta en egen bild (PNG eller JPG) i stället för ikonen (upp till 20 per prislista; webbplatsen och Windows-appen). Fotot förminskas på din dator och används bara för att rita förhandsvisningen och PDF:en: det sparas inte på servern, i prislistans fil eller i den delade länken.

## 3.75.0 — 2026-11-20

### Nytt
- **Dela prislistan med länk** (på webbplatsen, när tjänsten har en databas): «Dela med länk» på prislistesidan skapar en länk som vem som helst kan öppna för att se och fortsätta din prislista (texter, artiklar, priser och motiv). Den sparas i 90 dagar efter senaste åtkomst, utan något om vem som delar; integritetspolicyn har uppdaterats.

## 3.74.0 — 2026-11-20

### Nytt
- **Två storlekar i prislistan**: slå på «Två storlekar (två priser per artikel)» (webbplatsen och Windows-appen) för att skriva två priser på varje artikel (till exempel liten och stor, eller artikeln och menyn). De två kolumnerna hamnar i linje, med de namn du väljer ovanför («Liten» och «Stor» som standard), och sparas i prislistans fil.

## 3.73.0 — 2026-11-20

### Nytt
- **Bordskort**: välj «Bordskort (4 per A4-ark)» som format för prislistan (webbplatsen och Windows-appen) så kommer prislistan som A6-kort, fyra på ett A4-ark med streckade skärlinjer, klara att skriva ut och klippa för borden (upp till 12 artiklar).

## 3.72.0 — 2026-11-20

### Nytt
- **Prislista som «griffeltavla»**: ett nytt motiv i listan «Tillfälle och motiv» (och i Windows-appen): mörkgrön skoltavla som bakgrund, träram och kritskrift (vit och gul), perfekt för kiosken, uteserveringen eller klassrummet.

## 3.71.0 — 2026-11-20

### Nytt
- **Numrerade markbiljetter** (i prislistan, med en påhittad valuta; och «Extras → Prislista… → Numrerade biljetter…» i Windows-appen): välj hur många marker varje biljett är värd, rubrik och anmärkning, se biljetten i prislistans motiv och skapa dem. Det fortsätter i lotterigeneratorn, som numrerar biljetterna med serier, QR-koder för kontroll och ark klara för utskrift.

## 3.70.0 — 2026-11-20

### Nytt
- **Prislistegenerator för fester** (`/precario`, och «Extras → Prislista…» i Windows-appen): välj tillfälle (det som passar årstiden föreslås) och artiklar ur en katalog med bilder, skriv priserna i ditt lands valuta eller i en påhittad (marker…) och ladda ner PDF:en (eller en bild) klar för utskrift, i A5, A4 eller A3 och med galleriets 24 motiv. Det finns också en ny guide: «Så gör du prislistan till en fest».

## 3.69.0 — 2026-11-19

### Nytt
- **Brasiliansk portugisiska** (`/pt-br`): sajten, guiderna och de juridiska sidorna finns nu även på brasiliansk portugisiska, med eget ordförråd, en integritetspolicy anpassad till Brasiliens LGPD och automatiskt språkval när webbläsaren står på pt-BR. Europeisk portugisiska är oförändrad, utan prefix i adressen.

## 3.68.0 — 2026-11-19

### Nytt
- **Tre nya guider, efter ämne** (inte efter målgrupp): hur man numrerar lotter, hur man genomför en kontrollerbar dragning (länkar till sidan «Dragning») och hur många lotter till vilket pris. De finns under «Alla guider» (`/como-fazer`), på 22 språk.

## 3.67.0 — 2026-11-19

### Nytt
- **Översikt över «Så gör du»-guiderna** (`/como-fazer`): en sida med alla guider och en kort sammanfattning av varje; varje guide slutar med länkar till de andra. Finns även i menyn «Hjälp» («Alla guider»).
- Guiderna och översikten talar om för Google vilken sökväg de ligger på (Start › Så gör du › guide) så att den kan visas i sökresultaten.

## 3.66.0 — 2026-11-19

### Nytt
- **Inbjudan att lämna en kommentar:** efter nedladdningen av dina lotter visas (en gång per enhet) en diskret ruta som bjuder in till en kommentar, anonymt om du vill. Du kan stänga den med ”Inte nu”.

## 3.65.0 — 2026-11-19

### Förbättrat
- **En lättare och säkrare webbplats:** den som bara genererar lotter laddar ner 24 % mindre kod (adminpanelen, mallredigeraren och dragningen laddas först när du öppnar sidan). Webbplatsen skickar nu också säkerhetsrubriker och svarar länkkontrollanter och delningsförhandsvisningar.

## 3.64.0 — 2026-11-19

### Nytt
- **Veckovis säkerhetskopia av adminpanelens data:** varje måndag sparar tjänsten, i samma leverantörs lagring som databasen, en kopia av historiken, målen, åtgärdsloggen, kommentarerna och SEO-texterna (senaste 8 veckorna), med ett skript för att återställa.

## 3.63.0 — 2026-11-19

### Nytt
- **Verklig webbplatsprestanda i statistiken:** adminpanelen visar per dag hur lång tid sidan tar att visas, hur mycket innehållet flyttar sig och hur lång tid det tar att svara på ett klick, uppmätt i besökarnas webbläsare (mobil och dator). Bara tre anonyma siffror per besök; integritetspolicyn har uppdaterats.

## 3.62.0 — 2026-11-19

### Nytt
- **Besökens ursprung i statistiken:** adminpanelen visar nu varifrån besöken kommer, i allmänna kategorier (sökning, sociala nätverk, e-post, andra webbplatser eller direkt) och per kampanj (utm_source), för att mäta en spridning. Adressen till ursprungssidan och IP sparas aldrig; integritetspolicyn har uppdaterats.

## 3.61.0 — 2026-11-19

### Nytt
- **Åtgärdslogg i adminpanelen:** vem som gjorde vad och när i panelen sparas i 400 dagar (inloggningar, raderade eller dolda kommentarer, API-nycklar, SEO-texter, mål), utan besöksdata eller lösenord.

## 3.60.0 — 2026-11-19

### Nytt
- **Dagliga mål i adminpanelen:** ansvarig sätter ett mål per dag (sessioner, genereringar, genererade nummer, nedladdningar…) och ser om senaste dagen nådde det, 7-dagarssnittet och på hur många av dagarna det nåddes; den dagliga e-postrapporten har samma avsnitt.

## 3.59.0 — 2026-11-19

### Nytt
- **Kommentarsstatus i adminpanelen:** ansvarig kan markera varje kommentar som läst, favorit eller dold (en dold kommentar försvinner från den offentliga sidan men går inte förlorad), filtrera på status och se hur många som är olästa.

## 3.58.0 — 2026-11-19

### Nytt
- **Kvoter för gratis webbhotell i adminpanelen:** man ser hur många av Renders 750 timmar per månad tjänsten har använt (med prognos till månadens slut) och hur mycket utrymme databasen tar i Neons gratisplan, med varning i den dagliga e-postrapporten innan kvoterna tar slut.

## 3.57.0 — 2026-11-19

### Nytt
- **Versionsmarkeringar i adminpanelens diagram:** varje dagsdiagram markerar dagen då en ny appversion kom (och dagsrapporten anger vilken), så att en ökning av fel eller svarstid kan kopplas till uppdateringen som orsakade den.

## 3.56.0 — 2026-11-19

### Nytt
- **Veckovis och månatlig e-postsammanfattning till webbplatsens ansvarige:** på måndagar kommer veckans sammanfattning och den 1:a månadens, med summor jämförda med föregående period och en miniatyr av varje dag. De läser från den permanenta historiken. Bara antal.

## 3.55.0 — 2026-11-19

### Nytt
- **Omedelbara e-postlarm till webbplatsens ansvarige:** vid en rad serverfel, omstarter av motorn, minne nära gränsen eller en databas som inte svarar kommer en varning direkt (utan att vänta på dagsrapporten och utan upprepning i 6 timmar). Bara antal.

## 3.54.0 — 2026-11-19

### Nytt
- **Permanent historik i adminpanelen:** efter midnatt sparas en sammanfattning av varje dag, så den dagliga utvecklingen visar nu månader och upp till 2 år (förut bara 90 dagar). Bara antal, som resten av panelen.

## 3.53.0 — 2026-11-19

### Nytt
- **Daglig e-postrapport till webbplatsens ansvarige:** varje dag strax efter midnatt kommer ett e-brev med allt som registrerats under dagen som just tagit slut (användning, publik, fel och serverresurser), jämfört med genomsnittet för de 7 föregående dagarna, så att appen kan följas utan att öppna panelen. Bara antal: aldrig besökares uppgifter.

## 3.52.0 — 2026-11-19

### Förbättrat
- **Kommentarer utan IP-adress:** i stället för IP-adressen sparas bara landet som kommentaren skickades från (bara webbplatsens ansvarige ser det). IP-adressen sparas inte längre: de från tidigare kommentarer har raderats och integritetspolicyn har uppdaterats.

## 3.51.0 — 2026-11-19

### Nytt
- **Kommentarer:** en sida «Kommentarer» där alla ser vad andra tycker om generatorn, och en sida för att lämna din egen: du kan vara anonym eller visa ett namn (utan namn visas «Besökare nr …»). IP-adressen sparas bara för webbplatsens ansvarige, mot missbruk, visas aldrig och raderas efter 90 dagar.
- **Rapportera problem:** ny sida där du beskriver ett fel; med «Öppna» skapas det direkt på projektets GitHub, utan konto (din IP skickas inte och webbläsarens tekniska uppgifter bara om du lägger till dem).
- Båda sidorna och knapparna «Kommentarer» och «Rapportera problem» syns tydligt i sidhuvudet, menyn och sidfoten; integritetspolicyn (22 språk) förklarar vad som sparas.

## 3.50.0 — 2026-11-18

### Förbättrat
- **Ett sidhuvud som anpassar sig till skärmen:** alla alternativ ligger till höger på en enda rad utan luckor och flyttas, när skärmen blir mindre, ett efter ett till en «hamburgar»-meny (först ljust/mörkt läge och utseende, sist donationen). På mobilen återstår bara appens namn och menyknappen, som öppnar sidor, hjälp, delning och inställningar.

## 3.49.0 — 2026-11-18

### Nytt
- **Panel med utvecklingen dag för dag:** en ny vy «Daglig utveckling» visar, upp till 90 dagar tillbaka, allt som servern sparar i databasen (sessioner, genereringar, genererade nummer, språk, länder, utseenden, galleri, redigerare, API, anrop, svarstider, CPU och minne …), med trenden för varje mått och nedladdning av allt som CSV. Det är en funktion i ägarens panel: besökare märker ingen skillnad.

## 3.48.0 — 2026-11-18

### Förbättrat
- **Menyn «Hjälp» i sidhuvudet:** handledningen, videon och «Så gör du»-guiderna finns nu i en enda flik, «Hjälp». Sidhuvudet är kortare och appens namn visas alltid helt på en rad, på alla språk och skärmstorlekar.

## 3.47.0 — 2026-11-15

### Förbättrat
- **Mallgalleriet:** listan med designer klipps inte längre av och hamnar inte fel i vissa teman; varje vinst har sitt nummer; varje textruta visar sin teckengräns (till exempel 12/50); och knappen «Använd den här mallen» sitter inte längre tätt mot sista rutan.
- **Dragningsdatum i en egen kalender:** i stället för webbläsarens fält (som visade «åååå-mm-dd» och en väljare på ett annat språk än sidans) finns en kalender på alla 22 språk, med månader och veckodagar på det valda språket, datumet skrivet som det språket skriver det, rätt första veckodag och knapparna «Idag» och «Rensa». Den fungerar med tangentbordet (piltangenter, Page Up/Down, Home/End, Enter och Esc).
- **Ett fylligare «Om»:** texten har skrivits om, på alla 22 språk, och förklarar vem generatorn är till för, vad den gör, vad man gör efter utskriften, hur den skyddar integriteten och var den kan användas.

## 3.46.0 — 2026-11-15

### Förbättrat
- **Donationsknappen syns bättre:** när tjänsten har en donationslänk visas knappen nu i sidhuvudet (bredvid «Dela») och, efter att filerna skapats, med en kort inbjudan. Den finns kvar i sidfoten också.

## 3.45.0 — 2026-11-14

### Förbättrat
- **Mallgalleriet på en rad:** de 24 designerna väljs nu i en enradsruta där varje alternativ visar en miniatyr av mallen, i stället för en lång lista med knappar. Det fungerar med mus, touch och tangentbord (piltangenter, Home/End, en bokstav, Enter och Esc).

## 3.44.0 — 2026-11-14

### Förbättrat
- **Integritet:** användningsräkningarna omfattar nu besökets land (bara koden, härledd av värdnätverket; IP-adressen sparas fortfarande inte). Integritetspolicyn förklarar det på alla 22 språk.

## 3.43.1 — 2026-11-14

### Förbättrat
- **Renare sidfot:** guiderna «Så gör du» visas nu bara i gruppen i sidhuvudet; de upprepas inte längre längst ner på sidan.

## 3.43.0 — 2026-11-14

### Förbättrat
- **Dragningsdatum i en kalender:** i mallgalleriet väljer du datumet i en kalender och sedan hur det visas på lotten (2026-12-31, 31 dec. 2026, 31 december 2026 eller med veckodag), på sidans språk. Du kan fortfarande skriva det själv, nu upp till 60 tecken.
- **Bredare texter:** textsidor (guider, handledning, villkor…) använder nu hela sidbredden, med färre rader och stycken.

## 3.42.0 — 2026-11-14

### Förbättrat
- **Sidhuvud:** den nya gruppen «Så gör du», bredvid handledningen, samlar guiderna (skolor, föreningar, klubbar, brandkår, kvartersfester och församlingar). Knappen «Dela» har flyttat från sidfoten till sidhuvudet, framhävd, och listan visar ikonerna för WhatsApp, Telegram, Facebook, e-post och «Kopiera länk».

## 3.41.0 — 2026-11-14

### Förbättrat
- **Automatisk förhandsvisning:** när du ändrar mallen, siffrorna, logotypen eller något fält som påverkar den färdiga sidan (nummer, siffror, ark, serier, färger, QR…) uppdateras förhandsvisningen med riktiga nummer av sig själv, utan att du trycker på ”Förhandsvisa”. Om något är fel visas orsaken vid visaren, utan popup-fönster.

## 3.40.0 — 2026-11-14

### Nytt
- **3 till 10 vinster i galleriet:** i alla 24 gallerimallar väljer du hur många vinster lotten har (3 till 10; tidigare högst 3). Från 6 går de i två kolumner. Även i Windows-appen.

## 3.39.0 — 2026-11-13

### Nytt
- **Windows-appen 2.7:** galleriet och mallredigeraren godtar nu utökad latin, vietnamesiska, grekiska, kyrilliska, kinesiska, japanska och koreanska, som webbplatsen sedan 3.37 (hindi, arabiska och hebreiska saknas fortfarande). Laddas ner från Changelog-sidan.

## 3.38.0 — 2026-11-13

### Nytt
- **Knappen «Dela»:** i sidfoten och, när filerna har skapats, på leveranskortet. Den öppnar en kort lista (telefonens eller datorns delningsmeny, WhatsApp, Telegram, Facebook, e-post och «Kopiera länk») så att andra föreningar, skolor och festkommittéer får veta att generatorn finns. Länkarna innehåller bara webbplatsens adress på det språk du använder: ingen spårning och inget sparas. Med ämne i handledningen och video.

## 3.37.0 — 2026-11-13

### Nytt
- **Fler tecken i galleriet och mallredigeraren:** texter kan nu innehålla utökad latin (polska, tjeckiska, rumänska, turkiska …), **vietnamesiska, grekiska, kyrilliska (ryska, ukrainska)**, **kinesiska, japanska och koreanska**. Hindi, arabiska och hebreiska saknas fortfarande (de kräver en skrivteknik som PDF-generatorn inte har) och ger en varning i stället för en trasig bild. I PDF-filerna ändras bara den text man skriver; det som redan blev likadant förblir likadant.

## 3.36.0 — 2026-11-13

### Nytt
- **«Så gör du»-guide för församlingar:** «För församlingar» (länk i sidfoten), med steg för steg hur du ordnar ett församlingslotteri: basarer, fester, underhåll, julkorgar och konfirmation. Den finns på alla 22 språk och påminner om att kontrollera med kommunen om lotteriet kräver tillstånd.

## 3.35.0 — 2026-11-13

### Nytt
- **Windows-appen 2.6:** menyn «Extras» får «Spara beställning…» och «Öppna beställning…» (en .rifas-fil med nummer, namn, serier, färger och skärmärken, utan mall och sökvägar), mallredigeraren kan lägga till bilder (PNG eller JPG) och «Visa → Visuellt» går från 2 till webbplatsens 14 teman (bara färgerna). Dessutom det som kommit sedan 2.4: redigeraren, galleriets 24 designer och de 22 språken.

## 3.34.0 — 2026-11-13

### Nytt
- **Tre nya «Så gör du»-guider:** «För klubbar», «För brandkåren» och «För grannskapsfester» (länkar i sidfoten), med steg för steg hur du ordnar ett lotteri i varje fall. De finns på alla 22 språk och påminner om att kontrollera med kommunen om lotteriet kräver tillstånd.

## 3.33.0 — 2026-11-13

### Nytt
- **Öppet API för partier** (`/api/v1`, med Swagger på `/api/v1/docs`): låter andra program skapa flera lottbeställningar från en enda mall, med nyckel, dagliga kvoter och gränser. De som använder webbplatsen går alltid först.
- **Fyra nya språk:** katalanska, ukrainska, indonesiska och vietnamesiska. Webbplatsen och Windows-appen talar nu 22 språk, med handledning, villkor, integritet, guider och skärmbilder.
- **Texter för sökmotorer som kan redigeras per språk:** ägaren redigerar titlar, beskrivningar och guider för varje språk i administrationspanelen, sparade i databasen och utan ny driftsättning.

## 3.32.0 — 2026-11-13

### Nytt
- **20 nya mallar i galleriet (24 totalt):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Alla ritade från grunden för det här projektet, med talong, på webbplatsen och i Windows-appen (där galleriet blir en rullgardinslista).

## 3.31.0 — 2026-11-13

### Nytt
- **Mallredigerare v2:** ångra och gör om (Ctrl+Z, Ctrl+Y), duplicera (Ctrl+D), ändra ritordningen, lägg till logotypen (PNG eller JPG) och **dela designen med en länk**: den sparas i 90 dagar efter senaste åtkomst, utan bilder och utan uppgifter om vem som delar (visas bara när tjänsten har en databas). Integritetspolicyn säger det.
- **Windows-appen 2.5:** får mallredigeraren (menyn Extra) och går över till Python 3.15.

### Förbättrat
- Changeloggen har en länk för att ladda ner Windows-appen.

## 3.30.0 — 2026-11-12

### Nytt
- **Sidor ”Så gör du”:** två skrivna guider, ”För skolor” och ”För föreningar” (länkar i sidfoten), med steg för steg för ett lotteri: designa lotten, en serie per klass eller säljare, skriva ut med klippmärken, följa försäljningen och göra en kontrollerbar dragning. De finns på alla 18 språk och påminner om att kontrollera med kommunen om lotteriet kräver tillstånd.

## 3.29.0 — 2026-11-12

### Förbättrat
- **Annonser i sidorna:** när annonser är på (just nu är de det inte) visas de på breda skärmar på båda sidor om innehållet, en på varje sida, fasta och utan att flytta sidan; på andra skärmar finns ett enda block längst ned på sidan. De visas fortfarande aldrig i redigeraren, i de skapade filerna eller i Windows-appen.

## 3.28.0 — 2026-11-12

### Nytt
- **Google-annonser (förberedda, avstängda):** webbplatsen kan visa ett block med Google-annonser (AdSense) längst ned på startsidan, i handledningen, under ”Om”, vid dragningen och i changeloggen. De visas aldrig i redigeraren, i de skapade filerna, vid lottkontrollen, i panelen eller i Windows-appen, och i Europeiska ekonomiska samarbetsområdet och Storbritannien först efter ditt val i Googles samtyckesmeddelande. Integritetspolicyn säger det, på alla 18 språk, när annonser är på; just nu är de avstängda tills tjänstens ägare ställer in dem.

## 3.27.0 — 2026-11-12

### Nytt
- **Mallredigerare:** i stället för en Canva-mall gör du lotten på webbplatsen (sidan ”Mallredigerare”, länkad från steg 1): lägg till texter, rektanglar, linjer och numret 0001 (en gång, eller två med talong), dra varje element på plats med musen eller piltangenterna, ändra färger, storlekar och bakgrund och tryck på ”Använd den här mallen”. Skärmen använder typsnittet Vera, samma som PDF:en, så det du ser är det du får; utkastet finns bara i webbläsaren. Texter får inte innehålla sekvenser som 0123, som programmet skulle förväxla med lottnumret (skärmen och servern varnar).

## 3.26.0 — 2026-11-12

### Nytt
- **Fem nya teman:** Halloween, Strand, Gammal tidning, Grön terminal och Cirkusaffisch, alla i ljust och mörkt. Webbplatsen har nu 14 teman; layouten är densamma i alla (bara färger och utseende ändras).

## 3.25.0 — 2026-11-08

### Nytt
- **En adress per språk för sökmotorer:** varje språk har sin egen adress (/en, /ja/tutorial…) med titel, beskrivning och text på det språket, och webbplatsen talar om för Google vilka versioner som motsvarar varandra (hreflang). Portugisiska ligger kvar på /. Det valda språket syns nu i adressfältet.

## 3.24.1 — 2026-11-08

### Förbättrat
- **Kryssrutor justerade:** ”En färg per serie” och de andra rutorna sitter nu bredvid sin text i stället för i andra änden av kortet.

## 3.24.0 — 2026-11-08

### Förbättrat
- **Handledning med skärmbilder av webbplatsen:** handledningens grundämnen visar nu själva webbplatsen, på alla 18 språk, i stället för Windows-appen.

## 3.23.0 — 2026-11-08

### Nytt
- **Handledning och video för varje funktion:** handledningen har ett ämne per funktion (serier, lista och kontrollblad, skärmärken, galleri, eget varumärke, QR, dragning, spara och dela, installera som app, teman), vart och ett med en kort video inspelad i själva gränssnittet, på portugisiska och engelska.
- **Changelog, Villkor, Integritet och Kontakt på 18 språk:** texten visas på valt språk. Changelog har en översatt sammanfattning av varje version (den fullständiga är portugisisk); de juridiska texterna är översättningar utan granskning av modersmålstalare och vid skillnader gäller den portugisiska versionen.
- **Windows-app 2.4** med det sajten fått sedan 3.10: menyn ”Extra” med serier, prefix och färg per serie, hoppade nummer, sifferfärg, logotyp, skärmärken, mallgalleri, verifierbar dragning och export av lista (CSV) och kontrollblad; samt automatiskt julutseende i december. QR-verifiering och installation som app finns bara på sajten.

## 3.22.0 — 2026-11-08

### Förbättrat
- **Kontrasten i de 9 teman uppmätt på riktigt:** ett webbläsartest mäter texten mot bakgrundens verkliga pixlar, ljust och mörkt (WCAG AA), och det som föll igenom rättades.
- De stora dekorativa stegnumren läses inte längre upp av skärmläsare.

## 3.21.0 — 2026-11-08

### Nytt
- **Verifierbar dragning** (sidan ”Dragning”): drar nummer ur ett intervall (med nummer att hoppa över) så att vem som helst kan upprepa den och få samma resultat, med ett offentligt startvärde. Allt sker i webbläsaren och ”Kopiera länk” delar samma dragning.
- Metoden är beskriven steg för steg, med en referensimplementation som ger samma nummer som sajten.

## 3.20.0 — 2026-11-08

### Nytt
- **QR på varje lott:** en verifierings-QR i ett hörn på varje lott (mallar med ett lott), med val av hörn och storlek. Skannar man den öppnas en sida som bekräftar att tjänsten utfärdat koden för just det lottet. Signerad med en nyckel som bara servern har; ingen databas. Den bevisar varken betalning eller vinst.
- Den visas bara när tjänstens ägare ställt in nyckeln. Beställningar med QR har ett tak på 10 000 nummer.

## 3.19.0 — 2026-11-08

### Nytt
- **Eget varumärke:** sifferfärgen (valfri mall; seriens färg går före) och föreningens **logotyp** på varje lott (PNG eller JPG upp till 2 MB, mallar med ett lott), med hörn och storlek (10 till 40 %). PNG behåller genomskinligheten.
- Logotypen finns bara kvar i sessionen (raderas med den och med ”Rensa allt”) och syns i förhandsvisningen.

## 3.18.0 — 2026-11-08

### Nytt
- **Mallgalleri:** välj en av fyra designer (Bosque, Quermesse, Natal och Gala), skriv titel, organisation, upp till tre vinster och datum, titta på förhandsvisningen och tryck ”Använd den här mallen”: mall och siffror är klara. Varje design är ett lott med pricka.
- Designerna är originella för projektet, i det fria typsnittet Vera. Typsnittet har bara latinska alfabetet: andra bokstäver ger en varning.

## 3.17.0 — 2026-11-08

### Nytt
- **Skärmärken:** en ruta i arkpanelen (mallar med ett lott) ritar korta streck i marginalerna som förlänger varje skärlinje. Kräver minst 3 mm marginal.
- **Pricken** (numret två gånger på varje lott) fungerade redan: nu är den testad och dokumenterad.
- **Utfallet** respekteras redan: har Canva-PDF:en en TrimBox mindre än sidan är lottet bara det som ligger innanför.

## 3.16.0 — 2026-11-08

### Nytt
- **Exportera lottlistan (CSV):** en fil för Excel eller Calc, ett lott per rad (serie, nummer och tomma kolumner Namn, Kontakt och Betald), med prefix, serier och hoppade nummer.
- **Kontrollblad för försäljning (PDF):** en A4-tabell att skriva ut och fylla i för hand (36 lotter per sida, med ruta för ”betald”). På språk vars bokstäver PDF:en inte kan skriva blir rubrikerna engelska.
- Inget sparas på servern: listan kommer bara från formuläret.

## 3.15.0 — 2026-11-08

### Nytt
- **Serier och prefix:** text före siffrorna (A- ger A-0001). Med flera serier separerade med kommatecken upprepar varje serie intervallet och får egna PDF:er. Prefixet tillåter bokstäver, mellanslag, punkt, bindestreck och snedstreck (högst 6 tecken, inga siffror).
- **Hoppa över nummer:** 13, 100-110 tar bort de numren ur följden (sammanfattning, filer och verifiering räknar bara det som skrivs ut).
- **En färg för varje serie.**
- Allt detta följer också med i ”Kopiera länk” och i förhandsvisningen.

## 3.14.0 — 2026-11-08

### Nytt
- **Installera som app (PWA):** installera sajten på mobil eller dator; appskalet öppnas även offline (att skapa kräver fortfarande servern). En enkel service worker sparar bara sidan, appens filer och gränssnittets texter och rör aldrig dina filer eller skapa-förfrågningar.

## 3.13.0 — 2026-11-08

### Nytt
- **Komma ihåg siffrofilen:** den som kommer tillbaka nästa år slipper upprepa den. Den sparas bara i din webbläsare (aldrig på servern) och återanvänds med en ny mall; väljer du en annan ersätts den och ”Rensa allt” tar bort den.
- **Kopiera länk:** en knapp som kopierar en länk med formulärets värden (från, till, läge, max per fil, papper, marginal och namn). Den som öppnar den ser samma värden; filer följer aldrig med länken.

## 3.12.0 — 2026-11-08

### Nytt
- Sidorna **Användarvillkor**, **Integritetspolicy** och **Kontakt**, länkade i sidfoten. De är preliminära versioner som ska granskas med juridiskt stöd innan tjänsten tar betalt.
- **Donationsknapp** i sidfoten: visas bara när ägaren ställt in länken. Kontakt-e-posten och den ansvariges namn kommer också från serverns konfiguration, aldrig från koden.

## 3.11.0 — 2026-11-08

### Nytt
- **Användningstratt** i adminpanelen: hur många händelser det finns i varje steg (session, mall, siffror, förhandsvisning, skapande, nedladdning) och hur stor del av föregående steg som nådde nästa. Visar var folk ger upp. Den räknar händelser, inte personer.

## 3.10.0 — 2026-11-08

### Nytt
- Den här sidan: **Changelog**, med allt som ändras, version för version.
- I **december** är det automatiska temat **Jul** (för den som aldrig valt ett). Att välja ett annat tema sparas fortfarande.

### Förbättrat
- Ett beroende mindre på servern (`python-multipart` användes inte längre: filerna kommer som rå kropp).

## 3.9.0 — 2026-11-08

### Nytt
- Layout för **stora skärmar** (4K, ultrabred) och **nya mobiler**: kompakt sidhuvud och knappar på 44 px.
- Förhandsvisningen visar en bild när webbläsaren inte kan visa PDF i sidan (Chrome på Android).
- Adminpanelen registrerar **skärmtyp** (klass, storlek, familj) utan att spara något personligt.
- Tjänsten anropar sig själv var 10:e minut för att inte somna.

## 3.8.0 — 2026-11-08

### Nytt
- **Adminpanel** (bara för ägaren, med lösenord) med diagram och förklaringar av system och användning: bara summor, aldrig personuppgifter.

## 3.7.0 — 2026-11-08

### Nytt
- **SEO**: titel, beskrivning och text per sida, `robots.txt`, `sitemap.xml` och ett riktigt 404 för sidor som inte finns.

## 3.6.0 — 2026-11-08

### Förbättrat
- Sajten levererar **en enda JavaScript-fil**, förvirrad och förkomprimerad: det som skickas är mycket mindre än förut.

## 3.5.0 — 2026-11-08

### Nytt
- Temat **Matrix Gamer**: regn av gröna tecken och neonglöd.

## 3.4.0 — 2026-11-08

### Förbättrat
- Stilarna går över till **Sass** och levereras som **en enda CSS**. Sidans struktur är densamma i alla teman: ett tema ändrar bara färger och formatering.

## 3.3.0 — 2026-11-07

### Nytt
- **Teman**: Premiado (det nya standardutseendet) och sju till (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala och Natal), alla i ljust och mörkt.
- Ny appikon.
