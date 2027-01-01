"""Termeni, confidențialitate și contact în română: traducere a `pt.py` (aceleași pagini, secțiuni, paragrafe și {marcatori}). Fără revizuire nativă; prevalează portugheza."""
FRASES = {
    "responsavel_com": "Serviciul este administrat de {nome}.",
    "responsavel_sem": "Serviciul este administrat de autorul său, persoana care îl pune la dispoziție online.",
    "contacto_com": "Ne puteți contacta la {email}.",
    "contacto_sem": "Momentan nu există un contact public.",
    "contacto_pagina_com": "Pentru întrebări, erori sau sugestii, scrieți la {email}. Reprezentați o asociație, o primărie sau o tipografie? Scrieți-ne și dumneavoastră.",
    "contacto_pagina_sem": "Momentan nu există un contact public. Puteți lăsa un comentariu pe site; comentariile sunt publice, așa că nu scrieți acolo date de contact.",
    "atualizado": "1 ianuarie 2027",
}

AVISO = ("Versiune provizorie, de revizuit cu sprijin juridic. Dacă ceva de aici diferă de ceea ce face serviciul, cereți-ne să corectăm. "
         "Este o traducere fără revizuire nativă: în caz de diferențe prevalează versiunea portugheză.")

TEXTOS = {
    "termos": {
        "titulo": "Termeni de utilizare",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Ce este acest serviciu",
             "paragrafos": ["Generatorul de bilete creează bilete numerotate și alte materiale pentru serbări și strângeri de fonduri, precum liste de prețuri, bonuri, etichete, afișe și calendare. Are și o pagină pentru extragerea de numere. Nu vinde bilete, nu primește banii tombolei și nu păstrează liste de participanți. Extragerea nu are, în sine, valoare legală.",
                            "{responsavel}"]},
            {"titulo": "Cine organizează tombola răspunde de ea",
             "paragrafos": ["Tombolele, loteriile și extragerile sunt supuse unor reguli legale (de exemplu, autorizații ale primăriei și reguli pentru asociații) care diferă de la caz la caz. "
                            "Cine organizează tombola este singurul răspunzător pentru respectarea legii, pentru încasare și pentru predarea premiilor. Acest serviciu nu oferă consultanță juridică."]},
            {"titulo": "Utilizare permisă",
             "paragrafos": ["Serviciul este gratuit și pentru utilizare rezonabilă. Nu poate fi folosit pentru a produce bilete pentru fraude și nici pentru a supraîncărca serverul: există limite pentru "
                            "mărimea fișierelor, pentru numerele dintr-o cerere ({max_numeros}) și pentru cererile pe minut, și o singură generare o dată."]},
            {"titulo": "Fișierele dvs.",
             "paragrafos": ["Șablonul și cifrele servesc doar la generarea biletelor dvs. și sunt șterse de pe server după {validade} minute fără activitate sau când apăsați „Șterge tot”. "
                            "Nu le folosim pentru altceva. Rămân ale dvs.: trebuie doar să aveți dreptul de a folosi ce încărcați (imagini, fonturi, sigle)."]},
            {"titulo": "Fără garanții",
             "paragrafos": ["Serviciul este oferit „ca atare”, fără garanția că este mereu disponibil sau fără erori. Verificați întotdeauna PDF-urile înainte de tipărire (serviciul verifică "
                            "numerele generate, dar verificarea finală vă aparține). În măsura permisă de lege, nu răspundem pentru pierderi legate de utilizarea serviciului."]},
            {"titulo": "Modificări",
             "paragrafos": ["Acești termeni se pot schimba; data ultimei actualizări este {atualizado}. Dacă într-o zi serviciul va fi plătit, se va spune clar înainte de a taxa."]},
            {"titulo": "Contact", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Politica de confidențialitate",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Rezumat",
             "paragrafos": ["Nu există conturi, nici reclame, nici instrumente de urmărire ale terților. Fișierele dvs. sunt șterse de pe server în {validade} minute. "
                            "Statisticile de utilizare sunt doar numere agregate."]},
            {"titulo": "Ce date prelucrăm",
             "paragrafos": ["Fișierele pe care le încărcați (șablon și cifre) sunt prelucrate doar pentru a genera biletele, stau într-un dosar temporar pe server și sunt șterse după {validade} minute "
                            "fără activitate sau când apăsați „Șterge tot”."
                            " Textele pe care le scrieți pentru bilete, cum ar fi cel de pe verso, servesc numai la crearea PDF-urilor și sunt șterse odată cu ele; nu intră în statistici sau în jurnale, iar cel de pe verso nu este inclus nici în codul pentru alt dispozitiv."
                            " Dacă puneți un text diferit pe fiecare bilet (nume de invitați, de exemplu), coloana aleasă este trimisă la server doar pentru a face previzualizarea și PDF-ul. Este prelucrată în memorie și nu se păstrează după primirea răspunsului: nici pe disc, nici în jurnale, statistici sau mesaje de eroare.",
                            "Pentru a ști cum este folosit serviciul, înregistrăm contorizări: câte vizite, generări și descărcări, limba și tema alese și tipul de ecran. "
                            "Înregistrăm și țara vizitei (doar codul, de exemplu «PT»), pe care rețeaua găzduirii o deduce din adresa IP; adresa IP în sine nu o păstrăm. Nu înregistrăm niciodată adrese IP, nume de fișiere, conținutul fișierelor și nici identificarea completă a browserului.",
                            "Adresa IP este folosită doar în memorie, pentru câteva clipe, ca să limiteze numărul de cereri pe minut, și nu este păstrată de noi. Furnizorul de găzduire "
                            "(Render, la Frankfurt, în Uniunea Europeană) poate înregistra adrese IP în jurnalele sale tehnice.",
                            "La ecusoane, diplome și plăcuțe de masă, lista de nume și textele sunt trimise la server doar pentru a face PDF-ul și nu sunt păstrate. În numărători intră doar modelul ales și câte nume au fost, pe intervale."]},
            {"titulo": "În browserul dvs.",
             "paragrafos": ["Păstrăm în browserul dvs. (stocare locală) preferințele: limba, tema vizuală, modul luminos sau întunecat și ultimele valori ale formularului. "
                            "Ca să nu repetați munca de la un an la altul, și fișierul cu cifre poate rămâne în browserul dvs. (niciodată pe serverul nostru); „Șterge tot” îl elimină. "
                            "Nu folosim cookie-uri publicitare sau de urmărire.",
                            "Tragerile pe care le faceți pe pagina de tragere (data, titlul, numerele trase și linkul) rămân într-o listă în browser, doar pe acest dispozitiv și fără numele cumpărătorilor; le puteți șterge una câte una sau pe toate chiar în pagină.",
                            "Clipurile de pe blog sunt pe YouTube, al Google. Playerul se deschide abia după ce faceți clic pe clip; din acel moment, YouTube primește adresa dumneavoastră IP și aplică propriile reguli de confidențialitate."]},
            {"titulo": '„Salvările mele”',
             "paragrafos": ['Butonul „Salvează pentru data viitoare” salvează șablonul, cifrele și opțiunile, sub numele ales, doar în browserul dvs.; nu ajung niciodată pe serverul nostru și le puteți șterge oricând în aceeași fereastră.',
                            'Dacă cereți un cod pentru a folosi aceeași salvare pe alt dispozitiv, doar opțiunile și numele pe care i l-ați dat (niciodată fișierele) rămân pe server, timp de 90 de zile; după acel termen codul încetează singur să mai funcționeze.']},
            {"titulo": "Temei legal și păstrare",
             "paragrafos": ["Prelucrăm aceste date în baza interesului legitim de a furniza serviciul și de a-l menține sigur (RGPD, articolul 6 alineatul 1 litera f). Fișierele durează minute; "
                            "contorizările agregate nu identifică pe nimeni."]},
            {"titulo": "Tabla numerelor",
             "paragrafos": ["Pe pagina „Tabla numerelor”, numerele ocupate, numele pe care le scrieți și numele tombolei se păstrează doar în browserul dumneavoastră (stocare locală), până când apăsați „Șterge tot” sau ștergeți datele acestui site; unele browsere le șterg singure după un timp fără vizite. Nu le trimitem la serverul nostru și nu intră în statistici.",
                            "Numele ies din pagină doar când le luați cu dumneavoastră: în fișierul sau lista pe care le salvați ori în imagine, dacă alegeți să le afișați. La tragere trec doar numere. Sunt datele altor persoane: cine organizează tombola trebuie să le păstreze doar cât are nevoie și să le arate doar cui trebuie."]},
            {"titulo": "Cartonașe de bingo",
             "paragrafos": ["Pe pagina „Cartonașe de bingo”, cuvintele și numele petrecerii sunt trimise la server doar pentru a face PDF-ul și nu sunt păstrate acolo. În numărători intră doar tipul de bingo și câte cartonașe au fost, pe intervale. Alegerile, cuvintele și ce a ieșit deja rămân în browserul dumneavoastră (stocare locală), ca jocul să nu se piardă, până când apăsați „Reia de la început” sau ștergeți datele acestui site."]},
            {"titulo": "Liste pentru petrecere",
             "paragrafos": ["La listele pentru petrecere (prezență, sarcini și cine ce aduce), ce scrieți este trimis la server doar pentru a face PDF-ul și nu este păstrat. În numărători intră doar lista aleasă și dacă a fost goală."]},
            {"titulo": "Plan de mese",
             "paragrafos": ["Pe pagina „Plan de mese”, numele lipite, numele cinei și mesele sunt salvate doar în browserul dumneavoastră (stocare locală), până apăsați „Șterge tot” sau ștergeți datele acestui site. Nu le trimitem la serverul nostru și nu intră în statistici. Numele ies de acolo doar dacă le tipăriți. Sunt datele altor persoane: păstrați-le doar cât aveți nevoie."]},
            {"titulo": "Drepturile dvs.",
             "paragrafos": ["Aveți dreptul de acces, rectificare, ștergere și opoziție și de a depune o plângere la autoritatea dvs. pentru protecția datelor (în Portugalia, CNPD, cnpd.pt). "
                            "Deoarece nu păstrăm date care să vă identifice, în practică este puțin de consultat sau de șters; dacă aveți întrebări, contactați-ne."]},
            {"titulo": "Cine răspunde", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Actualizare", "paragrafos": ["Ultima actualizare: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Contact",
        "aviso": "",
        "seccoes": [
            {"titulo": "Scrieți-ne",
             "paragrafos": ["{contacto_pagina}",
                            "Dacă găsiți o eroare, spuneți-ne ce ați făcut și ce vă așteptați; nu trimiteți șablonul dacă are date personale."]},
        ],
    },
}
