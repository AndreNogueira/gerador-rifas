# Changelog (shrnutí česky)

Přeložené shrnutí `../CHANGELOG.md`: stejné verze, oddíly a body, kratší. Úplný text je v portugalštině.

## 4.0.0 — 2026-12-19

- Nyní můžete [provést losování](/sorteio), sdílet výsledek a stáhnout kartu vítěze.
- Nyní můžete [vytvořit plakát na oslavu](/cartaz), ve formátu A4, A3 nebo A2.
- Nyní můžete [naplánovat kalendář aktivit](/calendario-de-atividades), připravený k tisku.
- Nyní můžete [uložit šablonu a volby pod názvem](/criar), v „Moje uložená nastavení“.
- Nyní můžete [vybrat vzhled losu z galerie](/criar), bez otevírání Canvy.

### Novinky
- **[Vyřešený příklad (průvodce)](/exemplo-de-rifa-resolvido)**: nová stránka s úplným smyšleným případem od začátku do konce — vánoční tombola jedné školy, s cílem, cenou, nákladem, sériemi na třídu, třemi týdny prodeje a losováním, vše s konkrétními čísly.
- **[Průvodce «tombola, nebo jiný způsob»](/rifa-ou-outra-forma-de-angariar-fundos)**: nová stránka srovnávající tombolu s prodejem koláčů, crowdfundingem a mimořádným příspěvkem — práci, výnos a vyúčtování každé metody.
- **Propagační odkaz na stránce ověření QR kódu**: stránka potvrzující kód lístku nyní zobrazuje i odkaz na web, který zve k vytvoření vlastní tomboly zdarma.
- **Volitelný podpis na lístku**: nové zaškrtávací pole (ve výchozím stavu vypnuté), které zobrazí adresu webu na malém řádku v patičce každého lístku, aby ten, kdo si lístek vyfotí nebo schová, také našel generátor.
- **Nová úvodní stránka**: `/` nyní vysvětluje službu; generátor se přesouvá na `/criar`, se přesměrováním ze starých odkazů.
- **Přeuspořádané horní menu** podle kategorií (Vytvořit, Naučit se, Nástroje), nyní přes celou šířku záhlaví.
- **Upozornění na cookies**: jazyk, motiv a kontrast se nyní ukládají do cookies, s nenápadným upozorněním poprvé.
- **Kalendář akcí**: nový nástroj pro plánování několika dnů v týdnu, každý s vlastním nastavením.
- **Číslované štítky s vlastní šablonou**: velikost a formát na výběr, automatické číslování.
- **Blog**: stránka na `/blog` ve 23 jazycích, s dlouhým článkem ke každému z devíti videí kanálu. Video se napojí na YouTube až po kliknutí na něj.
- **Plakát na oslavu**: nový generátor ve formátu A4/A3/A2 s programem akce, vlastním obrázkem na pozadí a QR kódem (například na ceník).
- **Přečtení vylosovaného čísla nahlas**: tlačítko na stránce Losování.
- **Karta vítěze**: PDF s cenou, vylosovaným číslem a ověřovacím QR kódem.
- **Objednávkový list pro tiskárnu**: jednostránkové PDF se specifikacemi dávky.
- **Hotová zpráva pro WhatsApp** kupujícímu, s číslem losu a časem losování.
- **Vyúčtování hotovostního prodeje** v kalkulačce rentability.
- **Tombola s více cenami**, každá s vlastním ověřitelným veřejným kódem.
- **API: samoobslužné přihlášení** ke klíčům s malou kvótou, bez kontaktování vlastníka.
- **API: callback po dokončení dávky**, místo pouze periodického dotazování.
- **API: okno požadavků, klíč idempotence, bezplatné ověření, poukázky a štítky v dávce**.
- **Stránka představující API** (`/api-publica`, odkaz v patičce), vysvětlující, k čemu slouží, a odkazující na dokumentaci Swagger, kde lze už nyní požádat o klíč.
- **Moje uložené**: nové tlačítko uloží šablonu, číslice a všechna nastavení pod zvoleným názvem k pozdějšímu použití — vše zůstává ve vašem prohlížeči. Jen když si vyžádáte kód (platný 90 dní) pro přenos nastavení (ne souborů) na jiné zařízení, uloží server tato nastavení a název.
- **Klíč k API bez čekání na kohokoli:** kdo o klíč požádá, dostane kód a po schválení si klíč sám vyzvedne, jen jednou. Bez účtu a e-mailu.
- **Průvodci s autorem a datem:** každý průvodce uvádí, kdo ho napsal a kdy byl aktualizován.
- **Panel vlastníka:** vygenerované tomboly podle velikosti, roboti počítaní zvlášť a upozornění na neúspěšné generování, i když databáze neběží.
- **Sdílení výsledku losování:** jedno tlačítko pošle čísla a odkaz, aby si je mohl ověřit kdokoli.
- **List pro obecní úřad:** průvodce losováním popisuje metodu na jednom listu, k vytištění a přiložení k žádosti o povolení.
- **Kolik losů se vejde na list A4:** průvodce o počtu losů má tabulku s několika velikostmi.
- **Canva a Word:** časté dotazy vysvětlují, jak očíslovat losy vytvořené v těchto programech.
- **Editor v telefonu:** seznam umožní vybrat libovolný prvek losu, aniž byste se na něj museli trefit prstem v návrhu.
- **Menší losy:** v galerii vyberte 5, 8 nebo 10 losů na list A4 a hned uvidíte, kolik listů spotřebujete.
- **Cena a povolení na losu:** dvě nepovinná pole u návrhů z galerie. Číslo povolení se tiskne malým písmem.
- **Kolik vyberete:** napište cenu jednoho losu a uvidíte součet, pokud prodáte všechny.
- **Začněte návrhem:** na úvodní stránce klepněte na návrh a generátor se otevře s už vybraným návrhem.
- **Identifikátor tomboly v QR kódu:** odliší vaši tombolu od jiných se stejným názvem. Uschovejte si ho, abyste mohli stejnou tombolu vytisknout znovu.
- **Citování komentáře:** při psaní komentáře nám můžete dovolit ho citovat. Je to nepovinné a ve výchozím stavu vypnuté.
- **Vzory losů k vytištění:** nová stránka s 25 návrhy podle příležitosti; každý otevře generátor s už vybraným návrhem.
- **Tombolový arch na 100 čísel:** list A4 se 100 políčky, od 00 do 99 nebo od 1 do 100, na ruční zápis jména toho, kdo si číslo vezme. Na konci odkazuje na losování.
- **Průvodce pro tiskárny:** stránka pro ty, kdo tisknou losy pro zákazníky, od objednávky po doručení, propojená z úvodní stránky, z API a z objednávkového listu.
- **Číslování po stozích:** nařežte listy z každého PDF najednou a každý stoh losů bude rovnou seřazený. Volí se v „Pořadí čísel“.
- **Výdejní list bloků:** zadejte, kolik losů má každý blok, a stáhněte PDF s řádkem na každý blok a místem pro prodejce, datum, prodané, vrácené a parafu.
- **Losovat jen z prodaných losů:** v [losování](/sorteio) otevřete seznam losů nebo vložte čísla a losují se jen ta. Jména neopustí vaše zařízení a kdo dostane odkaz, ověří si, který seznam se použil.
- **Losování na celé obrazovce:** k promítání na slavnosti. V [losování](/sorteio) se ukáže název, krátký odpočet a výherní číslo obřím písmem, jedna cena po druhé.
- **Číslování po 2 a přípona:** číslujte po 2, po 5 nebo s jiným krokem a přidejte za číslice text (0001-A). Najdete to v polích „Krok číslování“ a „Přípona“.
- **[Jmenovky, diplomy a cedulky na stůl](/crachas-e-certificados):** vložte seznam jmen a stáhněte jediné PDF A4; dlouhá jména se zmenší a seznam se neukládá.
- **Tabule volných a obsazených čísel:** na [tabuli](/quadro-de-numeros) označte čísla, která už někdo má, sdílejte obrázek jen s čísly a nakonec losujte z obsazených. Jména zůstávají ve vašem zařízení.
- **Text na zadní straně losu:** napište pravidla, výdej výher nebo kontakty do pole „Text na zadní straně“ a PDF bude mít po každém listu jeho zadní stranu, připravenou k oboustrannému tisku.
- **Obrázek losování:** v [losování](/sorteio) vytvořte čtvercový obrázek nebo obrázek výsledku na výšku pro sociální sítě. Provedená losování zůstávají v seznamu jen v tomto zařízení.
- **Potvrzení o losu jako obrázek:** ve zprávě pro kupujícího vytvořte obrázek s názvem tomboly, číslem a datem losování ke sdílení nebo stažení. Bez jména kupujícího a ceny a s upozorněním, že nenahrazuje papírový los.
- **Losování jmen:** v [losování](/sorteio) vložte seznam jmen a roztočte kolo, u dlouhého seznamu jména běží po obrazovce. Už vylosované můžete odebrat a jména bez vaší žádosti neopustí zařízení.
- **[Bingo karty a losování](/cartoes-de-bingo):** karty se 75 nebo 90 čísly či se slovy, každá jiná, v jednom PDF. V den akce losujte na celé obrazovce, s hlasem, a zkontrolujte výherní kartu. Bez peněžních částek.
- **Předperforované archy:** vyberte formát podle rozměrů, vytiskněte zkušební stránku a opravte posun tiskárny: každý los padne na svou kartu.
- **Losování na vašem webu:** v [losování](/sorteio) získáte pod „Vložit na můj web“ HTML kód, který ukáže výsledek nebo prázdné losování na stránce vašeho spolku. Nepoužívá cookies a nic neukládá.
- **Čárový kód na losu:** číslo v Code 128, které čtečka zapíše za vás, na návrzích z galerie a číslovaných štítcích. Nenahrazuje ověřovací QR kód.
- **Číslované náramky:** číslované štítky mají velikost „Papírový náramek“ (19 × 256 mm, 10 na list A4) s prázdným lepicím koncem a dobře viditelným číslem.
- **[Seznamy na akci](/folhas-de-organizacao):** vyplňte na obrazovce, nebo vytiskněte prázdné, seznamy prezence, úkolů a „kdo co přinese“ jako PDF A4.
- **Zasedací pořádek:** v [zasedacím pořádku](/mapa-de-mesas) vložte jména, rozesaďte lidi ke stolům a vytiskněte plán i seznam. Upozorní, když chybí místa, a jména zůstávají ve vašem zařízení.
- **Týmy, dvojice a tajný Ježíšek:** v [losování](/sorteio) vložte jména a vytvořte týmy nebo dvojice, nebo uspořádejte tajného Ježíška s pravidly, kdo si koho nesmí vylosovat. Každý dostane svůj odkaz a jména nejdou na náš server.
- **Pozvánka do mobilu a kalendář:** u [plakátu na oslavu](/cartaz) si stáhněte čtvercový obrázek nebo obrázek na výšku a soubor do kalendáře Google, Apple nebo Outlook.
- **Jméno na každém losu:** otevřete tabulku v CSV a vyberte sloupec a umístění: každý řádek je jeden los. Dlouhá jména se zmenší, na přebývající nebo chybějící řádky vás upozorníme a seznam se neukládá.
- Při losování lze nyní vyžádat přesně oznámený čas nebo kolo drand a výsledek ukáže kolo i čas.

