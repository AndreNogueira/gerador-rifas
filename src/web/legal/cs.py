"""Podmínky, soukromí a kontakt česky: překlad `pt.py` (stejné stránky, oddíly, odstavce a {zástupné značky}). Bez kontroly rodilými mluvčími; platí portugalská verze."""
FRASES = {
    "responsavel_com": "Službu provozuje {nome}.",
    "responsavel_sem": "Službu provozuje její autor, osoba, která ji nabízí online.",
    "contacto_com": "Můžete nás kontaktovat na {email}.",
    "contacto_sem": "Zatím není k dispozici veřejný kontakt.",
    "contacto_pagina_com": "S dotazy, chybami nebo návrhy pište na {email}. Zastupujete spolek, obecní úřad nebo tiskárnu? Napište nám také.",
    "contacto_pagina_sem": "Zatím není k dispozici veřejný kontakt. Na webu můžete zanechat komentář; komentáře jsou veřejné, takže do nich nepište kontaktní údaje.",
    "atualizado": "1. ledna 2027",
}

AVISO = ("Předběžná verze, kterou je třeba zkontrolovat s právní pomocí. Pokud se zde něco liší od toho, co služba dělá, požádejte nás o opravu. "
         "Jde o překlad bez kontroly rodilými mluvčími: při rozdílech platí portugalská verze.")

