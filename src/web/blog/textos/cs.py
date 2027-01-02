ARTIGOS = {
    "passos": {
        "titulo": "Číslované losy do tomboly ve 4 krocích",
        "resumo": "Kompletní průvodce generátorem: nahrajte šablonu, vyberte čísla, vytvořte PDF, sledujte prodej a vylosujte vítěze, bez zakládání účtu.",
        "seccoes": [
            {"titulo": "Než začnete", "paragrafos": [
                "Tombola spojuje tři úkoly: vyrobit losy, vědět, kdo drží které číslo, a vylosovat výherce bez hádek. Tento článek jde tímto pořadím s příkladem, který můžete zkopírovat: spolek, který potřebuje 1000 losů na letní slavnost.",
                "Potřebujete počítač nebo telefon s prohlížečem. Účet není nutný. Pravidla se v jednotlivých zemích liší, proto si před prodejem prvního losu ověřte požadavky u místního úřadu.",
                "Pokud chcete použít vlastní návrh, připravte dva soubory: šablonu losu v PDF a druhý soubor s číslicemi 0 až 9 stejným písmem. Pokud žádný návrh nemáte, na webu je připraveno {desenhos} hotových.",
            ]},
            {"titulo": "Krok 1: šablona losu", "paragrafos": [
                "Otevřete stránku {criar:pro vytvoření tomboly}. V Canvě nebo v jiném programu napište ukázkové číslo 0001 na útržek i do hlavní části losu a uložte PDF. Číslo musí být text, ne obrázek. Používá se jen první stránka.",
                "Můžete nahrát jeden los nebo hotový list s čísly 0001, 0002, 0003 a tak dále. Když šablona obsahuje jediný los, generátor list zaplní kopiemi, kolik se jich vejde, a ukáže pole {t:lay_papel}, {t:lay_margem} a {t:lay_por_folha}. Pokud se vejde víc než 24, upozorní, že losy budou malé a špatně se řežou.",
                "Bez návrhu máte v tomtéž kroku dvě možnosti: galerii {modelos:hotových návrhů} nebo {editor:editor}. V obou případech jsou číslice připraveny a krok 2 můžete přeskočit.",
            ]},
            {"titulo": "Krok 2: písmo čísel", "paragrafos": [
                "Generátor píše čísla stejným písmem jako váš návrh, proto potřebuje vidět všech deset číslic. Nejlepší je PDF s textem 0123456789 ve stejném písmu a tloušťce, protože výsledek je ostrý v jakékoli velikosti. Přijímá i PNG nebo JPG s číslicemi v jedné řadě a malou mezerou mezi nimi. Každý soubor může mít nejvýš {upload_mb} MB.",
                "Po nahrání obou souborů analýza ukáže, kolik losů na stránku našla a jaká ukázková čísla přečetla. Pokud nenajde 0001, vraťte se k návrhu a ověřte, že je číslo textem.",
            ]},
            {"titulo": "Krok 3: čísla", "paragrafos": [
                "V příkladu spolku napište 1 do pole {t:de} a 1000 do pole {t:ate}. Pole {t:algarismos} určuje počet číslic: při 4 bude první los 0001. Chcete-li prodávat různé bloky, napište předponu do {t:web_prefixos}: A- dá A-0001. Při A-, B- každá řada opakuje rozsah a má vlastní PDF. V {t:web_saltar} můžete vynechat čísla, například 13, 100-110.",
                "Pokud budete listy řezat gilotinou, zapněte {t:web_marcas}. Napíšete-li cenu do {t:web_preco_cada}, web ukáže, kolik tombola vynese, když se prodá všechno. Při 1000 losech po 50 Kč je to 50 000 Kč, než odečtete náklady.",
                "Výsledek lze dostat dvěma způsoby. {t:modo_varios} rozdělí práci do souborů s nejvyšším počtem čísel, který musí být násobkem losů na list. {t:modo_unico} vše spojí do jednoho souboru.",
            ]},
            {"titulo": "Krok 4: vytvoření a tisk", "paragrafos": [
                "Vyplňte {t:nome_ficheiros}, je to povinné pole. Stiskněte {t:previa}, abyste viděli první list se skutečnými čísly a zkontrolovali písmo, velikost a polohu. Pak stiskněte {t:gerar}. Každé PDF se na konci kontroluje: stránky a čísla.",
                "Jeden soubor se stáhne jako PDF, více souborů jako ZIP se všemi. Názvy obsahují to, co napíšete, a rozsah, například „Letní slavnost - 0001 - 0300.pdf“. Při tisku zvolte „Skutečná velikost“ nebo 100 %, nikdy „Přizpůsobit stránce“, jinak se losy změní velikost.",
            ]},
            {"titulo": "Kontrola prodeje", "paragrafos": [
                "Číslování je jen polovina práce. {t:web_exportar_csv} vytvoří soubor, který se otevře v Excelu nebo v Calcu, s jedním losem na řádek a prázdnými sloupci pro jméno, kontakt a platbu. {t:web_folha_controlo} nabídne totéž v PDF, k vytištění a vyplnění perem u stánku bez počítače.",
                "Tlačítko {t:web_copiar_ligacao} zkopíruje adresu s čísly a zvolenými možnostmi. Nenese váš návrh ani číslice: kdo ji otevře, musí nahrát soubory. Hodí se k předání nastavení kolegovi nebo k tomu, abyste je nemuseli psát znovu.",
            ]},
            {"titulo": "Losování a další nástroje", "paragrafos": [
                "Po prodeji použijte stránku {sorteio:losování}. Zadejte první a poslední číslo, vyřaďte ta, která se neprodala, a použijte veřejný kód, který nikdo neovládá. Každý může výpočet zopakovat a výsledek ověřit.",
                "Kolem tomboly jsou další nástroje: {calculadora:kalkulačka} pro nastavení ceny, {cartaz:plakát} pro oznámení, {precario:generátor ceníku} pro stánek s jídlem a {calendario:kalendář akcí}. Web je dostupný v {n_linguas} jazycích. Pokud se raději učíte z obrázků, podívejte se na {tutorial:návod krok za krokem}.",
            ]},
            {"titulo": "Seznam pro den tisku", "paragrafos": ["Než pošlete všechno do tiskárny, věnujte pět minut tomuto:"], "lista": [
                "Potvrzené povolení nebo oznámení, pokud je potřeba.",
                "Datum losování, ceny a kontakt viditelné na losu.",
                "Náhled zkontrolovaný, s číslicemi ve správném písmu.",
                "Jeden zkušební list vytištěný na 100 % a změřený pravítkem.",
                "Seznam CSV nebo kontrolní list stažený.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Jak navrhnout los bez instalace programů",
        "resumo": "Nemáte Canvu? Nakreslete los v editoru webu: texty, tvary, útržek a číslo. Začněte od nuly nebo od ukázky a vytvořte PDF s čísly.",
        "seccoes": [
            {"titulo": "Kdy je editor nejlepší volbou", "paragrafos": [
                "{editor:Editor} je určen pro lidi, kteří potřebují los za pár dní a nechtějí se učit grafický program. Kreslíte v prohlížeči myší nebo prstem a výsledek jde rovnou do generátoru jako šablona.",
                "Pokud už máte návrh v Canvě, který se vám líbí, editor nepotřebujete: exportujte PDF a nahrajte ho. Pokud chcete jen napsat název a ceny do hotového rozvržení, galerie {modelos:hotových návrhů} je rychlejší. Editor je mezi nimi: každou věc umístíte, kam chcete, a nic nemusíte instalovat.",
            ]},
            {"titulo": "Začít od nuly nebo od ukázky", "paragrafos": [
                "Tlačítko {t:web_editor_modelo} vloží na obrazovku kompletní los: název spolku a místo, nadpis, dvě ceny, datum losování, číslo na místě a útržek pro prodejce. Jsou to ukázková slova k nahrazení. Pro většinu tomboly je snazší upravit tento návrh, než začínat od nuly.",
                "Pokud chcete začít s prázdným plátnem, stavebních prvků je málo a stačí:",
            ], "lista": [
                "{t:web_editor_texto}, s velikostí, barvou, tučným písmem a zarovnáním.",
                "{t:web_editor_retangulo}, pro rámečky a barevné pásy.",
                "{t:web_editor_linha}, například k označení, kde se útržek odtrhává.",
                "{t:web_editor_numero}, ukázkové číslo, které generátor nahradí.",
                "{t:web_editor_imagem}, pro logo, jako PNG nebo JPG do 1 MB.",
            ]},
            {"titulo": "Číslo a útržek", "paragrafos": [
                "Jedno pravidlo je důležité. Číslo 0001 se objeví jednou, nebo dvakrát, pokud má los útržek. S útržkem je totéž číslo na obou stranách: jedna část zůstane prodejci, druhá jde kupujícímu. V den losování to řeší spory.",
                "Ostatní texty nesmí obsahovat posloupnosti jako 0123, protože by je generátor zaměnil za číslo losu. Data nevadí. U telefonního čísla se odmítne samostatná skupina začínající nulou, jako 000 v „601 000 123“: napište číslo bez mezer.",
            ]},
            {"titulo": "Uspořádání prvků", "paragrafos": [
                "Přetáhněte každý prvek na místo. Pokud se něco schovalo za obdélníkem, použijte {t:web_editor_frente}. Pro zopakování řádku s cenou použijte {t:web_editor_duplicar} a změňte jen text. Když uděláte chybu, jsou tu {t:web_editor_desfazer} a {t:web_editor_refazer}. Můžete také zvolit barvu pozadí, otočit text o 90 stupňů (užitečné na útržku) a změnit velikost losu.",
                "Praktická rada: málo barev a velké písmo. Los se čte v ruce, často ve spěchu. Zvýrazněte hlavní cenu, nechte dobře viditelné datum a kolem čísla nechte prostor.",
            ]},
            {"titulo": "Předání generátoru", "paragrafos": [
                "Až budete spokojeni, stiskněte {t:web_galeria_usar}. Rozvržení se stane vaší šablonou, číslice jsou připraveny a zbývá už jen {criar:vybrat čísla}. Dál je to jako každá jiná tombola: rozsah, volitelná předpona, řezací značky, náhled a PDF.",
                "Například třída chce 200 losů. Navrhne los s útržkem, vybere rozsah 1 až 200, v náhledu zkontroluje list a vygeneruje. Pokud se na list vejde 5 losů, vytiskne 40 listů. Pokud 8, vytiskne 25.",
                "Než vytisknete celý nápad, vytiskněte první list na 100 %, vystřihněte jeden los a ověřte, že velikost sedí a malé písmo je čitelné. To je chvíle vrátit se do editoru, ne až po vystřihání všech 40 listů.",
            ]},
            {"titulo": "Co napsat na los", "paragrafos": [
                "Editor vám nic nenařizuje, proto se vyplatí mít před navrhováním seznam po ruce. Na část pro kupujícího napište: kdo pořádá, název tomboly, cenu, ceny, datum, čas a místo losování a číslo. Pokud má povolení číslo, napište je také; zeptejte se toho, kdo ho vydává, co los musí obsahovat.",
                "Na útržku je podstatné číslo a místo pro ruční zápis jména a kontaktu kupujícího. Nakreslete na to dvě dlouhé čáry. Mezi text a okraj nechte okraj, aby krátké vystřižení nevzalo písmena.",
            ]},
            {"titulo": "Uložení návrhu na později", "paragrafos": [
                "Pokud to služba umožňuje, tlačítko {t:web_editor_partilhar} zkopíruje odkaz na návrh. Je uchován 90 dní bez obrázků a kdokoli s odkazem jej může otevřít, proto do něj nepište osobní údaje. Je to dobrý způsob, jak požádat kolegu o kontrolu textů.",
                "Pokud je náklad velký, podívejte se také na {graficas:průvodce tiskárnou}: pár pokynů k okrajům a řezání může ušetřit dotisk.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Hotové šablony losů pro ty, kdo nepoužívají Canvu",
        "resumo": "V generátoru je {desenhos} hotových návrhů losů s útržkem. Vyberte jeden, napište nadpis, ceny a datum a získáte číslované PDF k tisku.",
        "seccoes": [
            {"titulo": "Hotový návrh bez exportování", "paragrafos": [
                "Vytvořit los od nuly trvá dlouho a správný útržek ještě déle. Generátor proto obsahuje {desenhos} původních návrhů, každý s útržkem a číslem na správném místě. Nepotřebujete Canvu, exportované PDF ani soubor s číslicemi: o to se galerie postará.",
                "Jsou návrhy na Vánoce, Velikonoce, masopust, pouťové slavnosti, podzimní sklizeň a léto, další pro školy, hasiče a fotbal, a také neutrálnější, jako Gala nebo Minimalista. Všechny uvidíte na stránce {modelos:šablon losů}.",
            ]},
            {"titulo": "Otevřete galerii a vyberte", "paragrafos": [
                "Na stránce {criar:pro vytvoření tomboly} stiskněte {t:web_galeria}. Prohlédněte si návrhy a vyberte ten, který se hodí k příležitosti. Myslete také na tiskárnu: světlé pozadí spotřebuje méně inkoustu a při černobílém tisku lépe obstojí návrh s velkým kontrastem.",
            ]},
            {"titulo": "Vyplňte své údaje", "paragrafos": ["Každý návrh chce jen pár věcí:"], "lista": [
                "{t:web_galeria_titulo}: například „Vánoční tombola“.",
                "{t:web_galeria_organizacao}: spolek, třída nebo farnost.",
                "{t:web_galeria_premios}: od 3 do 10 políček podle toho, co zvolíte v {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: vybrané v kalendáři nebo napsané ručně.",
                "Cena losu a číslo povolení, pokud je chcete vytisknout.",
            ]},
            {"titulo": "Datum, ceny a písmo", "paragrafos": [
                "Datum může být ve formátu vašeho jazyka, s pár slovy před ním, například „Losování“. Všechny ceny mají stejné písmo, které se zmenšuje, když jich je hodně nebo jsou dlouhé, proto pište stručně: „Vánoční koš“ se čte lépe než celá věta. Texty mohou být v latince, řečtině nebo cyrilici, a také v čínštině, japonštině nebo korejštině. V hindštině, arabštině nebo hebrejštině se zobrazí upozornění, protože návrhy tato písmena nemají.",
                "Číslo povolení je nepovinné a tiskne se malým písmem. Web jej neověřuje: zeptejte se místního úřadu, co los musí obsahovat.",
            ]},
            {"titulo": "Kolik losů na list", "paragrafos": [
                "V {t:web_galeria_tamanho} jsou tři volby. Při 5 losech na list A4 má každý los přibližně 189 × 54 mm, pohodlně na jméno a telefon na losu. Při 8 jsou kolem 98 × 70 mm a při 10 kolem 98 × 56 mm, což šetří papír.",
                "Pro 500 losů: při 5 na list je to 100 listů, při 8 jich je 63 a při 10 jich je 50. U malé tomboly je rozdíl malý; u velké za to stojí přemýšlet.",
                "Jeden detail při 8 na list: maximální počet čísel v souboru musí být násobkem 8 a obvyklá hodnota 300 jím není. Web upozorní a navrhne 296.",
            ]},
            {"titulo": "Od návrhu k PDF", "paragrafos": [
                "Zkontrolujte náhled a až bude vše v pořádku, stiskněte {t:web_galeria_usar}. Návrh se stane šablonou, přesně jako když nahrajete vlastní PDF. Pak vyberete {t:de} a {t:ate}, předponu, pokud prodáváte po blocích, {t:web_marcas}, pokud budete řezat, název souborů a {t:gerar}.",
                "Pokud necháte pole prázdná, web se zeptá, zda použít ukázkový text. Tu otázku si pozorně přečtěte: nikdo nechce tisknout 500 losů s vymyšlenými cenami.",
                "Při tisku zvolte „Skutečná velikost“ nebo 100 %. U losů, které mají putovat v kapsách, lépe obstojí papír 160 g/m² než běžný; ověřte, co vaše tiskárna přijímá.",
            ]},
            {"titulo": "Příklad od začátku do konce", "paragrafos": [
                "Výbor sousedské slavnosti chce prodat 400 losů po 25 Kč, s košem, šunkou a lahví vína jako cenami. Otevře galerii, vybere Arraial, napíše název a jméno výboru, tři ceny, datum poslední noci slavnosti a cenu. Zvolí 5 losů na list.",
                "Po stisknutí tlačítka pro použití návrhu zadá čísla od 1 do 400, zapne řezací značky a soubory pojmenuje „Arraial“. Vyjde 80 listů ve dvou PDF, první s 300 čísly, druhý se 100, v ZIPu. Vytiskne, řeže jeden list po druhém a každému prodejci rozdá bloky po 20 losech, s poznámkou na kontrolním listu, kdo má který blok.",
            ]},
            {"titulo": "Když galerie nestačí", "paragrafos": [
                "Hotové návrhy umožňují změnit text, barvu čísel a přidat logo, ale nelze přesouvat prvky. Pokud to potřebujete, použijte {editor:editor} a nakreslete vlastní los, nebo ho vytvořte ve svém oblíbeném programu a nahrajte PDF.",
                "Až budou losy hotové, {cartaz:plakát} se stejnými cenami a datem pomůže je prodat.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Číslování tisíců losů bez kopírování stránek",
        "resumo": "Jak očíslovat 5000 losů nebo víc: samostatné soubory, počty listů, řady pro prodejce, řezání, sledování prodeje a tiskárna.",
        "seccoes": [
            {"titulo": "Problém velkých tombol", "paragrafos": [
                "S padesáti losy se čísla dají ještě napsat ručně. S 5000 by duplikování stránek v grafickém programu a přepisování číslo po čísle zabralo hodiny a stačí jedno přehlédnutí, aby vznikly dva stejné losy. V den losování jsou dva majitelé jednoho čísla to nejhorší, co se může stát.",
                "Generátor jde opačně: los nakreslí jednou a každé číslo zapíše na své místo. Přijme až {max_numeros} čísel v jednom požadavku.",
            ]},
            {"titulo": "Příprava zakázky", "paragrafos": [
                "Na stránce {criar:pro vytvoření tomboly} nahrajte šablonu v PDF a soubor s číslicemi, nebo vyberte návrh z galerie. Potom napište 1 do {t:de} a 5000 do {t:ate}. Zkontrolujte pole {t:algarismos}: při 4 bude první los 0001 a poslední 5000. Pokud chcete všude pět číslic, napište 5.",
                "Před generováním shrnutí pod poli ukáže, kolik bude čísel, PDF a listů. Je to správné místo, kde odhalit přebytečnou nulu.",
            ]},
            {"titulo": "Kolik listů a souborů", "paragrafos": ["Počet listů závisí na tom, kolik losů se vejde na každý. Pro 5000 losů:"], "lista": [
                "5 na list: 1000 listů.",
                "8 na list: 625 listů.",
                "10 na list: 500 listů.",
            ]},
            {"titulo": "Proč vychází více PDF", "paragrafos": [
                "Ve výchozím nastavení je zvoleno {t:modo_varios}, s nejvýše 300 čísly na soubor. Při 5000 losech a 5 na list vyjde 17 souborů: šestnáct s 300 čísly a poslední s posledními 200, od 4801 do 5000. Číslování pokračuje z jednoho souboru do dalšího a vše se stáhne v ZIPu.",
                "Menší soubory se hodí: jeden dáte každému dobrovolníkovi, znovu vytisknete jen ten, který se zasekl v tiskárně, a každý otevřete bez čekání. Pokud tiskárna chce jeden dokument, zvolte {t:modo_unico}. Maximum na soubor musí být násobkem losů na list; pokud není, web to řekne a navrhne hodnotu.",
                "Co se týče času: v našich měřeních na současném hostingu bylo 5000 čísel připraveno asi za deset sekund. Může to trvat déle, protože server dělá jednu generaci najednou a někdo může být před vámi.",
            ]},
            {"titulo": "Řady pro více prodejců", "paragrafos": [
                "V {t:web_prefixos} napište například A-, B-, C-. Každá řada opakuje rozsah a má vlastní PDF: A-0001, B-0001, C-0001. Pozor na počty: tři řady od 1 do 1000 jsou 3000 losů. Předpona přijímá písmena, mezeru, tečku, pomlčku a lomítko, až 6 znaků, bez číslic.",
                "Pokud chcete jedno souvislé číslování, nepoužívejte předponu a rozdělte rozsahy: 1 až 100 jedné osobě, 101 až 200 další. Losování pak bude snazší.",
            ]},
            {"titulo": "Řezat bez zamíchání", "paragrafos": [
                "Zapněte {t:web_marcas}, pokud je návrh jeden los: generátor losy od sebe oddělí a na okrajích nakreslí krátké čárky pro gilotinu. Potřebuje okraj alespoň 3 mm.",
                "Čísla jdou v pořadí čtení každého listu: první má 0001 až 0005, druhý 0006 až 0010. Pokud rozřežete celý svazek najednou, každá hromádka bude mít čísla po pěti. Pro souvislé bloky řežte po jednom listu, nebo počítejte s časem na uspořádání hromádek.",
            ]},
            {"titulo": "Zkušební list ušetří ries", "paragrafos": [
                "Před tiskem stovek listů vytiskněte první a poslední. Změřte los, vystřihněte jej, přečtěte číslo na útržku i na hlavní části a ověřte, že tiskárna u okraje nic neuřízla. Potvrďte také, že poslední soubor končí na čísle, které jste zadali.",
                "Uschovejte ZIP až do losování. Pokud se svazek namočí nebo ztratí, vytisknete znovu jen soubor s tímto rozsahem, bez generování všeho znovu a bez vzniku opakovaných čísel.",
            ]},
            {"titulo": "Kontrola a tiskárna", "paragrafos": [
                "Stáhněte seznam přes {t:web_exportar_csv} a {t:web_folha_controlo}, který má 36 losů na stránku. Při řadách a přeskočených číslech oba vycházejí ze stejné zakázky.",
                "Pokud je to pro tiskárnu, tlačítko {t:web_ficha_descarregar} vytvoří shrnutí zakázky k vyplnění a odeslání spolu s PDF. Číslování je už v něm zahrnuto: napište jim, ať znovu nečíslují. Požádejte o zkušební tisk a ověřte, že tisknou na 100 %.",
                "Pokud generujete mnoho sad z vlastního programu, můžete použít {api:veřejné API}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Tombola s logem a barvami vašeho klubu",
        "resumo": "Umístěte logo na každý los, změňte barvu čísel a rozlište řady barvou. Funguje se šablonami z Canvy, galerie i editoru.",
        "seccoes": [
            {"titulo": "Proč to stojí za to", "paragrafos": [
                "V malém městě může ve stejném týdnu kolovat tři tomboly. Los s odznakem klubu a domácími barvami se pozná dřív, než si kdokoli přečte číslo, a kupující mu víc věří.",
                "Kvůli tomu nemusíte přepracovávat návrh. Generátor položí barvu a logo na vaši hotovou šablonu, aniž by hnul s polohou čísel. Šablona může pocházet z Canvy, z galerie nebo z {editor:editoru}.",
            ]},
            {"titulo": "Barva čísel", "paragrafos": [
                "V kroku s čísly je pole {t:web_cor_numeros}. Zvolte barvu a všechna čísla se vytisknou v ní místo původní. Funguje s každým návrhem, i s hotovými listy.",
                "Zvolte tmavý odstín. Žlutá nebo světle oranžová na bílém se špatně čte, zvlášť večer na akci. Pokud je barva klubu světlá, použijte ji v návrhu a čísla nechte tmavá.",
            ]},
            {"titulo": "Logo", "paragrafos": [
                "Pole {t:web_logotipo} se objeví, pokud je návrh jeden los opakovaný na listu. To platí pro návrhy z galerie, z editoru a pro mnohé soubory z Canvy. Přijímá PNG nebo JPG do 2 MB; PNG zachovává průhlednost, takže odznak bez pozadí vypadá lépe.",
                "V {t:web_logo_posicao} volba {t:web_precario_auto} hledá místo, kde odznak nezakryje číslo; můžete také zvolit roh. Velikost nastavíte v {t:web_logo_tamanho}, mezi 10 % a 40 % výšky losu. Logo je na každém losu, ne jen na prvním.",
                "Pokud má vaše PDF už více losů na stránce, pole se neobjeví. V tom případě umístěte znak do návrhu před exportem, nebo exportujte jeden los a nechte generátor sestavit list.",
            ]},
            {"titulo": "Barvy podle řad", "paragrafos": [
                "Pokud prodáváte různé bloky, napište předpony do {t:web_prefixos}, například A-, B-, a zapněte {t:web_cor_serie}. Každá řada dostane svou barvu v předponě i v číslicích. V tom případě barva řady přebíjí barvu čísel.",
                "Je to užitečné k rozlišení losů pro dospělé a děti, dvou oddílů klubu nebo dvou losování téhož dne. Kdo stojí u stánku, hned vidí, ze které řady je útržek v jeho ruce.",
            ]},
            {"titulo": "Zkontrolujte před tiskem", "paragrafos": [
                "Po každé změně stiskněte {t:previa}. Ověřte, že odznak nezakrývá číslo, cenu ani datum. Pokud něco zakryje číslo, web upozorní; přesuňte ho do jiného rohu nebo zmenšete. Malý obrázek natažený na celý los se na papíře rozmazává, proto použijte originální soubor, ne snímek z sociální sítě.",
                "Pokud budete tisknout černobíle, představte si výsledek: dvě různé barvy mohou dát stejnou šedou. V takovém případě se při rozlišování řad spolehněte na předponu, ne na barvu.",
            ]},
            {"titulo": "Tři příklady", "paragrafos": [
                "Fotbalový klub v modrých dresech vybere světlý návrh z galerie, tmavě modrá čísla a odznak v pravém horním rohu. Je to 800 losů, 160 listů po 5 na list, všechny se stejným vzhledem.",
                "Škola prodává losy na slavnost a na zájezd maturantů. Používá stejný návrh, předpony F- a P-, barvu pro každou řadu a logo rodičovského spolku. U stánku si nikdo nepomýlí bloky a peníze každé části se počítají zvlášť.",
                "Farnost už má návrh vytvořený v Canvě s kostelním vitrážovým oknem. Nechce na návrhu nic měnit: vybere jen tmavě červenou pro čísla, stejnou jako v nadpisu, a vygeneruje.",
            ]},
            {"titulo": "Co se uchovává", "paragrafos": [
                "Logo slouží ke generování a řídí se stejnými pravidly jako ostatní soubory relace: zmizí ze serveru po {t:limpar} nebo po {min} minutách bez aktivity. Zkopírovaný odkaz nese zvolenou barvu, ale nikdy logo.",
                "Je tu ještě volitelné pole {t:web_assinatura}, ve výchozím nastavení vypnuté. Pokud chcete los jen s názvem klubu, nechte ho vypnuté.",
                "Chcete-li oznámit tombolu stejným obrázkem, vytvořte {cartaz:plakát} a použijte tam i odznak, aby ho lidé hned poznali. Pak {criar:vygenerujte losy}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Jaká cena losu? Nejdřív spočítejte",
        "resumo": "Spočítejte tržbu, zisk a počet losů potřebných k pokrytí nákladů před tiskem, s příklady a rezervou pro losy, které se neprodají.",
        "seccoes": [
            {"titulo": "Otázka, kterou lidé přeskočí", "paragrafos": [
                "Vybere se cena, řekne se „prodáváme po 50 Kč“ a losy se vytisknou. Teprve na konci se ukáže, že bylo třeba prodat téměř všechno, aby se zaplatila cena. {calculadora:Kalkulačka} odpoví předem: kolik losů musíte prodat, abyste nepřišli o peníze, a kolik zbude, když to půjde dobře.",
                "Vše se počítá ve vašem prohlížeči. Žádná z těchto hodnot se neposílá na server a měnu si můžete vybrat.",
            ]},
            {"titulo": "Co vyplnit", "paragrafos": ["Jsou to pět polí:"], "lista": [
                "{t:web_calc_custo_premios}: kolik zaplatíte za ceny. Věcné dary se počítají jako nula.",
                "{t:web_calc_outros_custos}: tisk, papír, povolení, pronájem stánku.",
                "{t:web_calc_preco_bilhete}: cena, kterou máte na mysli.",
                "{t:web_calc_n_bilhetes}: kolik losů dáte do prodeje.",
                "{t:web_calc_percentagem}: jaký podíl očekáváte, že prodáte.",
            ]},
            {"titulo": "Příklad s výpočty", "paragrafos": [
                "Spolek utratí 6250 Kč za ceny a 1250 Kč za tisk a povolení. Plánuje 500 losů po 50 Kč. Náklady jsou 7500 Kč. Prodá-li vše, tržba bude 25 000 Kč a zisk 17 500 Kč. Na pokrytí nákladů stačí 150 losů.",
                "Teď opatrná verze. Při prodeji 70 % je to 350 losů, tržba 17 500 Kč a zisk 10 000 Kč. Tuto částku použijte, když něco slibujete, například novou výstroj nebo výlet. Vše nad to je bonus.",
            ]},
            {"titulo": "Když účty nevycházejí", "paragrafos": [
                "Jiný případ: ceny za 15 000 Kč, 1250 Kč ostatních nákladů a 500 losů po 25 Kč. Prodá-li vše, přijde 12 500 Kč, ale výdaje jsou 16 250 Kč. Kalkulačka upozorní, že je to ztráta, místo aby nechala záporné číslo proklouznout. Na pokrytí nákladů by bylo třeba 650 losů, víc, než existuje.",
                "Jsou tři možnosti: zvýšit cenu na 50 Kč (stačí 325 losů), snížit náklady na ceny, nebo požádat místní obchodníky, aby je věnovali. Zkuste každou; výsledky se mění, jak píšete.",
            ]},
            {"titulo": "Volba ceny", "paragrafos": [
                "Správná cena je ta, kterou lidé na daném místě zaplatí bez přemýšlení. Dvacet pět korun se prodává rychle, ale žádá hodně lidí. Za sto dvacet pět korun už musí být výhra, která za to stojí. Myslete i na drobné: zaokrouhlené ceny ušetří zmatky u stánku.",
                "U počtu losů počítejte prodejce a čas. Deset lidí, kteří prodají po 40 losech, je 400, ne 2000. Tisknout víc stojí papír a přidává víc čísel bez majitele v losování.",
            ]},
            {"titulo": "Náklady, na které se zapomíná", "paragrafos": [
                "Účty skoro vždy chybují směrem dolů. Kromě cen myslete na papír a inkoust nebo fakturu tiskárny, na povolení, pokud je vyžadováno, a na poplatky za platby, které používáte. Vše to sečtěte do {t:web_calc_outros_custos}.",
                "Věcný dar nestojí peníze, ale domluvte, kdo ho předá a do kdy. Pokud dar nepřijde, musí ho spolek koupit, proto udělejte druhý výpočet s touto částkou.",
                "Porovnejte scénáře dřív, než se rozhodnete. Při nákladech 7500 Kč z příkladu 500 losů po 25 Kč prodaných z 70 % zanechá 1250 Kč. Při 50 Kč se stejným podílem zanechá 10 000 Kč. Pokud myslíte, že se při 50 Kč prodá jen polovina, zbude 5000 Kč, tedy čtyřikrát víc než u 25 Kč.",
            ]},
            {"titulo": "Po prodeji: zkontrolujte peníze", "paragrafos": [
                "Na téže stránce sekce {t:web_reconciliar_titulo} porovná peníze odevzdané s očekávanými. Napište cenu, kolik losů prodal daný člověk a kolik odevzdal. Pokud prodal 40 po 50 Kč, očekáváte 2000 Kč; pokud odevzdal 1900 Kč, chybí 100 Kč.",
                "Dělat to prodejce po prodejci, v okamžiku odevzdání, ušetří hledání rozdílu na konci, když už si nikdo nevzpomíná.",
            ]},
            {"titulo": "Od kalkulačky k losům", "paragrafos": [
                "Až budou čísla dávat smysl, tlačítko pro vytvoření losů vás přenese do {criar:generátoru} s hotovým rozsahem. Tam, pokud vyplníte {t:web_preco_cada}, znovu uvidíte, co tombola vynese.",
                "Kalkulačka nezahrnuje daně a nezná pravidla vaší obce. U velké tomboly promluvte s tím, kdo vede účetnictví spolku, a ověřte povolení u místního úřadu.",
                "Hodnoty, které jste použili, si zapište na papír k zápisu nebo k účtům. Příští rok budete vědět, kolik jste utratili, kolik losů šlo do prodeje a kolik se jich skutečně prodalo, a procento přestane být odhadem. Pokud se v prvním roce prodalo 310 z 500, začněte druhý s 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Ověřovací QR kód na každém losu tomboly",
        "resumo": "Co QR kód generátoru potvrdí při načtení, co nepotvrdí, jak ho zapnout a jak předejít sporům u dveří a při losování.",
        "seccoes": [
            {"titulo": "Co to je", "paragrafos": [
                "Generátor může umístit QR kód do rohu každého losu. Každý kód je jiný a podepsaný: spojuje tombolu, řadu a číslo. Kdo ho načte fotoaparátem telefonu, otevře jednoduchou stránku, která ukáže, ke které tombole a číslu patří, a zda je kód platný.",
                "Pokud někdo vymyslí číslo nebo změní obsah kódu, podpis nesedí a stránka hlásí, že je kód neplatný nebo pozměněný. Není třeba žádná aplikace ani speciální vybavení.",
            ]},
            {"titulo": "Co nepotvrzuje", "paragrafos": [
                "Buďte k všem jasní. Stránka neříká, že los byl zaplacen nebo že vyhrál: to zůstává na pořadateli. Los zkopírovaný nebo znovu vyrobený jiným člověkem ukazuje stejný kód, takže QR sám o sobě nerozhodne, kdo má pravdu.",
                "V případě pochyb rozhoduje útržek a prodejní záznam: kdo dostal to číslo, kdy zaplatil a komu. QR pomáhá potvrdit údaje na losu, ale nenahrazuje tento záznam.",
            ]},
            {"titulo": "Jak ho zapnout", "paragrafos": [
                "Na stránce {criar:pro vytvoření tomboly} vyberte návrh a čísla jako obvykle. Pokud je návrh jeden los opakovaný na listu, mezi volbami se objeví políčko {t:web_qr}. Zaškrtněte ho. V {t:web_qr_posicao} volba {t:web_precario_auto} se vyhne číslům; můžete také zvolit roh a změnit {t:web_qr_tamanho}. Vždy kontrolujte náhled, aby kód nic důležitého nezakryl.",
                "Má vlastní limit: až {max_qr} čísel na požadavek s QR kódy, méně než {max_numeros} bez nich. Pokud se políčko neobjeví, buď návrh obsahuje víc losů na stránku, nebo volba není ve službě zapnuta.",
            ]},
            {"titulo": "Identifikátor tomboly", "paragrafos": [
                "Po zapnutí QR se pole {t:web_qr_id} vyplní osmi znaky. Zobrazuje se na stránce, kterou kód otevře, a odliší vaši tombolu od ostatních se stejným názvem: vánočních tombol je spousta.",
                "Uveďte ho na plakátu nebo na sociálních sítích spolku, aby kupující mohli porovnat. Shoda ukazuje jen to, že jde o stejnou tombolu, ne že je los pravý. Uchovejte si ho také pro sebe: pro dotisk téže tomboly musíte použít stejný identifikátor.",
            ]},
            {"titulo": "Vyzkoušejte před tiskem vše", "paragrafos": [
                "Vytiskněte list na 100 % a přečtěte dva nebo tři kódy různými telefony. Pokud se špatně čtou, zvětšete QR nebo ho přesuňte na světlé místo. Lesklý papír a slabé světlo čtení ztěžují.",
                "Ověřte, že číslo na stránce je stejné jako vytištěné na losu. Je to minutová zkouška, která odhalí třeba starý list smíchaný s novými.",
            ]},
            {"titulo": "Jak to používat v den akce", "paragrafos": [
                "U rušných dveří čtěte kódy jen u losů, které vyvolávají otázku, ne u všech. Porovnejte tři věci: název tomboly, identifikátor a číslo. Potom vyhledejte číslo na svém kontrolním listu.",
                "Při předávání ceny požádejte o los, zkontrolujte odpovídající útržek a teprve potom QR kód. Samotné losování řeší {sorteio:stránka losování}. Pokud se objeví dva losy se stejným číslem, rozhoduje prodejní záznam, ne ten, kdo první ukáže kód.",
            ]},
            {"titulo": "Dotisk bez zmatků", "paragrafos": [
                "Někdy chybí blok nebo tiskárna poškodí list. Vygenerujte znovu jen chybějící rozsah se stejným názvem souborů, předponami a identifikátorem. Stránka za kódem pak říká totéž co losy, které už byly rozdány.",
                "Poškozené listy zničte. Dva stejné losy v oběhu jsou přesně ta hádka, které jste se chtěli vyhnout, s QR kódem nebo bez něj.",
            ]},
            {"titulo": "Opravdu QR potřebujete?", "paragrafos": [
                "U třídní tomboly se 100 losy prodanými spolužákům a rodině stačí útržek. QR kód má smysl, když losy procházejí mnoha rukama, prodávají se cizím lidem nebo mají cennou výhru, a když je u dveří někdo kontroluje.",
                "Pokud ho používáte, vysvětlete prodejcům, co dělá a co nedělá. Stačí jedna věta: potvrzuje údaje losu, ne platbu. Tak nikdo kupujícímu nic víc neslibuje.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Losování tomboly, které může ověřit každý",
        "resumo": "Jak losovat čísla tomboly opakovatelným způsobem: veřejný kód z drand, neprodaná čísla, více cen a odkaz pro ověření výsledku.",
        "seccoes": [
            {"titulo": "Proč vznikají pochybnosti", "paragrafos": [
                "Někdo vytáhne lístek z pytlíku, vyhraje synovec pokladníka a někteří tomu nevěří. I když bylo všechno poctivé, ti, kdo tam nebyli, nemají jak to vědět. Řešením není žádat o důvěru, ale losování, které lze zopakovat.",
                "Stránka {sorteio:losování} funguje právě takto. Výsledek závisí jen na čtyřech věcech: rozsahu čísel, vynechaných číslech, počtu losovaných a veřejném kódu losování. Se stejnými vstupy vždy vyjdou stejná čísla, v jakémkoli telefonu. Výpočet probíhá v prohlížeči.",
            ]},
            {"titulo": "Veřejný kód losování", "paragrafos": [
                "Kdo by si kód volil libovolně, mohl by zkoušet několik, dokud by nevyšel ten, který chce. Proto se kód má znát až po uzavření prodeje a nikdo ho nesmí ovládat.",
                "Doporučujeme drand, veřejný zdroj náhodných čísel, který v pravidelných intervalech zveřejňuje novou hodnotu. Tlačítko {t:web_sorteio_drand} vloží něco, co začíná na „drand:“, s číslem kola a jeho hodnotou. Použití tlačítka spojí váš prohlížeč s externí službou, která obdrží vaši IP adresu.",
                "Důležité je oznámit to předem: „losování proběhne v sobotu v 21:00, po uzavření prodeje, s kódem z drand“. Pokud kód zadáváte ručně, musí jít o něco, co nikdo neovládá.",
            ]},
            {"titulo": "Krok za krokem", "paragrafos": ["V příkladu se prodala čísla od 1 do 500, kromě několika, a jsou tři ceny."], "lista": [
                "Napište 1 do {t:de} a 500 do {t:ate}.",
                "Do {t:web_sorteio_quantos} napište 3.",
                "Do {t:web_saltar} napište ta, která se neprodala, například 13, 100-110.",
                "Ukažte účastníkům tento seznam ještě před získáním kódu.",
                "V oznámený čas stiskněte {t:web_sorteio_drand}.",
                "Stiskněte {t:web_sorteio_sortear} a čtěte čísla v pořadí, v jakém vypadávají.",
            ]},
            {"titulo": "Jedna cena najednou", "paragrafos": [
                "Pokud chcete vytvořit napětí a losovat každou cenu v jiný okamžik, zapněte {t:web_sorteio_premios}. Každá cena pak dostane svůj kód a ověřuje se zvlášť. Tlačítko {t:web_sorteio_ler_voz} přečte číslo nahlas, což pomůže v hlučné místnosti.",
                "Pokud tombola má řady, jako A- a B-, domluvte předem, zda má každá vlastní losování. Stránka losuje čísla, ne písmena.",
            ]},
            {"titulo": "Příklad oznámení", "paragrafos": [
                "Na plakát a na sociální sítě dejte větu v tomto duchu: „Prodej končí v sobotu ve 20:00. Losování v 21:00 v klubovně, s kódem drand získaným v tu chvíli. Nevyprodaná čísla se vynechají a seznam bude předem vyvěšen.“ Vše je dohodnuto dřív, než je znám vítěz, a to výsledku dodává váhu.",
            ]},
            {"titulo": "Co toto losování nedělá", "paragrafos": [
                "Stránka, která losuje čísla, tombole nedává právní platnost a nenahrazuje povolení. Kde je povolení nutné, může úřad, který ho vydává, požadovat jinou metodu losování nebo přítomnost svědků. Metodu s ním domluvte před prodejem.",
                "Také neví, kdo co koupil. Čísla vstupují, čísla vystupují. Seznam těch, kdo zaplatili, zůstává vaším: na kontrolním listu nebo v CSV. Před předáním ceny porovnejte útržek s číslem.",
            ]},
            {"titulo": "Sdílení a ověření", "paragrafos": [
                "Po losování zkopírujte nebo sdílejte odkaz tlačítkem {t:web_sorteio_partilhar}. Kdo ho otevře, uvidí stejná data a stejný výsledek, i když nebyl v sále. Zveřejněte také rozsah, seznam vynechaných čísel a kód.",
                "Kdo chce jít dál, může na drand ověřit hodnotu daného kola a zopakovat výpočet metodou popsanou přímo na stránce, bez závislosti na tomto webu.",
                "Pro slavnostní chvíli si můžete stáhnout {t:web_cartao_titulo} s cenou a vylosovaným číslem, k ukázání na pódiu.",
            ]},
            {"titulo": "Co říct v sále", "paragrafos": [
                "Vysvětlete losování ve třech větách, než stisknete tlačítko: tato čísla se prodala, kód pochází ze zdroje, který žádný organizátor neovládá, a každý může losování doma zopakovat pomocí odkazu. Pak promítněte obrazovku nebo ukažte telefon lidem vedle.",
                "Neopakujte losování proto, že vítěz není přítomen. Platí to, co vypadlo. Do pravidel, ještě před prodejem, zapište, co se stane s nevyzvednutou cenou a dokdy si ji lze vyzvednout. Ještě nemáte losy? {criar:Vytvořte je zde}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Generátor losů bez účtu: co se uchovává",
        "resumo": "Žádná registrace ani heslo. Zjistěte, co se stane se šablonou, PDF a tím, co zůstává v prohlížeči, a jak vše na konci smazat.",
        "seccoes": [
            {"titulo": "Bez registrace", "paragrafos": [
                "Na vytváření losů by nemělo být nutné zadávat e-mail. Generátor nemá účty ani hesla: otevřete stránku, nahrajete soubory, vyberete čísla a stáhnete. Škola, spolek i tiskárna ho používají stejně.",
                "Bez účtu platí důsledek, který stojí za to znát: na webu není žádný váš archiv. PDF, které jste stáhli, je vaše kopie. Uschovejte ho.",
            ]},
            {"titulo": "Co se stane s vašimi soubory", "paragrafos": [
                "Šablona a číslice jdou do dočasné relace na serveru, protože tam se vytvářejí PDF. Po {min} minutách bez aktivity se smažou, nebo hned, jakmile stisknete {t:limpar}. Web upozorní, když se relace blíží konci, a umožní pokračovat.",
                "Pokud omylem zavřete stránku a krátce nato se vrátíte ve stejném prohlížeči, relace může být obnovena. Po uplynutí lhůty nahrajte soubory znovu.",
            ]},
            {"titulo": "Vymazat vše", "paragrafos": [
                "Tlačítko {t:limpar} smaže šablonu, číslice a vygenerované soubory a vrátí pole do původního stavu. Smaže také kopii číslic uloženou v prohlížeči. Použijte ho na sdíleném počítači, například na obecním úřadě, v knihovně nebo ve škole.",
                "Nejdřív si stáhněte PDF. Po vymazání je nelze obnovit.",
            ]},
            {"titulo": "Co zůstává ve vašem prohlížeči", "paragrafos": [
                "Aby se práce neopakovala, prohlížeč si pamatuje jazyk, motiv, poslední hodnoty formuláře a může uchovat soubor s číslicemi. Nic z toho nejde na účet.",
                "Pokud stisknete {t:web_guardados_guardar}, šablona, číslice a volby se uloží pod názvem do sekce {t:web_guardados_titulo}, jen v tomto prohlížeči. Chcete-li je přenést do jiného zařízení, můžete si vyžádat kód: přenese se jen název a volby, nikdy soubory, a kód platí 90 dní.",
                "Dva typy odkazů také něco uchovávají. {t:web_copiar_ligacao} vloží čísla a volby do samotné adresy. Sdílení návrhu z {editor:editoru}, pokud je k dispozici, jej uchovává 90 dní bez obrázků.",
            ]},
            {"titulo": "Co web počítá", "paragrafos": [
                "Aby se zjistilo, zda je služba využívána, počítají se: návštěvy, generování, stažení, jazyk, motiv, typ obrazovky a kód země. Zásady říkají, že IP adresy, názvy souborů ani jejich obsah se neukládají. IP adresa se na chvíli používá v paměti, aby se omezovaly požadavky a bránilo zneužití, a poskytovatel hostingu ji může zapsat do svých technických logů.",
                "Rozhodující je {privacidade:zásady ochrany osobních údajů}. Přečtěte si je, zvlášť pokud zastupujete školu nebo instituci s vlastními pravidly pro data.",
                "V článcích blogu pochází obrázek videa z tohoto webu. Přehrávač YouTube se otevře až po kliknutí a od té chvíle váš prohlížeč komunikuje s YouTube.",
            ]},
            {"titulo": "Práce ve více lidech", "paragrafos": [
                "Bez účtů se sdílí přes soubory. Kdo připravuje tombolu, pošle PDF tomu, kdo tiskne, a seznam CSV tomu, kdo zapisuje prodeje. Aby práci zopakoval někdo jiný, přiložte šablonu, soubor s číslicemi a zkopírovaný odkaz, který nese čísla a volby.",
                "Každá karta prohlížeče má vlastní relaci, takže můžete připravit dvě různé tomboly vedle sebe, aniž jedna nahradí druhou.",
            ]},
            {"titulo": "Limity", "paragrafos": [
                "Zdarma a bez účtu neznamená bez omezení. Každý soubor může mít až {upload_mb} MB, každý požadavek až {max_numeros} čísel, existuje limit požadavků za minutu a server zvládá jednu generaci najednou. Pro běžnou tombolu to téměř nepoznáte.",
                "Pokud vás trápí údaje kupujících, všimněte si, že generátor je nežádá. Seznam jmen a kontaktů je váš: zůstává v CSV nebo na papíře. Opatrujte jej, sbírejte jen to, co potřebujete, a jakmile není potřeba, zničte jej.",
                "Až budete připraveni, {criar:začněte tady}. Pokud máte otázky, jsou tu {faq:časté dotazy}.",
            ]},
            {"titulo": "Rutina pro společný počítač", "paragrafos": [
                "V kanceláři spolku slouží jeden počítač více lidem. Krátká rutina zabrání tomu, aby se práce jednoho objevila u dalšího:",
            ], "lista": [
                "Vygenerujte PDF a stáhněte ZIP.",
                "Zkopírujte soubory na flash disk nebo je pošlete tomu, kdo bude tisknout.",
                "Stiskněte {t:limpar}.",
                "Smažte ZIP ze složky stažených souborů, protože patří počítači, ne webu.",
            ]},
        ],
    },
}