### Vylepšeno
- **Tutoriál a Nápověda sloučeny** do jedné sekce.
- **Administrační panel**: tabulka denních záznamů je nyní stránkovaná.
- **Sjednocené e-maily se zprávou**; ve statistikách se nyní zobrazuje jméno u více zemí a robotů.
- **Odhad počtu listů papíru** v souhrnu, před vygenerováním.
- **Upozornění na licenci** v prvním kroku generátoru.
- **API: hlavičky limitu požadavků** ve všech odpovědích.
- **Upozornění na brzké vypršení relace**: v kroku „Vytvořit“ diskrétní upozornění varuje, když zbývá jen pár minut do vypršení kvůli nečinnosti, s tlačítkem pro pokračování bez ztráty práce.
- **Podrobnější úvodní stránka**: jak to funguje ve třech krocích, příklady použití s odkazy na průvodce a souhrn častých dotazů.
- **Úvodní stránka s obrázky**: očíslovaný list, výřez každého kroku a návrhy z galerie, ve zvoleném jazyce. Texty jsou kratší.
- **Bez Microsoft Clarity**: web už nepoužívá tento nástroj pro analýzu návštěv, který ukládal cookies třetích stran.
- **Veřejný kód losování**: průvodci, nápověda a časté dotazy nyní doporučují veřejnou náhodu drand místo loterie.
- **Stránky se zobrazí rychleji:** záhlaví je vidět do vteřiny i na pomalé síti a stránky při načítání už neposkakují.
- **Nainstalovaná aplikace:** otevře rovnou generátor ve zvoleném jazyce a funguje bez sítě hned po první návštěvě.
- **Nabídka „Vytvořit“ viditelná na noteboocích:** v záhlaví je místo jazyka glóbus s kódem.
- **Kalkulačka:** výsledky jsou zvýrazněné, rozumí hodnotám jako „1 500“ nebo „2 €“ a upozorní, když nerozumí.
- **Plakát:** A3 a A2 mají stejné rozvržení jako A4 s velkým písmem a dlouhý nadpis se zalomí na dva řádky.
- **Upozornění před použitím ukázky:** galerie a plakát se zeptají, než budete pokračovat s ukázkovými texty, pokud ještě nic není napsáno.
- **Veřejné API:** když dávka selže, denní kvóta se vrátí, a v dokumentaci lze nahrát soubory a najít vysvětlení chyb.
- **Průvodci pro školy a spolky:** uvádějí limit 30 000 čísel a školní začíná shrnutím kroků.
- **Srozumitelnější losování:** „semínko“ se nyní jmenuje „veřejný kód losování“ a jeho získání z drand je prvním krokem.
- **Dotaz před smazáním:** „Začít znovu“ a „Vymazat vše“ žádají potvrzení, když by se ztratila práce.
- **Stahování:** tlačítka ukazují, že se soubor připravuje, a nestáhnou ho dvakrát.
- **Sdílení:** tlačítko v záhlaví pošle stránku, na které jste, a odkazy se otevřou ve vašem jazyce.
- **Průvodci propojení s nástroji:** kroky vedou k losování, do editoru, ke kalkulačce a na další stránky.
- **Povolení v Portugalsku:** časté dotazy uvádějí, že se o něj žádá na obecním úřadě (câmara municipal), s odkazem na předpis.
- **Chyby u pole:** v části „Vytvořit“ se vysvětlení zobrazí pod tím, co je třeba opravit, a „Vytvořit PDF“ bez názvu vás zavede přímo k poli.
- **Výsledek na očích:** průběh a hotové soubory jsou hned pod „Vytvořit PDF“ a obrazovka vás k nim posune.
- **Tisk ve správné velikosti:** při stahování připomínáme, abyste zvolili „Skutečná velikost“ nebo 100 %.
- **Objednávkový list pro tiskárnu:** uvádí, že číslování už je v PDF, a má místo pro perforaci a bločky.
- **Zásady ochrany osobních údajů:** říkají, jak dlouho se co uchovává, co zůstává v záložních kopiích a kdy se losování připojuje k externí službě.
- **Chyby ve vašem prohlížeči:** web se dozví, že stránka selhala, jen ze tří kódů, bez čehokoli, co by vás identifikovalo.
- **Vysvětlené losování:** stránka říká, jak losovat, proč lze výsledek ověřit a jak vynechat neprodané losy.
- **Propojené nástroje:** z ceníku, plakátu, kalendáře a kalkulačky se dostanete do generátoru a kalkulačka s sebou přenese počet losů.
- **Lišta prohlížeče:** v telefonu převezme barvu zvoleného motivu.
- **„Modelo“ místo „template“:** v portugalské verzi má nyní soubor z Canvy na všech stránkách stejný název.
- **Chybová hlášení:** říkají, co dělat dál, s názvy tlačítek Canvy ve vašem jazyce.
- **Úvodní stránka, „O aplikaci“ a časté dotazy:** všude je uvedeno 23 jazyků a lépe se vysvětluje, co se děje s vaší šablonou.
- **Kontrolní list prodeje:** název tomboly a záhlaví jsou čitelné v ruštině, řečtině, polštině, češtině, čínštině, japonštině a korejštině.
- **Kalkulátor:** nad limit čísel na jeden požadavek řekne, na kolik požadavků je rozdělit, a připraví první.
- **Výsledky vyhledávání:** popisy stránek jsou v několika jazycích úplnější.
- **Logo a QR na správném místě:** s polohou „Automaticky“ zůstanou na volném místě losu. Pokud zakryjí číslo, náhled na to upozorní.
- **Ceny tak, jak se píšou:** cena losu a kalkulačka rozpoznají více měn, například „kr. 5“ nebo „50.000đ“. Špatně napsaná cena se odmítne, místo aby se hádala.
- **Poukázky podle velikosti:** v ceníku se dvěma velikostmi vznikne poukázka pro každou z nich, s vlastní cenou.
- **Losování a povolení:** průvodce a časté dotazy vysvětlují drand a připomínají, že v Portugalsku je třeba metodu před prodejem odsouhlasit s obecním úřadem.
- **Karta vítěze:** přijímá identifikátor tomboly a popisky se dobře čtou ve všech jazycích.
- **Panel vlastníka:** cíle, které se právě zapisují, se už neztrácejí, a krátký výpadek databáze ve statistikách nezanechá díry.
- **Jednodušší tvorba losů:** vidět je to hlavní; zbytek je pod „Další možnosti“ a „Seznamy a sdílení“, které se v případě potřeby samy otevřou. Hotový krok má fajfku, uvidíte, co chybí k vytvoření, a po stažení se nabídne kontrolní list a losování.
- **Méně ruchu nahoře:** komentáře a hlášení problémů jsou v nabídce a zápatí odkazuje na licence.
- Úvodní stránka ukazuje ve čtyřech kartách, co lze dělat, zvlášť výhody a u každého nástroje popis.
- Titulky a popisy ve vyhledávačích nyní mluví hlavně o generátoru tomboly a méně o Canvě.