TEXTOS = {
    "termos": {
        "titulo": "Podmínky použití",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Co tato služba je",
             "paragrafos": ["Generátor losů vytváří očíslované losy a další materiály pro slavnosti a sbírky, například ceníky, poukázky, štítky, plakáty a kalendáře. Má také stránku pro losování čísel. Neprodává losy, nepřijímá peníze z tomboly a neukládá seznamy účastníků. Losování samo o sobě nemá právní platnost.",
                            "{responsavel}"]},
            {"titulo": "Za tombolu odpovídá ten, kdo ji pořádá",
             "paragrafos": ["Tomboly, loterie a losování podléhají zákonným pravidlům (například povolením obce a pravidlům pro spolky), která se liší podle případu. "
                            "Pořadatel tomboly odpovídá sám za dodržování zákona, za výběr peněz a za předání cen. Tato služba neposkytuje právní poradenství."]},
            {"titulo": "Povolené použití",
             "paragrafos": ["Služba je zdarma a pro rozumné použití. Nesmí se používat k výrobě losů pro podvody ani k přetěžování serveru: platí limity velikosti souborů, "
                            "čísel na zakázku ({max_numeros}) a zakázek za minutu, a vždy jen jedno generování."]},
            {"titulo": "Vaše soubory",
             "paragrafos": ["Šablona a číslice slouží jen k vytvoření vašich losů a ze serveru se mažou po {validade} minutách bez aktivity nebo po stisknutí „Vymazat vše“. "
                            "Nepoužíváme je k ničemu jinému. Zůstávají vaše: stačí mít právo používat to, co nahrajete (obrázky, písma, loga)."]},
            {"titulo": "Bez záruk",
             "paragrafos": ["Služba je poskytována „tak, jak je“, bez záruky, že bude vždy dostupná nebo bez chyb. Soubory PDF vždy před tiskem zkontrolujte (služba ověřuje "
                            "vytvořená čísla, ale poslední kontrola je na vás). V rozsahu povoleném zákonem neodpovídáme za ztráty spojené s používáním služby."]},
            {"titulo": "Změny",
             "paragrafos": ["Tyto podmínky se mohou měnit; datum poslední aktualizace je {atualizado}. Pokud se služba někdy stane placenou, bude to jasně řečeno před zpoplatněním."]},
            {"titulo": "Kontakt", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Zásady ochrany soukromí",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Shrnutí",
             "paragrafos": ["Nejsou zde účty, reklamy ani sledovací nástroje třetích stran. Vaše soubory se ze serveru mažou do {validade} minut. "
                            "Statistiky používání jsou jen souhrnná čísla."]},
            {"titulo": "Jaké údaje zpracováváme",
             "paragrafos": ["Soubory, které nahrajete (šablona a číslice), se zpracovávají jen k vytvoření losů, leží v dočasné složce na serveru a mažou se po {validade} minutách "
                            "bez aktivity nebo po stisknutí „Vymazat vše“."
                            " Texty, které píšete na losy, například ten na zadní stranu, slouží jen k vytvoření PDF a mažou se spolu s nimi; nejsou součástí statistik ani záznamů a text na zadní stranu není ani v kódu pro jiné zařízení."
                            " Pokud dáte na každý los jiný text (například jména hostů), vybraný sloupec se posílá na server jen kvůli vytvoření náhledu a PDF. Zpracovává se v paměti a po odeslání odpovědi se neuchovává: ani na disku, ani v záznamech, statistikách či chybových hlášeních.",
                            "Abychom věděli, jak se služba používá, zaznamenáváme počty: kolik návštěv, generování a stažení, zvolený jazyk a motiv a typ obrazovky. "
                            "Zaznamenáváme také zemi návštěvy (jen kód, například «PT»), kterou síť hostingu odvodí z IP adresy; samotnou IP adresu neukládáme. Nikdy nezaznamenáváme IP adresy, názvy souborů, obsah souborů ani úplnou identifikaci prohlížeče.",
                            "IP adresa se používá jen v paměti, na okamžik, k omezení počtu zakázek za minutu a my ji neukládáme. Poskytovatel hostingu "
                            "(Render, ve Frankfurtu, v Evropské unii) může IP adresy zaznamenávat ve svých technických protokolech.",
                            "U jmenovek, diplomů a cedulek se seznam jmen a texty posílají na server jen kvůli vytvoření PDF a neukládají se. Do statistik se zapisuje jen zvolený vzor a přibližný počet jmen (v rozmezích)."]},
            {"titulo": "Ve vašem prohlížeči",
             "paragrafos": ["Ve vašem prohlížeči (místní úložiště) ukládáme vaše předvolby: jazyk, motiv, světlý nebo tmavý režim a poslední hodnoty formuláře. "
                            "Abyste nemuseli práci opakovat z roku na rok, může ve vašem prohlížeči zůstat i soubor s číslicemi (nikdy na našem serveru); „Vymazat vše“ ho smaže. "
                            "Nepoužíváme reklamní ani sledovací cookies.",
                            "Losování provedená na stránce losování (datum, název, vylosovaná čísla a odkaz) se ukládají do seznamu ve vašem prohlížeči, jen v tomto zařízení a bez jmen kupujících; na téže stránce můžete smazat jednotlivá i všechna.",
                            "Videa na blogu jsou na YouTube, který patří Googlu. Přehrávač se otevře až po kliknutí na video; od té chvíle YouTube dostane vaši IP adresu a uplatní vlastní pravidla ochrany osobních údajů."]},
            {"titulo": '„Moje uložené“',
             "paragrafos": ['Tlačítko „Uložit pro příště“ uloží šablonu, číslice a nastavení, pod zvoleným názvem, jen ve vašem vlastním prohlížeči; nikdy se nedostanou na náš server a kdykoli je můžete v témže okně smazat.',
                            'Pokud požádáte o kód pro použití stejného uloženého nastavení na jiném zařízení, na serveru zůstanou jen tato nastavení a název, který jste jim dali (nikdy soubory), a to po 90 dní; po uplynutí této doby kód sám přestane fungovat.']},
            {"titulo": "Právní základ a uchovávání",
             "paragrafos": ["Tyto údaje zpracováváme na základě oprávněného zájmu poskytovat službu a udržovat ji bezpečnou (GDPR, čl. 6 odst. 1 písm. f). Soubory vydrží minuty; "
                            "souhrnné počty nikoho neidentifikují."]},
            {"titulo": "Tabule čísel",
             "paragrafos": ["Na stránce „Tabule čísel“ se obsazená čísla, jména, která napíšete, a název tomboly ukládají jen do vašeho prohlížeče (místní úložiště), dokud nestisknete „Smazat vše“ nebo nevymažete data tohoto webu; některé prohlížeče je po čase bez návštěvy smažou samy. Na náš server je neposíláme a do statistik nevstupují.",
                            "Jména opustí stránku jen tehdy, když si je odnesete: v souboru nebo seznamu, který si uložíte, nebo na obrázku, pokud je zvolíte zobrazit. Do losování jdou jen čísla. Jsou to údaje jiných lidí: je na pořadateli tomboly, aby je uchovával jen po nezbytnou dobu a ukazoval jen těm, kdo je mají vidět."]},
            {"titulo": "Bingo karty",
             "paragrafos": ["Na stránce „Bingo karty“ se slova a název akce posílají na server jen kvůli vytvoření PDF a neukládají se tam. Do počtů vstupuje pouze druh binga a přibližný počet karet (rozmezí). Vaše volby, slova a to, co už bylo vylosováno, zůstávají ve vašem prohlížeči (místní úložiště), aby se hra neztratila, dokud nestisknete „Začít znovu“ nebo nesmažete data tohoto webu."]},
            {"titulo": "Seznamy na akci",
             "paragrafos": ["U seznamů na akci (prezence, úkoly a kdo co přinese) se to, co napíšete, posílá na server jen kvůli vytvoření PDF a neukládá se. Do statistik se počítá jen zvolený seznam a zda byl prázdný."]},
            {"titulo": "Zasedací pořádek",
             "paragrafos": ["Na stránce „Zasedací pořádek“ se vložená jména, název večeře a stoly ukládají jen ve vašem prohlížeči (místní úložiště), dokud nestisknete „Smazat vše“ nebo nesmažete data tohoto webu. Na náš server je neposíláme a nevstupují do statistik. Jména prohlížeč opustí, jen když je vytisknete. Jsou to údaje jiných lidí: uchovávejte je jen po nezbytnou dobu."]},
            {"titulo": "Vaše práva",
             "paragrafos": ["Máte právo na přístup, opravu, výmaz a vznesení námitky a právo podat stížnost u svého úřadu pro ochranu údajů (v Portugalsku CNPD, cnpd.pt). "
                            "Protože neukládáme údaje, které by vás identifikovaly, je prakticky málo, k čemu přistupovat nebo co mazat; máte-li otázky, napište nám."]},
            {"titulo": "Kdo odpovídá", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Aktualizace", "paragrafos": ["Poslední aktualizace: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Kontakt",
        "aviso": "",
        "seccoes": [
            {"titulo": "Napište nám",
             "paragrafos": ["{contacto_pagina}",
                            "Pokud najdete chybu, napište, co jste udělali a co jste čekali; šablonu s osobními údaji neposílejte."]},
        ],
    },
}