### Opraveno
- **Losy z galerie ve zvoleném jazyce**: „Č.“, „Jméno:“, „Tel.:“ a ukázkový text byly vždy v portugalštině. Písmena „Đ“, „Ď“ a „ď“ se už netisknou jako čtvereček. Jazyku se přizpůsobují i náhledy ve výběru návrhů.
- **Bezpečnější web**: nové limity pro obrovské soubory a obrázky, poškozená PDF a příliš mnoho požadavků. IP adresy se už neobjevují v protokolech serveru a stránka QR upozorňuje, že zkopírovaný los ukazuje stejný kód.
- **Dvě tomboly najednou:** každá karta má vlastní úlohu a návrhy se už nemíchají.
- **Obnovení stránky:** předpona, čísla k přeskočení, název a všechny další volby zůstávají.
- **Výpadek sítě v půlce:** generování upozorní a samo pokračuje a výpadek už nenechá web prázdný ani nesmaže zadané.
- **Zprávy bez sítě:** nástroje řeknou, co selhalo, a náhledy se vrátí s připojením.
- **Upozornění na vypršelou relaci:** vidí ho jen ten, kdo přišel o soubory, a nikdy na stránkách, které nic negenerují.
- **Losy z galerie:** dlouhý nadpis už není pod číslem a všechny ceny mají stejné písmo, čitelné i při 10.
- **Čitelnější plakát:** název spolku a volné řádky jsou dobře čitelné ve všech návrzích a bez nadpisu se řekne, co chybí.
- **Kalendář aktivit:** každý den zabírá jeden zarovnaný řádek a volby používají barvu motivu.
- **Velké písmo a telefon:** klepnutí do pole na iPhonu už stránku nezvětší a při dvojnásobném písmu není třeba posouvat do stran.
- **Ovládání klávesnicí:** obrys je v záhlaví dobře vidět ve všech motivech a záhlaví se už nezalamuje na dva řádky.
- **Záloha:** obsahuje kódy z „Moje uložená nastavení“ a návrhy sdílené odkazem.
- **Odkaz na losování:** vždy vede na výsledek, který byl na obrazovce, i když potom pole změníte.
- **Soubory relace:** už nezmizí po 30 minutách, dokud se stránka používá.
- **Výměna šablony při vytíženém serveru:** buď se vymění všechno, nebo zůstane vše po starém; obě šablony se už nemíchají.
- **„Moje uložená nastavení“:** uloží vždy to, co je na obrazovce, a obnoví všechny volby včetně QR kódu, podpisu a ořezových značek.
- **Ceník:** upozorní přímo u pole, když cena není platná, a změna příležitosti už nesmaže položky s cenou nebo fotkou.
- **Sdílený ceník nebo návrh:** otevření odkazu už nesmaže to, co jste připravovali; můžete se vrátit ke svému.
- **Karta vítěze:** dlouhé ceny a čísla se už neořezávají.
- **Čtečky obrazovky a klávesnice:** vylosovaná čísla se hlásí a fotku položky ceníku lze přidat bez myši.
- **Editor v jiných jazycích:** výchozí šablona se zobrazí v jazyce webu.
- **Vyřešený příklad:** průvodce uvádí, že případ je smyšlený, a výpočty sedí.
- **Podpůrné stránky:** seznam změn sbaluje starší verze, „Kontakt“ vždy uvádí funkční cestu a „Stránka nenalezena“ vede na úvodní stránku a k průvodcům.
- **Číslo mezi jinými slovy:** pokud je ukázkové číslo ve stejném textovém poli jako jiná slova, zůstanou na místě a číslo se už netiskne přes ně.
- **Číslice u hotového návrhu:** kdo používá galerii, už je nevidí jako povinné.
- **Texty s „0001“:** galerie vysvětlí, co změnit, když se text plete s číslem losu.
- **Objednávkový list pro tiskárnu:** už neuvádí „pouze černobíle“, když jsou losy barevné, a je čitelný v ruštině, řečtině, čínštině, japonštině a korejštině.
- **Záložní kopie:** i na přelomu roku se nahrazují po 8 týdnech.
- **Výukový průvodce:** všechna témata zůstávají na stránce, takže je vyhledávání v prohlížeči najde.
- **Videa:** ta, která byla před spuštěním bílá, mají nyní úvodní obrázek.
- **Jednotné a množné číslo:** u jediného lístku nyní čtete „1 číslo“ a „1 stránka“ a velikost souborů používá čárku nebo tečku vašeho jazyka.
- **Peníze v kalkulátoru:** v Portugalsku se píše „1500,00 €“ a zisk ukazuje procento, které se opravdu použilo ve výpočtu.
- **Kalendář aktivit:** začíná dnešním dnem tam, kde jste, a „Přidat den“ už dny neopakuje.
- **Název plakátu:** je čitelný s jakýmikoli zvolenými barvami.
- **Odkazy a kódy:** když nelze uložit nebo otevřít, hlášení to přesně řekne, a odkaz, který nepatří k návrhu, už v editoru nezpůsobí neočekávanou chybu.
- **Bez JavaScriptu:** upozornění se zobrazí v jazyce stránky a jsou tam i odkazy na Podmínky, Soukromí a seznam změn.
- **Zásady ochrany soukromí:** uvádějí, že na serveru zůstává i název uloženého nastavení, když si vyžádáte kód.
- **Povolení v Brazílii:** v brazilské portugalštině průvodci, časté dotazy i upozornění generátoru odkazují na Ministério da Fazenda, a ne na městský úřad.
- **Vypršela relace:** stránka to oznámí a odstraní stahování, které už nefungovalo.
- **Náhled:** nadpis ukazuje čísla, která jsou na listu, i při přeskocích a sériích, a když je server vytížen, zkusí to znovu sám.
- **Hodně losů na list:** při více než 24 se u „Vytvořit PDF“ vždy vyžaduje potvrzení.
- **Šablony s otočenou stránkou o 90° nebo oříznuté:** čísla vycházejí rovně, nebo stránka vysvětlí, proč se PDF nehodí.
- **Podobné série:** „a-“ a „A-“ už nemažou soubory jeden druhému a předpona s lomítkem už funguje.
- **Název tomboly v QR:** písmena s diakritikou zůstanou bez diakritiky, místo aby zmizela.
- **Neplatné hodnoty:** některé vyvolávaly neočekávanou chybu; teď zpráva říká, co opravit.
- **Editor losů:** obrys sleduje otočené texty a „Duplikovat“ respektuje limit obrázků.
- **Ukázkový plakát:** respektuje formát, barvy, logo a pozadí, které jste zvolili.
- **Ceník bez ztrát:** co píšete, zatímco se připravuje fotografie, zůstane, a nadpis i kombinace se řídí jazykem.
- **Losování s více cenami:** kód drand jde ke správné ceně a prázdné pole se už nepočítá jako nula.
- **Jeden los:** v částce k výběru se čte „1 los“ a upozornění už neobsahují slova s „(s)“.
- **Aplikace pro Windows (příští verze):** změna motivu nebo jazyka už nezavírá ceník, plakát, kalendář ani editor, a odchod s neuloženými změnami se nejdřív zeptá. Uložené soubory se otevírají stejně jako dřív.
- **Zásady ochrany osobních údajů:** popisují, co se stane, když si na blogu prohlédnete video z YouTube.
- **Série u hotových návrhů:** předpona („A-“) se vejde do rámečku čísla i na útržek a nezakrývá „Č.“.
- **Upozornění na relaci:** „brzy vyprší“ se už nezobrazuje, když v generátoru píšete.
- **Obrázky na plakátu a v editoru:** zpráva o odmítnutém obrázku uvádí správný limit a editor nikdy nepřekročí 5 obrázků.
- **Ceník v aplikaci pro Windows (příští verze):** otevření souboru nebo volba jiné příležitosti už nesmaže práci bez zeptání.
- **Texty:** opravena brazilská portugalština, štítky k vyzvednutí v ruštině, polštině a ukrajinštině a to, co návod říká o spadávce.
- **Přístupnost a vzhled:** lepší kontrast v některých motivech, volby, na které se na telefonu snáz klepne, lepší podpora čtečky obrazovky a klávesnice a stránka se už neposouvá do strany u dlouhých jmen v komentářích ani v Safari.
- **Generátor a QR:** chybové zprávy uvádějí správný limit, upozorní vás, když název tomboly na stránce QR přijde o písmena, pozměněný kód už nevypadá potvrzeně, galerie řekne, kolik PDF vznikne, a náhled se obnoví po novém nahrání šablony.
- **Stažené soubory:** název je v jazyce webu.
- **Ceník, kalendář a editor:** při dvou velikostech se už nic nepřekrývá, časy a popisky jsou čitelnější, v hindštině se stránky otevřou bez chyby, nová aktivita začíná v den, který se počítá, každá karta si drží svůj ceník, starý odkaz po změně zmizí a v editoru lze napsat šířku, výšku i velikost písma.
- **Texty:** opravené názvy tlačítek v ukrajinštině, němčině a švédštině, brazilská portugalština bez zbytků z Portugalska, čínské zprávy bez „státní loterie“, správné tvary u počtu položek a návody s předponami, které generátor přijme.
- Aplikace pro Windows: v editoru se nemožný rozměr hned opraví a návrh se přestane zasekávat; v kalendáři začíná nová aktivita prvním dnem, který se počítá, a popisek „Nepočítá se“ je vidět celý.
- V nizozemštině, italštině, rumunštině a katalánštině teď text oslovuje čtenáře všude stejně: v rozhraní, návodech i na stránkách nápovědy.

## 3.104.0 — 2026-12-04

### Novinky
- **Slovník chyb v administračním panelu** (karta „Erros“): každá signatura v knize chyb nyní má vysvětlení v jednoduchém jazyce, co obvykle znamená a zda ji majitel může ignorovat nebo musí zkontrolovat kód, vedle typu, trasy, třídy a místa, které se již zobrazovaly. Žádná nová data: jen interpretuje to, co panel už měl.

## 3.103.0 — 2026-12-03

### Vylepšeno
- **Více zemí a pojmenovaných robotů ve statistikách:** denní report a administrační panel nyní zobrazují název libovolné země (dříve ho mělo jen asi 20) a u návštěv robotů jméno známých robotů (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot nebo „Jiný robot"). Syrový User-Agent se nikdy neukládá: do statistik se dostane jen toto jméno z uzavřeného seznamu.

## 3.102.0 — 2026-12-03

### Novinky
- **Nová stránka «Často kladené otázky»** (`/perguntas-frequentes`, v nabídce «Nápověda»): 12 skutečných otázek a odpovědí o službě — zda je zdarma, účty, co se stane s nahranými soubory, limity čísel a velikosti, co dokazuje QR kód na losu, jak je losování ověřitelné, mobil a instalace jako aplikace, jazyky, aplikace pro Windows a licence na tombolu. Ve všech 23 jazycích, se strukturovanými daty `FAQPage`.

## 3.101.0 — 2026-12-03

### Novinky
- **Kalkulátor rentability tomboly** (`/calculadora-de-rifa`): plánovací nástroj, jen v prohlížeči, pro výpočet zisku dřív, než stanovíte cenu losu — zadejte náklady na ceny, další náklady, cenu losu a kolik jich chcete prodat, a uvidíte příjem, zisk a kolik losů musíte prodat jen na pokrytí nákladů.

## 3.100.0 — 2026-12-03

### Novinky
- **Nový slovník pojmů tomboly** (`/glossario-de-rifas`): stránka s jednoduchým vysvětlením pojmů webu a generátoru — série a předpona, útržek, přesah, kontrolní list, ověřitelné losování a jeho zárodek, galerie šablon, šablona, ořezové značky, ověřovací QR kód, číslo k přeskočení, arch a los, dávka v API, ceník, žetonová poukázka, soubor s číslicemi, výdejní lístky a editor šablon. Odkaz v menu «Nápověda» a v indexu «Jak na to».

## 3.98.0 — 2026-11-28

### Vylepšeno
- **Průvodce „Jak uspořádat tombolu pro spolek“ přepsán**: už nejmenuje jiné cílové skupiny (kluby, hasiče) ve vlastním úvodu; nyní popisuje výbor, který se zodpovídá valné hromadě, stanovy, členské příspěvky a pokladníka, který před schůzí ověřuje vyúčtování.

## 3.97.0 — 2026-11-27

### Vylepšeno
- **Přepsané průvodce „Jak uspořádat tombolu pro školu“ a „…pro hasiče“**: už nesdílejí stejnou stavbu a věty jako ostatní průvodce pro jednotlivé skupiny. Ten pro školu nyní popisuje, kdo rozhoduje (sdružení rodičů nebo školská rada), školní kalendář (schůzka rodičů, konec pololetí), a zdůrazňuje přímo v textu, nejen v tipu, že se na los nikdy nesmí psát jméno žáka ani jiné osobní údaje. Ten pro hasiče popisuje vlastní výbor nebo velení sboru, konkrétní důvod (techniku, hadice, ochranné prostředky), prodej dům od domu v uniformě a ověřovací QR kód, který udržuje důvěru těch, kdo kupují rok za rokem.

## 3.96.0 — 2026-11-27

### Vylepšeno
- **Průvodci pro klub a sousedskou slavnost mají nyní vlastní obsah**: `/rifas-para-clubes` a `/rifas-para-festas` už neopakují téměř stejný text jako ostatní průvodci podle publika; nyní popisují, co je pro každého specifické — výbor a barvy klubu, sponzoři; sousedský výbor (nebo jen skupina sousedů, bez formálního spolku) a kdo odpovídá za peníze až do losování.

## 3.95.0 — 2026-11-27

### Opraveno
- **Titulek úvodní stránky po načtení**: zobrazoval jen „Gerador de Rifas“ místo úplného titulku, který server už posílá tomu, kdo nespouští JavaScript; React nyní obnoví správný titulek.
- **Vizuální posun v záhlaví**: měření, co se vejde vedle názvu aplikace, mohlo na okamžik způsobit, že záhlaví přešlo na dva řádky a posunulo zbytek stránky níž; našla se skutečná příčina (ne reklamy) a opravila se.

### Vylepšeno
- **Úvodní stránka po sestavení neztrácí vysvětlení ani návody**: „Jak to funguje“, tutoriál, video, „O nás“ a návody „Jak na to“ jsou nyní také přímo na stránce, nejen v nabídce „Nápověda“.
- **Jazyky se načítají souběžně**: načítání textů rozhraní už nečeká na seznam jazyků jen proto, aby se určil jazyk stránky, což zrychluje první obsah na mobilech a pomalých připojeních.
- **Návod „Jak uspořádat tombolu pro farnost“ s vlastnějším hlasem**: rozhodnutí s farní radou, ověřitelné losování jako odpověď na důvěru kupujících, a už bez jmenování konkrétního úřadu (ten se liší podle regionu).

## 3.94.0 — 2026-11-26

### Opraveno
- **Malé písmo v galerii šablon, na mobilu**: v panelu „Bez šablony? Vyberte si z galerie“ se seznam „Kolik výher“, formát data a pole „text před datem“ zobrazovaly písmem 14 px, stejně jako tři pole opravená už v předchozí verzi. Nyní mají alespoň 16 px.
- **Krok 2 říká „(povinné)” jen když skutečně chybí**: při výběru šablony z galerie (která už obsahuje číslice) název kroku 2 už neříká „(povinné)“, dokud je pole vyplněné.

### Vylepšeno
- **Popis úvodní stránky už nevyžaduje Canvu**: popis zobrazovaný ve vyhledávačích zmiňoval jen šablonu z Canvy; nyní také říká, že lze místo toho vybrat hotovou šablonu z galerie.

## 3.93.0 — 2026-11-26

### Opraveno
- **Malé písmo ve třech polích na mobilu**: pole pro maximální počet na soubor, barvu čísel a název souborů zobrazovala text menší než 16 px, což v iOS Safari spouští automatické přiblížení při zaměření. Nyní mají stejnou velikost jako okolní pole.

### Vylepšeno
- **„O aplikaci“ nyní říká, kdo Generátor losů vytváří**: pokud se provozovatel služby identifikuje (stejné nastavení jako u Podmínek a Soukromí), stránka „O aplikaci“ nyní uvádí, kdo ji vytvořil a udržuje, a že aplikace pro Windows vznikla první.

## 3.92.0 — 2026-11-26

### Opraveno
- **Text kroku 4 („Cíl“) na webu**: návod a úvodní stránka říkaly „vyberte složku, kam se PDF uloží“, což platí jen pro aplikaci Windows — na webu se soubory stahují automaticky přes prohlížeč. Text webu už o žádné složce nemluví.

## 3.91.0 — 2026-11-26

### Vylepšeno
- **Galerie šablon má nyní stejnou vizuální váhu jako nahrání šablony**: na hlavní stránce už výběr hotového návrhu (bez Canvy) není druhořadý odkaz schovaný pod nahráváním PDF — má nyní stejně zvýrazněné pole.
- **Více odkazů mezi stránkami**: návody na losování a na ceník nyní odkazují na svůj vlastní nástroj (`/sorteio`, `/precario`) místo na generátor tombol, a hlavní stránka nově odkazuje i na rozpis návodů „Jak na to“ (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Opraveno
- **Stránka v portugalštině se už sama nepřepíná do jiného jazyka**: při návštěvě adresy bez předpony (`/`, `/tutorial`, …), aniž by prohlížeč řekl, že jazyk je portugalština — což platí pro mnoho vyhledávacích robotů a některé prohlížeče — se celý obsah a URL přepsaly na angličtinu. Adresa bez předpony nyní vždy znamená portugalštinu, jak bylo zamýšleno; 21 jazyků s předponou funguje jako dřív. `robots.txt` navíc už neblokuje úplně `/api/linguas`, `/api/textos`, `/api/guia(s)` a dokumentaci veřejného API (`/api/v1/docs`), aby je vyhledávače mohly správně vykreslit a zaindexovat.

### Vylepšeno
- **Rychlejší výběr jazyka**: nativní názvy jazyků ve výběru (jako „Tiếng Việt“ nebo „Čeština“) nyní používají systémové písmo místo písma značky, takže stránka už nemusí stahovat další glyfy jen pro jejich zobrazení — což zpomalovalo hlavní text a občas ho posouvalo.

## 3.89.0 — 2026-11-26

### Vylepšeno
- **Další tři knihovny obrysových obrázků v ceníku: Tabler Icons, Lucide a Material Symbols** (bez nutnosti uvedení autora): více než 100 položek získalo alternativy z těchto knihoven, vybrané jednotlivě tak, aby skutečně odpovídaly dané položce (na rozdíl od předchozích je nelze najít automaticky). Na rozdíl od barevných obrázků se tyto vykreslují barvou aktuálního textu — webu, aplikace pro Windows nebo zvoleného papíru v PDF — aby nikdy nezmizely na tmavém motivu nebo tmavém papíru.

## 3.88.0 — 2026-11-21

### Vylepšeno
- **Další dvě knihovny obrázků v ceníku: Twemoji a OpenMoji**: přidávají se k Noto Emoji a Fluent Emoji 3D, aniž by nahradily jakýkoli existující obrázek — výběr teď řadí obrázky podle knihovny, s názvem každé z nich. Twemoji (CC BY 4.0) a OpenMoji (CC BY-SA 4.0) vyžadují uvedení autorů, které se zobrazuje v Zásadách ochrany osobních údajů a, jen když se skutečně použije jeden z těchto obrázků, v zápatí vygenerovaného PDF a výdejních štítků.

## 3.87.0 — 2026-11-21

### Vylepšeno
- **Více obrázků na výběr v ceníku, z Fluent Emoji 3D od Microsoftu (licence MIT, bez nutnosti uvádět autora)**: všech 93 položek katalogu získalo, kromě dosavadních obrázků Noto Emoji, alternativu ve stylu 3D, kdykoli pro daný kód existuje — žádný dosavadní obrázek se přitom neztratil.

## 3.86.0 — 2026-11-21

### Vylepšeno
- **Mezera mezi losy a ořezové značky mezi každým z nich**: po zapnutí ořezových značek se volné místo, které dřív jen zvětšovalo okraj, mění na mezeru mezi losy, a značky (dřív jen na okrajích listu) se objevují i mezi každým losem.

## 3.85.0 — 2026-11-21

### Opraveno
- **Skutečná stránka 404**: špatný odkaz skrytě zobrazoval generátor pod stavem 404. Nyní se zobrazí skutečná přeložená stránka „Stránka nenalezena“ s odkazem zpět.
- **Záložní ikona (favicon.ico)**: pro staré nástroje, které kontrolují jen tuto cestu.

## 3.84.0 — 2026-11-21

### Novinky
- **Motiv „Narozeniny“ v galerii a v ceníku**: balónky, girlandy a konfety v růžové, tyrkysové a žluté — 25. motiv, který se přidává k těm stávajícím, aby narozeninová oslava měla svůj vlastní styl na losech, v ceníku i na žetonech.

## 3.83.0 — 2026-11-21

### Vylepšeno
- **Více obrázků na výběr pro položku ceníku**: každá položka katalogu může mít nyní až 8 obrázků (dříve 5) — všech 93 získalo alespoň jednu novou, vhodnou alternativu (voda vlnu, káva maté, dort konfety…).

## 3.82.0 — 2026-11-20

### Opraveno
- **Nerovnoměrné okraje při vyplnění listu méně losy, než se vešlo**: požadavek na méně losů na list, než bylo maximum, je zarovnal nahoru vlevo, s veškerým volným místem vpravo dole — rovný řez řezačkou už je neoddělil dobře. Nyní jsou vždy vystředěné, se stejným okrajem na všech čtyřech stranách.

## 3.81.0 — 2026-11-20

### Novinky
- **Štítky k vyzvednutí**: platí se na jednom místě a vyzvedává na jiném? Na stránce ceníku se každá položka stane štítkem s obrázkem, názvem, cenou (chcete-li) a zónou vyzvednutí (bar, kuchyně…), v počtu kopií, který zvolíte, 24 na list A4 s vodítky pro stříhání a jednou barvou na zónu. Kombinace dá jeden štítek na položku, každý v zóně svého oddílu (web i aplikace pro Windows; včetně návodu a videí).

## 3.80.0 — 2026-11-20

### Novinky
- **Kombinace napříč oddíly v ceníku**: spojte 2 až 4 položky z katalogu, i z různých oddílů (například bagetu a nápoj), do jedné ceny. Kombinace se objeví v novém oddílu «Kombinace a menu», s obrázky položek vedle sebe, a může mít vlastní název (web i aplikace pro Windows).

## 3.79.0 — 2026-11-20

### Novinky
- **Barvy a logo v ceníku**: můžete změnit hlavní barvu, barvu zvýraznění a barvu papíru motivu (ceny se samy upraví, aby byly vždy čitelné) a umístit logo svého spolku (PNG nebo JPG) do záhlaví vlevo či vpravo, nebo do zápatí (web i aplikace pro Windows). Barvy a umístění zůstanou v souboru ceníku i ve sdíleném odkazu; logo slouží jen k vykreslení náhledu a PDF a nikdy se neukládá.

## 3.78.0 — 2026-11-20

### Novinky
- **Až 5 obrázků na výběr u každé položky**: v ceníku klikněte na obrázek položky z katalogu a vyberte ten, který se vám líbí nejvíc, z nejvýše 5 (voda může být kapka, kohoutek, led nebo sklenice…). Volba je vidět v PDF a zůstane v souboru ceníku i ve sdíleném odkazu (web i aplikace pro Windows).

## 3.77.0 — 2026-11-20

### Vylepšeno
- **Úhlednější seznamy a řádky ceníku**: všechny rozbalovací seznamy na webu vypadají nově jako ostatní pole, se šipkou, která sleduje motiv (světlý i tmavý). V ceníku zabírají × pro odebrání položky a tlačítko fotky mnohem méně místa, ceny už neskáčou na druhý řádek a v telefonu je nahoře název a pod ním pole.

## 3.76.0 — 2026-11-20

### Novinky
- **Vlastní fotky v ceníku**: u každé položky můžete kliknout na «Foto» a místo ikony vložit vlastní obrázek (PNG nebo JPG; až 20 na ceník; web a aplikace pro Windows). Fotka se zmenší ve vašem počítači a slouží jen k vykreslení náhledu a PDF: neukládá se na server, do souboru ceníku ani do sdíleného odkazu.

## 3.75.0 — 2026-11-20

### Novinky
- **Sdílení ceníku odkazem** (na webu, když služba má databázi): «Sdílet odkazem» na stránce ceníku vytvoří odkaz, který může kdokoli otevřít, aby viděl a mohl pokračovat ve vašem ceníku (texty, položky, ceny a motiv). Uchová se 90 dní od posledního přístupu, bez čehokoli o tom, kdo ho sdílí; zásady ochrany soukromí byly aktualizovány.

## 3.74.0 — 2026-11-20

### Novinky
- **Dvě velikosti v ceníku**: zapněte «Dvě velikosti (dvě ceny u položky)» (web a aplikace pro Windows) a u každé položky napište dvě ceny (například malou a velkou, nebo položku a menu). Oba sloupce vyjdou zarovnané, s názvy, které zvolíte, nad nimi (výchozí «Malý» a «Velký»), a uloží se do souboru ceníku.

## 3.73.0 — 2026-11-20

### Novinky
- **Stolní karty**: ve formátu ceníku zvolte «Stolní karty (4 na list A4)» (web a aplikace pro Windows) a ceník vyjde jako karty A6, čtyři na listu A4 s čárkovanými vodítky pro řezání, připravené k tisku a vystřižení na stoly (až 12 položek).

## 3.72.0 — 2026-11-20

### Novinky
- **Ceník jako «tabule»**: nový motiv v seznamu «Příležitost a motiv» (i v aplikaci pro Windows): tmavozelené pozadí školní tabule, dřevěný rám a text psaný křídou (bílý a žlutý), ideální pro stánek, zahrádku nebo třídu.

## 3.71.0 — 2026-11-20

### Novinky
- **Číslované poukázky na žetony** (v ceníku, s vymyšlenou měnou; a «Extras → Ceník… → Číslované poukázky…» v aplikaci pro Windows): zvolte, kolik žetonů poukázka stojí, nadpis a poznámku, prohlédněte si poukázku v motivu ceníku a vytvořte je. Pokračuje v generátoru tombol, který poukázky očísluje se sériemi, ověřovacími QR kódy a listy připravenými k tisku.

## 3.70.0 — 2026-11-20

### Novinky
- **Generátor ceníků na akce** (`/precario` a «Extras → Ceník…» v aplikaci pro Windows): vyberte příležitost (navrhne se ta z aktuální doby) a položky z katalogu s obrázky, napište ceny v měně své země nebo ve vymyšlené (žetony…) a stáhněte PDF (nebo obrázek) připravené k tisku, v A5, A4 nebo A3 a s 24 motivy galerie. Přibyl i nový návod: «Jak udělat ceník na slavnost».

## 3.69.0 — 2026-11-19

### Novinky
- **Brazilská portugalština** (`/pt-br`): web, návody a právní stránky jsou nově i v brazilské portugalštině, s vlastní slovní zásobou, zásadami ochrany soukromí upravenými podle brazilského LGPD a automatickým výběrem jazyka, když má prohlížeč pt-BR. Evropská portugalština zůstává stejná, bez předpony v adrese.

## 3.68.0 — 2026-11-19

### Novinky
- **Tři nové návody podle tématu** (ne podle publika): jak číslovat losy, jak uspořádat ověřitelné losování (odkazuje na stránku «Losování») a kolik losů vytisknout a za jakou cenu. Najdete je ve «Všechny návody» (`/como-fazer`), ve 22 jazycích.

## 3.67.0 — 2026-11-19

### Novinky
- **Přehled návodů «Jak na to»** (`/como-fazer`): jedna stránka se všemi návody a krátkým popisem; každý návod končí odkazy na ostatní. Také v nabídce «Nápověda» («Všechny návody»).
- Návody a přehled sdělují Googlu svou cestu (Domů › Jak na to › návod), aby se mohla zobrazit ve výsledcích.

## 3.66.0 — 2026-11-19

### Novinky
- **Pozvánka k zanechání komentáře:** po stažení losů se (jednou na zařízení) objeví nenápadné upozornění s pozváním ke komentáři, klidně anonymnímu. Zavřete ho tlačítkem „Teď ne“.

## 3.65.0 — 2026-11-19

### Vylepšeno
- **Lehčí a bezpečnější web:** kdo jen generuje losy, stahuje o 24 % méně kódu (administrační panel, editor šablon a losování se načtou až při otevření stránky). Web nyní také posílá bezpečnostní hlavičky a odpovídá kontrolám odkazů a náhledům při sdílení.

## 3.64.0 — 2026-11-19

### Novinky
- **Týdenní záloha dat administračního panelu:** každé pondělí služba uloží do úložiště stejného poskytovatele jako databáze kopii historie, cílů, protokolu akcí, komentářů a SEO textů (posledních 8 týdnů), se skriptem pro obnovení.

## 3.63.0 — 2026-11-19

### Novinky
- **Skutečný výkon webu ve statistikách:** administrační panel ukazuje po dnech, jak dlouho trvá zobrazení stránky, jak moc se obsah posouvá a jak dlouho trvá odpověď na kliknutí, měřeno v prohlížečích návštěvníků (mobil a počítač). Jen tři anonymní čísla za návštěvu; Zásady ochrany soukromí byly aktualizovány.

## 3.62.0 — 2026-11-19

### Novinky
- **Původ návštěv ve statistikách:** administrační panel nově ukazuje, odkud návštěvy přicházejí, v obecných kategoriích (vyhledávání, sociální sítě, e-mail, jiné weby nebo přímo) a podle kampaně (utm_source), aby šlo měřit propagaci. Adresa původní stránky ani IP se nikdy neukládají; Zásady ochrany soukromí byly aktualizovány.

## 3.61.0 — 2026-11-19

### Novinky
- **Protokol akcí v administračním panelu:** kdo, co a kdy v panelu udělal, se uchovává 400 dnů (přihlášení, smazané nebo skryté komentáře, klíče API, SEO texty, cíle), bez údajů návštěvníků a hesel.

## 3.60.0 — 2026-11-19

### Novinky
- **Denní cíle v administračním panelu:** provozovatel nastaví cíl na den (relace, generování, vygenerovaná čísla, stažení…) a vidí, zda ho poslední den splnil, sedmidenní průměr a ve kolika dnech byl splněn; denní e-mailová zpráva obsahuje stejnou sekci.

## 3.59.0 — 2026-11-19

### Novinky
- **Stavy komentářů v administračním panelu:** provozovatel může každý komentář označit jako přečtený, oblíbený nebo skrytý (skrytý komentář zmizí z veřejné stránky, ale neztratí se), filtrovat podle stavu a vidět, kolik jich je nepřečtených.

## 3.58.0 — 2026-11-19

### Novinky
- **Kvóty bezplatného hostingu v administračním panelu:** vidět, kolik z 750 měsíčních hodin Renderu služba spotřebovala (s předpovědí do konce měsíce) a kolik místa zabírá databáze v bezplatném plánu Neon, s varováním v denní e-mailové zprávě dříve, než kvóty dojdou.

## 3.57.0 — 2026-11-19

### Novinky
- **Značky verzí v grafech administračního panelu:** každý denní graf označí den, kdy přišla nová verze aplikace (a denní zpráva řekne, jaká), aby šel nárůst chyb nebo doby odezvy spojit s aktualizací, která ho způsobila.

## 3.56.0 — 2026-11-19

### Novinky
- **Týdenní a měsíční souhrn e-mailem pro provozovatele webu:** v pondělí přijde souhrn týdne a 1. dne v měsíci souhrn měsíce, se součty porovnanými s předchozím obdobím a miniaturou každého dne. Čtou z trvalé historie. Pouze počty.

## 3.55.0 — 2026-11-19

### Novinky
- **Okamžitá e-mailová upozornění pro provozovatele webu:** při sérii chyb serveru, restartech motoru, paměti blízko limitu nebo neodpovídající databázi přijde varování ihned (bez čekání na denní zprávu a bez opakování po 6 hodin). Pouze počty.

## 3.54.0 — 2026-11-19

### Novinky
- **Trvalá historie v administračním panelu:** po půlnoci se uloží souhrn každého dne, takže denní vývoj nyní ukazuje měsíce a až 2 roky (dříve jen 90 dnů). Pouze počty, jako zbytek panelu.

## 3.53.0 — 2026-11-19

### Novinky
- **Denní e-mailová zpráva pro provozovatele webu:** každý den těsně po půlnoci přijde e-mail se vším, co se zaznamenalo za právě skončený den (využití, publikum, chyby a zdroje serveru), porovnané s průměrem předchozích 7 dnů, aby šlo aplikaci sledovat bez otevření panelu. Pouze počty: nikdy údaje návštěvníků.

## 3.52.0 — 2026-11-19

### Vylepšeno
- **Komentáře bez IP adresy:** místo IP se ukládá jen země, ze které byl komentář odeslán (vidí ji pouze provozovatel webu). IP adresa se už neukládá: ty u dřívějších komentářů byly smazány a Zásady ochrany soukromí byly aktualizovány.

## 3.51.0 — 2026-11-19

### Novinky
- **Komentáře:** stránka «Komentáře», kde každý vidí, co si ostatní o generátoru myslí, a stránka pro vlastní komentář: můžete zůstat anonymní nebo ukázat jméno (bez jména se zobrazí «Návštěvník č. …»). IP adresa se ukládá jen pro provozovatele webu, proti zneužití, nikdy se nezobrazuje a po 90 dnech se maže.
- **Nahlásit problém:** nová stránka, kde popíšete chybu; po stisknutí «Otevřít» se vytvoří přímo na GitHubu projektu, bez účtu (vaše IP se neodesílá a technické údaje prohlížeče jen pokud je přidáte).
- Obě stránky a tlačítka «Komentáře» a «Nahlásit problém» jsou dobře vidět v záhlaví, nabídce i patičce; Zásady ochrany soukromí (22 jazyků) vysvětlují, co se ukládá.

## 3.50.0 — 2026-11-18

### Vylepšeno
- **Záhlaví, které se přizpůsobí obrazovce:** všechny volby jsou zarovnané vpravo v jednom řádku bez mezer a jak se obrazovka zmenšuje, přesouvají se jedna po druhé do «hamburgerové» nabídky (nejdřív světlý/tmavý režim a vzhled, nakonec dar). Na telefonu zůstane jen název aplikace a tlačítko nabídky, která otevře stránky, nápovědu, sdílení a nastavení.

## 3.49.0 — 2026-11-18

### Novinky
- **Panel s vývojem den po dni:** nový pohled «Denní vývoj» ukazuje až za 90 dní vše, co server ukládá do databáze (relace, generování, vygenerovaná čísla, jazyky, země, vzhledy, galerii, editor, API, požadavky, doby odezvy, CPU a paměť…), s trendem každého ukazatele a stažením všeho do CSV. Je to funkce panelu majitele: návštěvníci žádný rozdíl nepoznají.

## 3.48.0 — 2026-11-18

### Vylepšeno
- **Nabídka «Nápověda» v záhlaví:** návod, video a průvodci «Jak na to» jsou nyní na jedné záložce, «Nápověda». Záhlaví je kratší a název aplikace je vždy vidět celý na jednom řádku, v každém jazyce i na každé velikosti obrazovky.

## 3.47.0 — 2026-11-15

### Vylepšeno
- **Galerie šablon:** seznam návrhů už se v některých motivech neořezává ani neposouvá; každá cena má své číslo; každé textové pole ukazuje limit znaků (například 12/50); a tlačítko «Použít tuto šablonu» už není nalepené na poslední pole.
- **Datum losování ve vlastním kalendáři:** místo pole prohlížeče (které ukazovalo «dd.mm.rrrr» a výběr v jiném jazyce, než má web) je tu kalendář ve 22 jazycích s měsíci a dny v týdnu ve zvoleném jazyce, datem zapsaným tak, jak ho tento jazyk píše, správným prvním dnem týdne a tlačítky «Dnes» a «Vymazat». Funguje s klávesnicí (šipky, Page Up/Down, Home/End, Enter a Esc).
- **Úplnější «O programu»:** text byl přepsán ve 22 jazycích a vysvětluje, pro koho generátor je, co dělá, co dělat po tisku, jak chrání soukromí a kde se dá používat.

## 3.46.0 — 2026-11-15

### Vylepšeno
- **Dar je lépe vidět:** má-li služba odkaz na dary, tlačítko se nyní zobrazuje v záhlaví (vedle «Sdílet») a po vytvoření souborů s krátkou výzvou. Zůstává i v patičce.

## 3.45.0 — 2026-11-14

### Vylepšeno
- **Galerie šablon na jednom řádku:** 24 návrhů se nyní vybírá v jednořádkovém poli, kde každá volba ukazuje miniaturu šablony, místo dlouhého seznamu tlačítek. Funguje s myší, dotykem i klávesnicí (šipky, Home/End, písmeno, Enter a Esc).

## 3.44.0 — 2026-11-14

### Vylepšeno
- **Soukromí:** počty využití nově zahrnují zemi návštěvy (jen kód, který odvodí síť hostingu; IP adresa se stále neukládá). Zásady ochrany soukromí to vysvětlují ve všech 22 jazycích.

## 3.43.1 — 2026-11-14

### Vylepšeno
- **Čistší zápatí:** průvodci «Jak na to» se nyní zobrazují jen ve skupině v záhlaví; už se neopakují dole na stránce.

## 3.43.0 — 2026-11-14

### Vylepšeno
- **Datum losování v kalendáři:** v galerii šablon vyberete datum v kalendáři a pak jak se zobrazí na losu (31. 12. 2026, 31. 12. 2026 zkráceně, 31. prosince 2026 nebo s dnem v týdnu), v jazyce stránky. Pořád ho lze napsat ručně, nově až 60 znaků.
- **Širší texty:** textové stránky (průvodci, návod, podmínky…) nově využívají celou šířku stránky, s méně řádky a odstavci.

## 3.42.0 — 2026-11-14

### Vylepšeno
- **Záhlaví:** nová skupina «Jak na to», vedle návodu, sdružuje průvodce (školy, spolky, kluby, hasiči, sousedské slavnosti a farnosti). Tlačítko «Sdílet» se přesunulo ze zápatí do záhlaví, zvýrazněné, a jeho seznam ukazuje ikony WhatsAppu, Telegramu, Facebooku, e-mailu a «Kopírovat odkaz».

## 3.41.0 — 2026-11-14

### Vylepšeno
- **Automatický náhled:** když změníte šablonu, číslice, logo nebo jakékoli pole, které mění výslednou stránku (čísla, číslice, arch, série, barvy, QR…), náhled se skutečnými čísly se obnoví sám, bez klepnutí na „Náhled“. Když je něco špatně, důvod se zobrazí vedle prohlížeče, bez oken.

## 3.40.0 — 2026-11-14

### Novinky
- **3 až 10 cen v galerii:** u všech 24 návrhů v galerii si vyberete, kolik cen los má (3 až 10; dříve nejvýše 3). Od 6 se řadí do dvou sloupců. Také v aplikaci pro Windows.

## 3.39.0 — 2026-11-13

### Novinky
- **Aplikace pro Windows 2.7:** galerie a editor šablon nově přijímají rozšířenou latinku, vietnamštinu, řečtinu, cyrilici, čínštinu, japonštinu a korejštinu, stejně jako web od verze 3.37 (hindština, arabština a hebrejština zatím chybí). Ke stažení na stránce Changelog.

## 3.38.0 — 2026-11-13

### Novinky
- **Tlačítko «Sdílet»:** v patičce a po vygenerování souborů na kartě s výsledkem. Otevře krátký seznam (sdílení telefonu nebo počítače, WhatsApp, Telegram, Facebook, e-mail a «Kopírovat odkaz»), aby o generátoru věděly další spolky, školy a výbory slavností. Odkazy obsahují jen adresu webu v použitém jazyce: žádné sledování a nic se neukládá. Má téma v návodu a video.

## 3.37.0 — 2026-11-13

### Novinky
- **Více písmen v galerii a v editoru šablon:** texty mohou nově obsahovat rozšířenou latinku (polštinu, češtinu, rumunštinu, turečtinu…), **vietnamštinu, řečtinu, cyrilici (ruštinu, ukrajinštinu)**, **čínštinu, japonštinu a korejštinu**. Hindština, arabština a hebrejština zatím chybí (potřebují techniku psaní, kterou generátor PDF nemá) a místo rozbitého obrázku ukážou varování. V PDF se mění jen napsaný text; co vycházelo stejně, vychází stejně.

## 3.36.0 — 2026-11-13

### Novinky
- **Návod «Jak na to» pro farnosti:** «Pro farnosti» (odkaz v patičce), s postupem krok za krokem, jak uspořádat farní tombolu: poutě, farní dny, opravy, vánoční balíčky a náboženství. Je ve všech 22 jazycích a připomíná, že se na obecním úřadě má ověřit, zda tombola vyžaduje povolení.

## 3.35.0 — 2026-11-13

### Novinky
- **Aplikace pro Windows 2.6:** nabídka «Extras» získává «Uložit zakázku…» a «Otevřít zakázku…» (soubor .rifas s čísly, názvem, sériemi, barvami a ořezovými značkami, bez šablony a cest), editor šablon umí přidávat obrázky (PNG nebo JPG) a «Zobrazení → Vzhled» se rozšiřuje ze 2 na 14 motivů webu (jen barvy). Přináší i to, co přišlo od verze 2.4: editor, 24 vzorů v galerii a 22 jazyků.

## 3.34.0 — 2026-11-13

### Novinky
- **Tři nové návody „Jak na to“:** „Pro kluby“, „Pro hasiče“ a „Pro slavnosti“ (odkazy v patičce), vždy s postupem krok za krokem, jak uspořádat tombolu. Jsou ve všech 22 jazycích a připomínají, že se na obecním úřadě má ověřit, zda tombola vyžaduje povolení.

## 3.33.0 — 2026-11-13

### Novinky
- **Veřejné API pro dávky** (`/api/v1`, se Swaggerem na `/api/v1/docs`): umožňuje jiným programům vytvářet více zakázek na losy z jedné šablony, s klíčem, denními kvótami a limity. Uživatelé webu mají vždy přednost.
- **Čtyři nové jazyky:** katalánština, ukrajinština, indonéština a vietnamština. Web i aplikace pro Windows nyní mluví 22 jazyky, s návodem, podmínkami, soukromím, průvodci a snímky obrazovky.
- **Texty pro vyhledávače upravitelné pro každý jazyk:** majitel upravuje v administračním panelu názvy, popisy a průvodce každého jazyka, uložené v databázi a bez nového nasazení.

## 3.32.0 — 2026-11-13

### Novinky
- **20 nových šablon v galerii (celkem 24):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Všechny nakreslené od nuly pro tento projekt, s útržkem, na webu i v aplikaci pro Windows (kde se galerie mění na rozbalovací seznam).

## 3.31.0 — 2026-11-13

### Novinky
- **Editor šablon v2:** zpět a znovu (Ctrl+Z, Ctrl+Y), duplikovat (Ctrl+D), změna pořadí kreslení, přidání loga (PNG nebo JPG) a **sdílení návrhu odkazem**: uchovává se 90 dní od posledního přístupu, bez obrázků a bez údajů o tom, kdo sdílí (zobrazí se jen tehdy, když služba má databázi). Zásady ochrany soukromí to uvádějí.
- **Aplikace pro Windows 2.5:** dostává editor šablon (nabídka Extra) a přechází na Python 3.15.

### Vylepšeno
- Changelog má odkaz ke stažení aplikace pro Windows.

## 3.30.0 — 2026-11-12

### Novinky
- **Stránky „Jak na to“:** dva psané návody, „Pro školy“ a „Pro spolky“ (odkazy v patičce), s postupem krok za krokem, jak uspořádat tombolu: navrhnout los, série pro třídu nebo prodejce, tisk s ořezovými značkami, hlídání prodeje a ověřitelné losování. Jsou ve všech 18 jazycích a připomínají ověřit na obecním úřadě, zda tombola vyžaduje povolení.

## 3.29.0 — 2026-11-12

### Vylepšeno
- **Reklamy po stranách:** když jsou reklamy zapnuté (zatím nejsou), na širokých obrazovkách se zobrazují po obou stranách obsahu, po jedné z každé strany, pevné a bez posouvání stránky; na ostatních obrazovkách je jeden blok na konci stránky. Stále se nezobrazují v editoru, ve vytvořených souborech ani v aplikaci pro Windows.

## 3.28.0 — 2026-11-12

### Novinky
- **Reklamy Google (připravené, vypnuté):** web může na konci úvodní stránky, návodu, „O programu“, losování a changelogu zobrazit blok reklam Google (AdSense). Nikdy se nezobrazují v editoru, ve vytvořených souborech, při ověřování losů, v panelu ani v aplikaci pro Windows a v Evropském hospodářském prostoru a ve Spojeném království až po vaší volbě ve zprávě o souhlasu od Google. Zásady ochrany soukromí to ve všech 18 jazycích uvádějí, když jsou reklamy zapnuté; zatím jsou vypnuté, dokud je provozovatel služby nenastaví.

## 3.27.0 — 2026-11-12

### Novinky
- **Editor šablon:** místo šablony z Canvy navrhněte los na webu (stránka „Editor šablon“, odkaz od kroku 1): přidejte texty, obdélníky, čáry a číslo 0001 (jednou, nebo dvakrát s útržkem), každý prvek přetáhněte myší nebo šipkami, změňte barvy, velikosti a pozadí a klikněte na „Použít tuto šablonu“. Obrazovka používá písmo Vera jako PDF, takže co vidíte, to dostanete; koncept zůstává jen v prohlížeči. Texty nesmí obsahovat řady jako 0123, které by program zaměnil s číslem losu (upozorní obrazovka i server).

## 3.26.0 — 2026-11-12

### Novinky
- **Pět nových motivů:** Halloween, Pláž, Staré noviny, Zelený terminál a Cirkusový plakát, každý ve světlé i tmavé verzi. Web má nyní 14 motivů; rozvržení je ve všech stejné (mění se jen barvy a vzhled).

## 3.25.0 — 2026-11-08

### Novinky
- **Jedna adresa pro každý jazyk pro vyhledávače:** každý jazyk má vlastní adresu (/en, /ja/tutorial…) s názvem, popisem a textem v tomto jazyce a web sděluje Googlu, které verze jsou rovnocenné (hreflang). Portugalština zůstává na /. Zvolený jazyk je nyní vidět v adresním řádku.

## 3.24.1 — 2026-11-08

### Vylepšeno
- **Zarovnaná zaškrtávací políčka:** „Jedna barva pro každou sérii“ a další políčka jsou nyní vedle textu, ne na druhém konci karty.

## 3.24.0 — 2026-11-08

### Vylepšeno
- **Návod se snímky obrazovky webu:** základní témata návodu nyní ukazují samotný web, ve všech 18 jazycích, místo aplikace pro Windows.

## 3.23.0 — 2026-11-08

### Novinky
- **Návod a video ke každé funkci:** návod má téma pro každou funkci (řady, seznam a kontrolní list, ořezové značky, galerie, vlastní značka, QR, losování, ukládání a sdílení, instalace jako aplikace, motivy), každé s krátkým videem nahraným přímo v rozhraní, v portugalštině a angličtině.
- **Changelog, Podmínky, Soukromí a Kontakt v 18 jazycích:** text se zobrazí ve zvoleném jazyce. Changelog má přeložené shrnutí každé verze (úplný je portugalský); právní texty jsou překlady bez kontroly rodilými mluvčími a při rozdílech platí portugalská verze.
- **Aplikace pro Windows 2.4** s tím, co web získal od verze 3.10: nabídka „Doplňky“ s řadami, předponami a barvou řady, vynechanými čísly, barvou čísel, logem, ořezovými značkami, galerií šablon, ověřitelným losováním a exportem seznamu (CSV) a kontrolního listu; a automatický vánoční vzhled v prosinci. Ověřovací QR a instalace jako aplikace zůstávají jen na webu.

## 3.22.0 — 2026-11-08

### Vylepšeno
- **Kontrast 9 motivů skutečně změřen:** test v prohlížeči měří text proti skutečným pixelům pozadí, ve světlém i tmavém režimu (WCAG AA), a co neprošlo, bylo opraveno.
- Velká dekorativní čísla kroků už čtečky obrazovky nečtou.

## 3.21.0 — 2026-11-08

### Novinky
- **Ověřitelné losování** (stránka „Losování“): losuje čísla z rozsahu (s vynechanými čísly) tak, aby je kdokoli mohl zopakovat a získat stejný výsledek, s veřejným semínkem. Probíhá v prohlížeči a „Kopírovat odkaz“ sdílí totéž losování.
- Metoda je popsána krok za krokem, s referenční implementací, která dává stejná čísla jako web.

## 3.20.0 — 2026-11-08

### Novinky
- **QR na každém losu:** ověřovací QR kód v rohu každého losu (šablony s jedním losem), s volbou rohu a velikosti. Po naskenování se otevře stránka potvrzující, že tato služba vydala kód pro daný los. Podepsáno klíčem, který má jen server; bez databáze. Nedokazuje platbu ani výhru.
- Objeví se, jen když majitel služby nastaví klíč. Zakázky s QR mají strop 10 000 čísel.

## 3.19.0 — 2026-11-08

### Novinky
- **Vlastní značka:** barva čísel (jakákoli šablona; barva řady má přednost) a **logo** spolku na každém losu (PNG nebo JPG do 2 MB, šablony s jedním losem), s rohem a velikostí (10 až 40 %). PNG zachová průhlednost.
- Logo zůstává jen v relaci (smaže se s ní i příkazem „Vymazat vše“) a vidíte ho v náhledu.

## 3.18.0 — 2026-11-08

### Novinky
- **Galerie šablon:** vyberte jeden ze čtyř návrhů (Bosque, Quermesse, Natal a Gala), napište název, organizaci, až tři ceny a datum, prohlédněte si náhled a klikněte na „Použít tuto šablonu“: šablona i číslice jsou hotové. Každý návrh je los s útržkem.
- Návrhy jsou původní pro tento projekt, ve volném písmu Vera. Písmo má jen latinku: u jiných písmen se zobrazí upozornění.

## 3.17.0 — 2026-11-08

### Novinky
- **Ořezové značky:** zaškrtávací pole v panelu listu (šablony s jedním losem) nakreslí krátké čárky na okrajích, které prodlužují každou řeznou linii. Vyžaduje alespoň 3 mm okraj.
- **Útržek** (číslo dvakrát na každém losu) fungoval už dřív: nyní je otestován a zdokumentován.
- **Spadávka** se už respektuje: má-li PDF z Canvy menší TrimBox než stránka, los je jen to, co leží uvnitř.

## 3.16.0 — 2026-11-08

### Novinky
- **Export seznamu losů (CSV):** soubor pro Excel nebo Calc, jeden los na řádek (řada, číslo a prázdné sloupce Jméno, Kontakt, Zaplaceno), s předponami, řadami a vynechanými čísly.
- **Kontrolní list prodeje (PDF):** tabulka A4 k vytištění a ručnímu vyplnění (36 losů na stránku, s polem „zaplaceno“). V jazycích, jejichž písmena PDF nenapíše, jsou záhlaví anglicky.
- Na serveru se nic neukládá: seznam vzniká jen z formuláře.

## 3.15.0 — 2026-11-08

### Novinky
- **Řady a předpony:** text před číslicemi (A- dá A-0001). U více řad oddělených čárkami každá opakuje rozsah a má vlastní PDF. Předpona smí obsahovat písmena, mezeru, tečku, pomlčku a lomítko (nejvýše 6 znaků, bez číslic).
- **Vynechání čísel:** 13, 100-110 odebere tato čísla z řady (souhrn, soubory i kontrola počítají jen to, co se tiskne).
- **Barva pro každou řadu.**
- To vše je také v „Kopírovat odkaz“ a v náhledu.

## 3.14.0 — 2026-11-08

### Novinky
- **Instalace jako aplikace (PWA):** nainstalujte web v telefonu nebo počítači; kostra aplikace se otevře i bez sítě (generování stále potřebuje server). Jednoduchý service worker ukládá jen stránku, soubory aplikace a texty rozhraní a nikdy se nedotkne vašich souborů ani požadavků na generování.

## 3.13.0 — 2026-11-08

### Novinky
- **Zapamatování souboru s číslicemi:** kdo se vrátí příští rok, nemusí ho opakovat. Zůstává jen ve vašem prohlížeči (nikdy na serveru) a použije se s novou šablonou; výběr jiného ho nahradí a „Vymazat vše“ ho smaže.
- **Kopírovat odkaz:** tlačítko, které zkopíruje odkaz s hodnotami formuláře (od, do, režim, maximum na soubor, papír, okraj a název). Kdo ho otevře, uvidí stejné hodnoty; soubory v odkazu nikdy nejsou.

## 3.12.0 — 2026-11-08

### Novinky
- Stránky **Podmínky použití**, **Zásady ochrany soukromí** a **Kontakt**, odkazované v patičce. Jsou to předběžné verze, které je třeba před zpoplatněním služby zkontrolovat s právní pomocí.
- **Tlačítko pro dary** v patičce: objeví se, jen když majitel nastaví odkaz. Kontaktní e-mail a jméno odpovědné osoby také pocházejí z konfigurace serveru, nikdy z kódu.

## 3.11.0 — 2026-11-08

### Novinky
- **Trychtýř používání** v administraci: kolik událostí je v každém kroku (relace, šablona, číslice, náhled, generování, stažení) a jaká část předchozího kroku došla k dalšímu. Ukazuje, kde lidé končí. Počítá události, ne osoby.

## 3.10.0 — 2026-11-08

### Novinky
- Tato stránka: **Changelog** se vším, co se mění, verze po verzi.
- V **prosinci** je automatickým motivem **Vánoce** (pro toho, kdo žádný nezvolil). Volba jiného motivu se dál pamatuje.

### Vylepšeno
- O jednu závislost méně na serveru (`python-multipart` se už nepoužíval: soubory přicházejí jako surové tělo).

## 3.9.0 — 2026-11-08

### Novinky
- Rozvržení pro **velké obrazovky** (4K, ultraširoké) a **nové telefony**: kompaktní záhlaví a tlačítka 44 px.
- Náhled ukazuje obrázek, když prohlížeč neumí zobrazit PDF na stránce (Chrome v Androidu).
- Administrace zaznamenává **typ obrazovky** (třída, velikost, rodina), aniž by ukládala cokoli osobního.
- Služba se sama volá každých 10 minut, aby neusnula.

## 3.8.0 — 2026-11-08

### Novinky
- **Administrace** (jen pro majitele, s heslem) s grafy a vysvětlením systému a používání: jen souhrny, nikdy osobní údaje.

## 3.7.0 — 2026-11-08

### Novinky
- **SEO**: název, popis a text pro každou stránku, `robots.txt`, `sitemap.xml` a skutečná chyba 404 u neexistujících stránek.

## 3.6.0 — 2026-11-08

### Vylepšeno
- Web dodává **jediný soubor JavaScriptu**, zakódovaný a předem zkomprimovaný: to, co se přenáší, je mnohem menší než dřív.

## 3.5.0 — 2026-11-08

### Novinky
- Motiv **Matrix Gamer**: déšť zelených znaků a neonová záře.

## 3.4.0 — 2026-11-08

### Vylepšeno
- Styly přecházejí na **Sass** a vycházejí jako **jediné CSS**. Struktura stránky je ve všech motivech stejná: motiv mění jen barvy a formátování.

## 3.3.0 — 2026-11-07

### Novinky
- **Motivy**: Premiado (nový výchozí vzhled) a sedm dalších (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala a Natal), každý světlý i tmavý.
- Nová ikona aplikace.
