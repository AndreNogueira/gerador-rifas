ARTIGOS = {
    "passos": {
        "titulo": "Bilete de tombolă numerotate în 4 pași",
        "resumo": "Ghidul complet al generatorului: încărcați modelul, alegeți numerele, generați PDF-ul, urmăriți vânzările și trageți câștigătorul, fără cont.",
        "seccoes": [
            {"titulo": "Înainte de a începe", "paragrafos": [
                "O tombolă presupune trei lucruri: să faci biletele, să știi cine a luat fiecare număr și să tragi câștigătorul fără discuții. Acest articol urmează aceeași ordine, cu un exemplu pe care îl puteți copia: o asociație care vrea 1000 de bilete pentru târgul de vară.",
                "Aveți nevoie de un calculator sau de un telefon cu browser. Nu este nevoie de cont. Regulile diferă de la o țară la alta, așa că verificați cerințele la autoritatea locală înainte de a vinde primul bilet.",
                "Dacă folosiți propriul design, pregătiți două fișiere: modelul biletului în PDF și un al doilea fișier cu cifrele de la 0 la 9, în același font. Dacă nu aveți niciun design, pe site există {desenhos} gata făcute.",
            ]},
            {"titulo": "Pasul 1: modelul biletului", "paragrafos": [
                "Deschideți pagina {criar:pentru a crea tombola}. În Canva sau în alt program, scrieți numărul exemplu 0001 pe talon și pe partea principală a biletului, apoi descărcați PDF-ul. Numărul trebuie să fie text, nu imagine. Se folosește doar prima pagină.",
                "Puteți încărca un singur bilet sau o foaie deja aranjată cu 0001, 0002, 0003 și așa mai departe. Când modelul are un singur bilet, generatorul umple foaia cu cât mai multe copii și afișează câmpurile {t:lay_papel}, {t:lay_margem} și {t:lay_por_folha}. Dacă încap mai mult de 24, vă avertizează că biletele vor fi mici și greu de tăiat.",
                "Fără design, aveți în același pas două variante: galeria de {modelos:modele gata făcute} sau {editor:editorul}. În ambele cazuri, cifrele sunt pregătite și puteți sări peste pasul 2.",
            ]},
            {"titulo": "Pasul 2: fontul numerelor", "paragrafos": [
                "Generatorul scrie numerele cu același font ca designul dumneavoastră, deci trebuie să vadă toate cele zece cifre. Cel mai bine este un PDF cu textul 0123456789, în același font și aceeași grosime, pentru că rezultatul rămâne clar la orice dimensiune. Acceptă și PNG sau JPG, cu cifrele pe un rând și un mic spațiu între ele. Fiecare fișier poate avea până la {upload_mb} MB.",
                "După ce încărcați cele două fișiere, analiza vă spune câte bilete a găsit pe pagină și ce numere exemplu a citit. Dacă nu găsește 0001, reveniți la design și verificați că numărul este text.",
            ]},
            {"titulo": "Pasul 3: numerele", "paragrafos": [
                "Pentru exemplul asociației, scrieți 1 în {t:de} și 1000 în {t:ate}. Câmpul {t:algarismos} stabilește câte cifre are numărul: cu 4, primul bilet va fi 0001. Dacă vreți să vindeți blocuri diferite, scrieți un prefix în {t:web_prefixos}: A- dă A-0001. Cu A-, B- fiecare serie repetă intervalul și are propriile PDF-uri. În {t:web_saltar} puteți scoate numere, de exemplu 13, 100-110.",
                "Dacă veți tăia foile cu ghilotina, activați {t:web_marcas}. Dacă scrieți prețul în {t:web_preco_cada}, site-ul arată cât aduce tombola dacă se vinde tot. Cu 1000 de bilete la 10 lei, sunt 10 000 de lei, înainte de costuri.",
                "Există două moduri de a primi rezultatul. {t:modo_varios} împarte lucrarea în fișiere cu un număr maxim de numere, care trebuie să fie multiplu al biletelor pe foaie. {t:modo_unico} pune totul într-un singur fișier.",
            ]},
            {"titulo": "Pasul 4: generare și tipărire", "paragrafos": [
                "Completați {t:nome_ficheiros}, care este obligatoriu. Apăsați {t:previa} ca să vedeți prima foaie cu numere reale și să verificați fontul, mărimea și poziția. Apoi apăsați {t:gerar}. Fiecare PDF este verificat la final: pagini și numere.",
                "Dacă rezultă un singur fișier, descărcați un PDF. Dacă rezultă mai multe, descărcați un ZIP cu toate. Numele conțin ce ați scris, plus intervalul, de exemplu „Târgul de vară - 0001 - 0300.pdf”. La imprimare, alegeți „Dimensiune reală” sau 100 %, niciodată „Potrivire la pagină”, altfel biletele își schimbă mărimea.",
            ]},
            {"titulo": "Urmărirea vânzărilor", "paragrafos": [
                "Numerotarea este doar jumătate din muncă. {t:web_exportar_csv} dă un fișier care se deschide în Excel sau Calc, cu un bilet pe rând și coloane goale pentru nume, contact și plată. {t:web_folha_controlo} dă același lucru în PDF, ca să îl tipăriți și să îl completați cu pixul la o masă fără calculator.",
                "Butonul {t:web_copiar_ligacao} copiază o adresă cu numerele și opțiunile alese. Nu conține modelul sau cifrele: cine o deschide trebuie să încarce fișierele. Este util ca să transmiteți setările unui coleg sau ca să nu le scrieți din nou.",
            ]},
            {"titulo": "Tragerea și celelalte instrumente", "paragrafos": [
                "După vânzări, folosiți pagina {sorteio:de tragere}. Scrieți primul și ultimul număr, scoateți numerele nevândute și folosiți un cod public pe care nu îl controlează nimeni. Oricine poate repeta calculul și poate confirma rezultatul.",
                "În jurul tombolei mai există instrumente: {calculadora:calculatorul} pentru stabilirea prețului, {cartaz:afișul} pentru anunț, {precario:generatorul de liste de prețuri} pentru standul cu mâncare și {calendario:calendarul activităților}. Site-ul este disponibil în {n_linguas} limbi. Dacă preferați să învățați din imagini, urmăriți {tutorial:tutorialul pas cu pas}.",
            ]},
            {"titulo": "Listă pentru ziua tipăririi", "paragrafos": ["Înainte să trimiteți totul la imprimantă, petreceți cinci minute cu aceasta:"], "lista": [
                "Autorizația sau notificarea confirmată, dacă este necesară.",
                "Data tragerii, premiile și un contact vizibile pe bilet.",
                "Previzualizarea verificată, cu cifrele în fontul corect.",
                "O foaie de probă tipărită la 100 % și măsurată cu o riglă.",
                "Lista CSV sau foaia de control descărcată.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Desenați un bilet de tombolă fără programe",
        "resumo": "Nu aveți Canva? Desenați biletul în editorul site-ului: texte, forme, talon și număr. Porniți de la zero sau de la un exemplu și generați PDF-ul numerotat.",
        "seccoes": [
            {"titulo": "Când editorul este alegerea potrivită", "paragrafos": [
                "{editor:Editorul} este pentru cei care au nevoie de un bilet în câteva zile și nu vor să învețe un program de design. Lucrați în browser cu mouse-ul sau cu degetul, iar rezultatul intră direct în generator ca model.",
                "Dacă aveți deja un design din Canva care vă place, nu aveți nevoie de editor: exportați PDF-ul și încărcați-l. Dacă vreți doar să scrieți titlul și premiile într-un layout gata făcut, galeria de {modelos:modele gata făcute} este mai rapidă. Editorul este între cele două: puneți fiecare element unde vreți, fără să instalați nimic.",
            ]},
            {"titulo": "Porniți de la zero sau de la un exemplu", "paragrafos": [
                "Butonul {t:web_editor_modelo} pune pe ecran un bilet complet: numele asociației și locul, titlul, două premii, data tragerii, numărul la locul lui și un talon pentru vânzător. Sunt texte exemplu de înlocuit. Pentru majoritatea tombolelor este mai ușor să modificați acesta decât să porniți de la zero.",
                "Dacă preferați o pânză goală, există puține elemente, și ele sunt suficiente:",
            ], "lista": [
                "{t:web_editor_texto}, cu mărime, culoare, îngroșare și aliniere.",
                "{t:web_editor_retangulo}, pentru rame și benzi colorate.",
                "{t:web_editor_linha}, de exemplu pentru a marca unde se desparte talonul.",
                "{t:web_editor_numero}, numărul exemplu pe care îl va înlocui generatorul.",
                "{t:web_editor_imagem}, pentru sigla asociației, în PNG sau JPG de până la 1 MB.",
            ]},
            {"titulo": "Numărul și talonul", "paragrafos": [
                "Există o regulă importantă. Numărul 0001 apare o dată, sau de două ori dacă biletul are talon. Cu talon, același număr se tipărește pe ambele părți: una rămâne la vânzător, cealaltă merge la cumpărător. În ziua tragerii, asta rezolvă neînțelegerile.",
                "Celelalte texte nu trebuie să conțină șiruri ca 0123, pentru că generatorul le-ar confunda cu numărul biletului. Datele sunt în regulă. La un număr de telefon, un grup separat care începe cu zero, ca 000 din „601 000 123”, este refuzat: scrieți numărul fără spații.",
            ]},
            {"titulo": "Aranjarea elementelor", "paragrafos": [
                "Trageți fiecare element la locul lui. Dacă ceva a rămas ascuns în spatele unui dreptunghi, folosiți {t:web_editor_frente}. Ca să repetați o linie de premiu, apăsați {t:web_editor_duplicar} și schimbați doar textul. Dacă greșiți, există {t:web_editor_desfazer} și {t:web_editor_refazer}. Puteți alege și culoarea fundalului, puteți roti textul cu 90 de grade (util pe talon) și puteți schimba mărimea biletului.",
                "Un sfat practic: puține culori și litere mari. Biletul de tombolă se citește în mână, adesea în grabă. Evidențiați premiul principal, lăsați data bine vizibilă și lăsați spațiu în jurul numărului.",
            ]},
            {"titulo": "Trecerea la generator", "paragrafos": [
                "Când sunteți mulțumiți, apăsați {t:web_galeria_usar}. Layout-ul devine modelul dumneavoastră, cifrele sunt gata și mai rămâne doar să {criar:alegeți numerele}. De aici înainte funcționează ca orice altă tombolă: interval, prefix opțional, marcaje de tăiere, previzualizare și PDF.",
                "De exemplu, o clasă vrea 200 de bilete. Desenează un bilet cu talon, alege de la 1 la 200, verifică foaia în previzualizare și generează. Dacă încap 5 bilete pe foaie, tipărește 40 de foi. Dacă încap 8, tipărește 25.",
                "Înainte să tipăriți totul, tipăriți prima foaie la 100 %, decupați un bilet și verificați dacă mărimea convine și dacă textul mic se citește. Acesta este momentul să reveniți la editor, nu după ce ați tăiat toate cele 40 de foi.",
            ]},
            {"titulo": "Ce să scrieți pe bilet", "paragrafos": [
                "Editorul nu vă obligă la nimic, deci merită să aveți o listă la îndemână înainte de a desena. Pe partea pe care o ia cumpărătorul, puneți cine organizează, titlul tombolei, prețul, premiile, data, ora și locul tragerii și numărul. Dacă autorizația are un număr, scrieți-l și pe el; întrebați-l pe cel care o eliberează ce trebuie să conțină biletul.",
                "Pe talon, esențialul este numărul și spațiul liber în care să se scrie de mână numele și contactul cumpărătorului. Desenați două linii lungi pentru asta. Lăsați o margine între text și marginea biletului, ca o tăiere puțin strâmbă să nu ia litere cu ea.",
            ]},
            {"titulo": "Păstrarea designului pentru mai târziu", "paragrafos": [
                "Când serviciul o permite, butonul {t:web_editor_partilhar} copiază un link către design. Acesta se păstrează 90 de zile, fără imagini, iar cine are linkul îl poate deschide, așa că nu scrieți acolo date personale. Este un mod bun de a-i cere unui coleg să verifice textele.",
                "După generarea biletelor, dacă tirajul este mare, citiți și {graficas:ghidul de tipărire la tipografie}: câteva precauții privind marginile și tăierea pot evita o retipărire.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Modele gata făcute de bilete pentru cei fără Canva",
        "resumo": "Generatorul are {desenhos} de modele de bilete de tombolă cu talon. Alegeți unul, scrieți titlul, premiile și data și obțineți un PDF numerotat pentru tipărire.",
        "seccoes": [
            {"titulo": "Un design gata făcut, fără să exportați nimic", "paragrafos": [
                "Realizarea unui bilet de la zero ia timp, iar talonul corect ia și mai mult. De aceea generatorul include {desenhos} de modele originale, fiecare cu talon și cu numărul pus deja la locul lui. Nu aveți nevoie de Canva, de PDF-uri exportate sau de fișierul cu cifre: galeria se ocupă de toate.",
                "Există modele pentru Crăciun, Paște, Carnaval, sărbători populare, toamna și vara, altele pentru școli, pompieri și fotbal, și unele mai neutre, precum Gala sau Minimalista. Le puteți vedea pe toate pe pagina de {modelos:modele de bilete de tombolă}.",
            ]},
            {"titulo": "Deschideți galeria și alegeți", "paragrafos": [
                "În pagina {criar:pentru a crea tombola}, apăsați {t:web_galeria}. Parcurgeți modelele și alegeți-l pe cel potrivit ocaziei. Gândiți-vă și la imprimantă: fundalurile deschise consumă mai puțin cerneală, iar la tipărirea alb-negru un design cu contrast mare arată mai bine.",
            ]},
            {"titulo": "Completați datele", "paragrafos": ["Fiecare model cere doar câteva lucruri:"], "lista": [
                "{t:web_galeria_titulo}: de exemplu, „Tombola de Crăciun”.",
                "{t:web_galeria_organizacao}: asociația, clasa sau parohia.",
                "{t:web_galeria_premios}: între 3 și 10 casete, în funcție de ce alegeți în {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: aleasă din calendar sau scrisă de mână.",
                "Prețul biletului și numărul autorizației, dacă vreți să fie tipărite.",
            ]},
            {"titulo": "Data, premiile și literele", "paragrafos": [
                "Data poate apărea în formatul limbii dumneavoastră, cu un text înainte, de exemplu „Tragerea din”. Toate premiile au aceeași mărime de literă, care se micșorează când sunt multe sau lungi, așa că scrieți scurt: „Coșul de Crăciun” se citește mai bine decât o propoziție. Textele pot fi în alfabetul latin, grec sau chirilic și, de asemenea, în chineză, japoneză sau coreeană. În hindi, arabă sau ebraică apare un avertisment, pentru că modelele nu au aceste litere.",
                "Numărul autorizației este opțional și se tipărește cu litere mici. Site-ul nu îl verifică: întrebați autoritatea locală ce trebuie să conțină biletul.",
            ]},
            {"titulo": "Câte bilete pe foaie", "paragrafos": [
                "În {t:web_galeria_tamanho} există trei variante. Cu 5 bilete pe foaie A4, fiecare bilet are aproximativ 189 pe 54 mm, suficient de mare ca să scrieți un nume și un telefon pe bilet. Cu 8, au aproximativ 98 pe 70 mm, iar cu 10, aproximativ 98 pe 56 mm, ceea ce economisește hârtie.",
                "Pentru 500 de bilete: la 5 pe foaie sunt 100 de foi, la 8 sunt 63, iar la 10 sunt 50. Pentru o tombolă mică diferența este mică; pentru una mare merită gândit.",
                "Un detaliu la 8 pe foaie: numărul maxim pe fișier trebuie să fie multiplu de 8, iar valoarea obișnuită, 300, nu este. Site-ul avertizează și sugerează 296.",
            ]},
            {"titulo": "De la design la PDF", "paragrafos": [
                "Verificați previzualizarea și, când e bună, apăsați {t:web_galeria_usar}. Designul devine model, exact ca atunci când ați încărca propriul PDF. De aici alegeți {t:de} și {t:ate}, un prefix dacă vindeți pe blocuri, {t:web_marcas} dacă veți tăia, numele fișierelor și apăsați {t:gerar}.",
                "Dacă lăsați câmpurile goale, site-ul întreabă dacă vreți să folosiți textul exemplu. Citiți cu atenție întrebarea: nimeni nu vrea să tipărească 500 de bilete cu premii inventate.",
                "La tipărire alegeți „Dimensiune reală” sau 100 %. Pentru biletele care vor sta în buzunare, hârtia de 160 g/m² rezistă mai bine decât cea obișnuită; verificați ce acceptă imprimanta.",
            ]},
            {"titulo": "Un exemplu de la început până la sfârșit", "paragrafos": [
                "Comitetul unei petreceri de cartier vrea să vândă 400 de bilete la 5 lei, cu un coș, o șuncă și o sticlă de vin ca premii. Deschide galeria, alege Arraial, scrie titlul și numele comitetului, cele trei premii, data ultimei seri a petrecerii și prețul. Rămâne la 5 bilete pe foaie.",
                "După ce apasă butonul de folosire a designului, cere numerele de la 1 la 400, activează marcajele de tăiere și dă fișierelor numele „Arraial”. Ies 80 de foi în două PDF-uri, primul cu 300 de numere și al doilea cu 100, într-un ZIP. Tipărește, taie câte o foaie pe rând și dă fiecărui vânzător blocuri de 20 de bilete, notând pe foaia de control cine are care bloc.",
            ]},
            {"titulo": "Dacă galeria nu ajunge", "paragrafos": [
                "Modelele gata făcute permit schimbarea textului, a culorii numerelor și adăugarea siglei, dar nu și mutarea elementelor. Dacă aveți nevoie de asta, folosiți {editor:editorul} și desenați biletul propriu, sau faceți-l în programul preferat și încărcați PDF-ul.",
                "Odată ce biletele sunt gata, un {cartaz:afiș} cu aceleași premii și aceeași dată ajută la vânzare.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numerotarea a mii de bilete fără copierea paginilor",
        "resumo": "Cum numerotați 5000 de bilete sau mai multe: fișiere separate, calculul foilor, serii pentru vânzători, tăiere, urmărirea vânzărilor și tipografia.",
        "seccoes": [
            {"titulo": "Problema tombolelor mari", "paragrafos": [
                "Cu cincizeci de bilete, numerele se mai pot scrie de mână. Cu 5000, dublarea paginilor într-un program de design și modificarea număr cu număr iau ore, iar o singură neatenție dă două bilete identice. În ziua tragerii, doi proprietari pentru același număr este cel mai rău lucru care se poate întâmpla.",
                "Generatorul face invers: desenează biletul o singură dată și scrie fiecare număr la locul lui. Acceptă până la {max_numeros} numere pe cerere.",
            ]},
            {"titulo": "Pregătirea comenzii", "paragrafos": [
                "În pagina {criar:pentru a crea tombola}, încărcați modelul în PDF și fișierul cu cifre, sau alegeți un design din galerie. Apoi scrieți 1 în {t:de} și 5000 în {t:ate}. Verificați câmpul {t:algarismos}: cu 4, primul bilet este 0001 și ultimul 5000. Dacă vreți cinci cifre pe fiecare bilet, scrieți 5.",
                "Înainte de generare, rezumatul de sub câmpuri spune câte numere, câte PDF-uri și câte foi vor ieși. Acesta este locul potrivit să prindeți un zero în plus.",
            ]},
            {"titulo": "Câte foi și câte fișiere", "paragrafos": ["Numărul de foi depinde de câte bilete încap pe fiecare. Pentru 5000 de bilete:"], "lista": [
                "5 pe foaie: 1000 de foi.",
                "8 pe foaie: 625 de foi.",
                "10 pe foaie: 500 de foi.",
            ]},
            {"titulo": "De ce ies mai multe PDF-uri", "paragrafos": [
                "Implicit este selectat {t:modo_varios}, cu cel mult 300 de numere pe fișier. Cu 5000 de bilete și 5 pe foaie ies 17 fișiere: șaisprezece cu 300 de numere și ultimul cu ultimele 200, de la 4801 la 5000. Numerotarea continuă de la un fișier la altul, iar totul se descarcă într-un ZIP.",
                "Fișierele mici sunt utile: dați câte unul fiecărui voluntar, retipăriți doar pe cel care s-a blocat în imprimantă și deschideți fiecare fără să așteptați. Dacă tipografia preferă un singur document, alegeți {t:modo_unico}. Maximul pe fișier trebuie să fie multiplu al biletelor pe foaie; dacă nu este, site-ul spune asta și sugerează o valoare.",
                "În ceea ce privește timpul: în măsurătorile noastre, pe găzduirea actuală, 5000 de numere au fost gata în aproximativ zece secunde. Poate dura mai mult, pentru că serverul face o generare pe rând și poate fi cineva înaintea dumneavoastră.",
            ]},
            {"titulo": "Serii pentru mai mulți vânzători", "paragrafos": [
                "În {t:web_prefixos}, scrieți de exemplu A-, B-, C-. Fiecare serie repetă intervalul și are propriile PDF-uri: A-0001, B-0001, C-0001. Atenție la calcul: trei serii de la 1 la 1000 înseamnă 3000 de bilete. Prefixul acceptă litere, spațiu, punct, cratimă și bară, până la 6 caractere, fără cifre.",
                "Dacă preferați o numerotare continuă, nu folosiți prefix și împărțiți intervalele: de la 1 la 100 pentru o persoană, de la 101 la 200 pentru următoarea. Tragerea devine apoi mai simplă.",
            ]},
            {"titulo": "Tăiat fără amestecare", "paragrafos": [
                "Activați {t:web_marcas} dacă modelul este un singur bilet: generatorul distanțează biletele și desenează linii scurte pe margini pentru ghilotină. Are nevoie de o margine de cel puțin 3 mm.",
                "Numerele urmează ordinea de citire a fiecărei foi: prima are 0001 până la 0005, a doua 0006 până la 0010. Dacă tăiați un teanc întreg deodată, fiecare grămadă va avea numere din cinci în cinci. Pentru blocuri consecutive, tăiați câte o foaie pe rând sau lăsați timp să puneți grămezile în ordine.",
            ]},
            {"titulo": "O foaie de probă economisește hârtie", "paragrafos": [
                "Înainte să tipăriți sute de foi, tipăriți prima și ultima. Măsurați un bilet, decupați-l, citiți numărul de pe talon și de pe partea principală și verificați că imprimanta nu a tăiat nimic lângă margine. Confirmați și că ultimul fișier se termină la numărul pe care l-ați cerut.",
                "Păstrați ZIP-ul până la tragere. Dacă un pachet se udă sau se pierde, retipăriți doar fișierul pentru acel interval, fără să generați totul din nou și fără să creați numere duplicate.",
            ]},
            {"titulo": "Control și tipografie", "paragrafos": [
                "Descărcați lista cu {t:web_exportar_csv} și cu {t:web_folha_controlo}, care are 36 de bilete pe pagină. Cu serii și numere sărite, ambele urmează aceeași comandă.",
                "Dacă este pentru o tipografie, butonul {t:web_ficha_descarregar} creează un rezumat al comenzii, pe care să îl completați și să îl trimiteți împreună cu PDF-urile. Numerotarea este deja inclusă: spuneți-le să nu mai numerote. Cereți o probă și verificați că tipăresc la 100 %.",
                "Dacă generați multe seturi dintr-un program propriu, puteți folosi {api:API-ul public}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Tombola cu sigla și culorile clubului dumneavoastră",
        "resumo": "Puneți sigla pe fiecare bilet, schimbați culoarea numerelor și deosebiți seriile prin culoare. Funcționează cu modele din Canva, din galerie sau din editor.",
        "seccoes": [
            {"titulo": "De ce merită", "paragrafos": [
                "Într-un oraș mic pot circula trei tombole în aceeași săptămână. Un bilet cu emblema clubului și culorile casei se recunoaște înainte să citească cineva numărul, iar cumpărătorii au mai multă încredere în el.",
                "Nu trebuie să refaceți designul pentru asta. Generatorul pune culoarea și sigla peste modelul pe care îl aveți deja, fără să miște numerele. Modelul poate veni din Canva, din galerie sau din {editor:editor}.",
            ]},
            {"titulo": "Culoarea numerelor", "paragrafos": [
                "La pasul numerelor există câmpul {t:web_cor_numeros}. Alegeți o culoare și toate numerele ies în ea, în loc de cea originală. Funcționează cu orice model, chiar și cu foi deja aranjate.",
                "Alegeți o nuanță închisă. Galbenul sau portocaliul deschis pe alb se citesc greu, mai ales seara la o petrecere. Dacă culoarea clubului este deschisă, folosiți-o în design și lăsați numerele închise.",
            ]},
            {"titulo": "Sigla", "paragrafos": [
                "Câmpul {t:web_logotipo} apare când modelul este un singur bilet repetat pe foaie. Așa este la modelele din galerie, în editor și la multe fișiere din Canva. Acceptă PNG sau JPG de până la 2 MB; PNG păstrează transparența, deci o insignă fără fundal arată mai bine.",
                "La {t:web_logo_posicao}, opțiunea {t:web_precario_auto} caută un loc în care insigna nu acoperă numărul; puteți alege și un colț. Mărimea se setează la {t:web_logo_tamanho}, între 10 % și 40 % din înălțimea biletului. Sigla apare pe fiecare bilet, nu doar pe primul.",
                "Dacă PDF-ul dumneavoastră are deja mai multe bilete pe pagină, câmpul nu apare. În acest caz puneți emblema în design înainte de export, sau exportați un singur bilet și lăsați generatorul să facă foaia.",
            ]},
            {"titulo": "Culori pe serii", "paragrafos": [
                "Dacă vindeți blocuri diferite, scrieți prefixele în {t:web_prefixos}, de exemplu A-, B-, și activați {t:web_cor_serie}. Fiecare serie primește propria culoare, în prefix și în cifre. În acest caz, culoarea seriei are prioritate față de culoarea numerelor.",
                "Este util pentru a deosebi biletele pentru adulți de cele pentru copii, două secțiuni ale clubului sau două trageri în aceeași zi. Cel de la stand vede imediat din ce serie este talonul pe care îl are în mână.",
            ]},
            {"titulo": "Verificați înainte de tipărire", "paragrafos": [
                "Apăsați {t:previa} după fiecare modificare. Confirmați că emblema nu acoperă numărul, prețul sau data. Dacă acoperă un număr, site-ul avertizează; mutați-o în alt colț sau micșorați-o. O imagine mică întinsă pe toată suprafața devine încețoșată pe hârtie, deci folosiți fișierul original și nu o captură de pe o rețea de socializare.",
                "Dacă veți tipări alb-negru, imaginați-vă rezultatul: două culori diferite pot da același gri. În acest caz bazați-vă pe prefix, nu pe culoare, ca să deosebiți seriile.",
            ]},
            {"titulo": "Trei exemple", "paragrafos": [
                "Un club de fotbal cu tricouri albastre alege un design deschis din galerie, numere albastru închis și emblema în colțul din dreapta sus. Sunt 800 de bilete, 160 de foi cu 5 pe foaie, toate cu același aspect.",
                "O școală vinde bilete pentru târg și pentru excursia absolvenților. Folosește același design, prefixele F- și P-, o culoare pentru fiecare serie și sigla asociației de părinți. La stand nu se încurcă nimeni cu blocurile, iar banii fiecărei părți se numără separat.",
                "O parohie are deja designul făcut în Canva, cu vitraliul bisericii. Nu vrea să schimbe nimic în design: alege doar un roșu închis pentru numere, același cu cel din titlu, și generează.",
            ]},
            {"titulo": "Ce rămâne salvat", "paragrafos": [
                "Sigla servește pentru generare și urmează aceleași reguli ca celelalte fișiere ale sesiunii: pleacă de pe server cu {t:limpar} sau după {min} minute fără activitate. Linkul copiat păstrează culoarea aleasă, dar niciodată sigla.",
                "Există și o casetă opțională, {t:web_assinatura}, dezactivată implicit. Dacă vreți un bilet doar cu numele clubului, lăsați-o așa.",
                "Ca să anunțați tombola cu aceeași imagine, faceți un {cartaz:afiș} și folosiți acolo și emblema, ca oamenii să o recunoască imediat. Apoi {criar:generați biletele}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Ce preț să puneți la tombolă? Faceți calculele înainte",
        "resumo": "Calculați încasările, profitul și biletele necesare pentru a acoperi costurile înainte de tipărire, cu exemple și o rezervă pentru cele nevândute.",
        "seccoes": [
            {"titulo": "Întrebarea care se omite", "paragrafos": [
                "Se alege un premiu, se spune „vindem cu 10 lei” și se tipăresc biletele. Abia la sfârșit se constată că trebuia să vândă aproape toate ca să plătească premiul. {calculadora:Calculatorul} răspunde dinainte: câte bilete trebuie să vindeți ca să nu pierdeți bani și cât rămâne dacă merge bine.",
                "Totul se calculează în browserul dumneavoastră. Niciuna dintre aceste valori nu este trimisă pe server, iar moneda poate fi aleasă.",
            ]},
            {"titulo": "Ce să completați", "paragrafos": ["Sunt cinci câmpuri:"], "lista": [
                "{t:web_calc_custo_premios}: ce plătiți pentru premii. Premiile donate contează zero.",
                "{t:web_calc_outros_custos}: tipărire, hârtie, autorizație, chirie pentru stand.",
                "{t:web_calc_preco_bilhete}: prețul la care vă gândiți.",
                "{t:web_calc_n_bilhetes}: câte bilete puneți la vânzare.",
                "{t:web_calc_percentagem}: ce parte credeți că vindeți.",
            ]},
            {"titulo": "Un exemplu cu calcule", "paragrafos": [
                "O asociație cheltuiește 1250 de lei pe premii și 250 de lei pe tipărire și autorizație. Planifică 500 de bilete la 10 lei. Costurile sunt de 1500 de lei. Dacă vinde tot, încasările sunt de 5000 de lei, iar profitul de 3500 de lei. Ca să acopere costurile sunt suficiente 150 de bilete.",
                "Acum versiunea prudentă. Dacă vinde 70 %, sunt 350 de bilete, 3500 de lei încasări și 2000 de lei profit. Această cifră este cea de folosit când promiteți ceva, ca echipament nou sau o excursie. Restul este bonus.",
            ]},
            {"titulo": "Când calculele nu ies", "paragrafos": [
                "Altă idee: premii de 3000 de lei, 250 de lei alte costuri și 500 de bilete la 5 lei. Dacă vinde tot, intră 2500 de lei și ies 3250 de lei. Calculatorul avertizează că se pierd bani, în loc să lase un număr negativ să treacă neobservat. Ca să acopere costurile ar fi nevoie de 650 de bilete, mai multe decât există.",
                "Există trei ieșiri: să ridicați prețul la 10 lei (ajung 325 de bilete), să reduceți costul premiilor sau să cereți comercianților din localitate să le doneze. Încercați fiecare; rezultatele se schimbă pe măsură ce scrieți.",
            ]},
            {"titulo": "Alegerea prețului", "paragrafos": [
                "Prețul potrivit este cel pe care oamenii din locul respectiv îl plătesc fără să se gândească mult. Cinci lei se vând repede, dar cer multă lume. Douăzeci și cinci de lei cer un premiu pe care oamenii să-l vadă. Gândiți-vă și la rest: prețurile rotunde evită încurcăturile la stand.",
                "La numărul de bilete, numărați vânzătorii și timpul. Zece persoane care vând câte 40 de bilete fac 400, nu 2000. Tipărirea în surplus costă hârtie și dă mai multe numere fără proprietar la tragere.",
            ]},
            {"titulo": "Costurile uitate", "paragrafos": [
                "Calculele greșesc aproape întotdeauna în jos. Pe lângă premii, gândiți-vă la hârtie și cerneală sau la factura tipografiei, la autorizație, dacă este cerută, și la eventualele comisioane de plată pe care le folosiți. Adunați-le pe toate în {t:web_calc_outros_custos}.",
                "Un premiu donat nu costă bani, dar stabiliți cine îl aduce și până când. Dacă donația nu ajunge, asociația trebuie să-l cumpere, deci faceți un al doilea calcul cu acea sumă inclusă.",
                "Comparați scenarii înainte să decideți. Cu costurile de 1500 de lei din exemplu, 500 de bilete la 5 lei vândute în proporție de 70 % lasă 250 de lei. La 10 lei, cu aceeași proporție, lasă 2000 de lei. Dacă credeți că la 10 lei se vinde doar jumătate, rămân 1000 de lei, adică de patru ori mai mult decât la 5 lei.",
            ]},
            {"titulo": "După vânzare: verificați banii", "paragrafos": [
                "Pe aceeași pagină, secțiunea {t:web_reconciliar_titulo} compară banii predați cu cei așteptați. Scrieți prețul, câte bilete a vândut persoana respectivă și cât a predat. Dacă a vândut 40 la 10 lei, așteptați 400 de lei; dacă a predat 380, lipsesc 20 de lei.",
                "Să faceți asta vânzător cu vânzător, în momentul predării, evită căutarea diferenței la final, când nimeni nu mai ține minte.",
            ]},
            {"titulo": "De la calculator la bilete", "paragrafos": [
                "Când cifrele au sens, butonul de creare a biletelor vă duce la {criar:generator} cu intervalul deja pregătit. Acolo, dacă completați {t:web_preco_cada}, vedeți din nou cât aduce tombola.",
                "Calculatorul nu include taxele și nu cunoaște regulile din localitatea dumneavoastră. Pentru o tombolă mare, discutați cu cel care ține contabilitatea asociației și verificați autorizația la autoritatea locală.",
                "Păstrați valorile folosite pe o hârtie, lângă procesul-verbal sau conturi. Anul următor veți ști cât ați cheltuit, câte bilete au fost puse la vânzare și câte s-au vândut de fapt, iar procentul nu va mai fi o presupunere. Dacă în primul an ați vândut 310 din 500, începeți al doilea cu 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Cod QR de verificare pe fiecare bilet de tombolă",
        "resumo": "Ce confirmă codul QR al generatorului când este scanat, ce nu confirmă, cum se activează și cum se evită discuțiile la intrare și la tragere.",
        "seccoes": [
            {"titulo": "Ce este", "paragrafos": [
                "Generatorul poate pune un cod QR într-un colț al fiecărui bilet. Fiecare cod este diferit și semnat: leagă tombola, seria și numărul. Cine îl scanează cu camera telefonului deschide o pagină simplă care arată la ce tombolă și la ce număr aparține și dacă este valid.",
                "Dacă cineva inventează un număr sau modifică conținutul codului, semnătura nu se mai potrivește, iar pagina spune că este invalid sau că a fost modificat. Nu este nevoie de nicio aplicație sau echipament special.",
            ]},
            {"titulo": "Ce nu confirmă", "paragrafos": [
                "Fiți clari cu toată lumea. Pagina nu spune că biletul a fost plătit sau că a câștigat: asta rămâne în sarcina organizatorului. Un bilet copiat sau refăcut de altcineva arată același cod, deci codul QR nu poate hotărî singur cine are dreptate.",
                "În caz de îndoială, hotărăște talonul și evidența vânzărilor: cine a luat acel număr, când a plătit și cui. Codul QR ajută la confirmarea datelor biletului, dar nu înlocuiește această evidență.",
            ]},
            {"titulo": "Cum se activează", "paragrafos": [
                "În pagina {criar:pentru a crea tombola}, alegeți modelul și numerele ca de obicei. Dacă modelul este un singur bilet repetat pe foaie, între opțiuni apare caseta {t:web_qr}. Bifați-o. La {t:web_qr_posicao}, opțiunea {t:web_precario_auto} ocolește numerele; puteți alege și un colț și schimba {t:web_qr_tamanho}. Verificați mereu previzualizarea, ca să nu acopere codul ceva important.",
                "Are o limită proprie: până la {max_qr} numere pe cerere cu coduri QR, mai puține decât cele {max_numeros} fără ele. Dacă nu apare caseta, fie modelul are deja mai multe bilete pe pagină, fie opțiunea nu este activată pe serviciu.",
            ]},
            {"titulo": "Identificatorul tombolei", "paragrafos": [
                "Când activați QR, câmpul {t:web_qr_id} se completează cu opt caractere. Apare pe pagina pe care o deschide codul și deosebește tombola dumneavoastră de altele cu același nume: sunt multe „Tombole de Crăciun”.",
                "Publicați-l pe afiș sau pe rețelele asociației, ca cumpărătorii să poată compara. O potrivire arată doar că tombola este aceeași, nu că biletul este autentic. Păstrați-l și pentru dumneavoastră: ca să retipăriți aceeași tombolă trebuie să folosiți același identificator.",
            ]},
            {"titulo": "Testați înainte să tipăriți tot", "paragrafos": [
                "Tipăriți o foaie la 100 % și citiți două sau trei coduri cu telefoane diferite. Dacă sunt greu de citit, măriți codul QR sau mutați-l într-o zonă deschisă la culoare. Hârtia lucioasă și lumina slabă îngreunează citirea.",
                "Verificați că numărul de pe pagină este același cu cel tipărit pe bilet. Este un test de un minut care prinde, de exemplu, o foaie veche amestecată cu cele noi.",
            ]},
            {"titulo": "Cum se folosește în ziua evenimentului", "paragrafos": [
                "La o ușă aglomerată, scanați codul biletelor care ridică o întrebare, nu al tuturor. Comparați trei lucruri: numele tombolei, identificatorul și numărul. Apoi căutați numărul pe foaia de control.",
                "Când predați un premiu, cereți biletul, verificați talonul corespunzător și abia apoi codul QR. Pentru tragerea în sine există {sorteio:pagina de tragere}. Dacă apar două bilete cu același număr, hotărăște evidența vânzărilor, nu cine arată primul codul.",
            ]},
            {"titulo": "Retipărire fără confuzii", "paragrafos": [
                "Uneori lipsește un bloc sau imprimanta strică o foaie. Generați din nou doar intervalul lipsă, cu același nume de fișiere, aceleași prefixe și același identificator. Astfel pagina la care duce codul spune același lucru ca biletele deja distribuite.",
                "Distrugeți foile stricate. Două bilete identice în circulație sunt exact disputa pe care voiați să o evitați, cu sau fără cod QR.",
            ]},
            {"titulo": "Chiar aveți nevoie de QR?", "paragrafos": [
                "Pentru o tombolă de clasă cu 100 de bilete vândute colegilor și familiei, talonul ajunge și prisosește. Codul QR are sens când biletele trec prin multe mâini, se vând unor necunoscuți sau au un premiu valoros și când cineva le verifică la ușă.",
                "Dacă îl folosiți, explicați vânzătorilor ce face și ce nu face. O frază ajunge: confirmă datele biletului, nu plata. Așa nimeni nu promite cumpărătorului mai mult decât atât.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Tragerea tombolei pe care oricine o poate verifica",
        "resumo": "Cum se trag numerele tombolei într-un mod repetabil: cod public de la drand, numere nevândute scoase, mai multe premii și link pentru verificare.",
        "seccoes": [
            {"titulo": "De ce apar suspiciunile", "paragrafos": [
                "Cineva scoate un bilețel dintr-un sac, câștigă nepotul trezorierului, iar unii nu cred. Chiar dacă totul a fost corect, cei care nu erau acolo nu au cum să știe. Soluția nu este să cereți încredere, ci o tragere care poate fi repetată.",
                "Pagina {sorteio:de tragere} funcționează astfel. Rezultatul depinde doar de patru lucruri: intervalul de numere, numerele lăsate deoparte, câte se trag și un cod public al tragerii. Cu aceleași date ies mereu aceleași numere, pe orice telefon. Calculul se face în browser.",
            ]},
            {"titulo": "Codul public al tragerii", "paragrafos": [
                "Cine ar alege codul după bunul plac ar putea încerca mai multe până iese cel dorit. De aceea codul trebuie cunoscut abia după încheierea vânzărilor și nimeni nu trebuie să-l poată controla.",
                "Sugestia noastră este drand, o sursă publică de numere aleatoare care publică o valoare nouă la intervale regulate. Butonul {t:web_sorteio_drand} completează ceva care începe cu „drand:”, cu numărul rundei și valoarea ei. Folosirea butonului conectează browserul dumneavoastră la un serviciu extern, care primește adresa dumneavoastră IP.",
                "Important este să anunțați din timp: „tragerea se face sâmbătă la 21:00, după închiderea vânzărilor, folosind drand”. Dacă scrieți un cod de mână, trebuie să fie ceva ce nu controlează nimeni.",
            ]},
            {"titulo": "Pas cu pas", "paragrafos": ["În exemplu, s-au vândut numerele de la 1 la 500, cu excepția câtorva, iar sunt trei premii."], "lista": [
                "Scrieți 1 în {t:de} și 500 în {t:ate}.",
                "În {t:web_sorteio_quantos}, scrieți 3.",
                "În {t:web_saltar}, scrieți cele nevândute, de exemplu 13, 100-110.",
                "Arătați lista participanților înainte să obțineți codul.",
                "La ora anunțată, apăsați {t:web_sorteio_drand}.",
                "Apăsați {t:web_sorteio_sortear} și citiți numerele în ordinea în care ies.",
            ]},
            {"titulo": "Un premiu pe rând", "paragrafos": [
                "Dacă vreți suspans și vreți să trageți fiecare premiu într-un alt moment, bifați {t:web_sorteio_premios}. Fiecare premiu are atunci propriul cod și se verifică separat. Butonul {t:web_sorteio_ler_voz} citește numărul cu voce tare, ceea ce ajută într-o sală gălăgioasă.",
                "Dacă tombola are serii, precum A- și B-, stabiliți dinainte dacă fiecare are propria tragere. Pagina trage numere, nu litere.",
            ]},
            {"titulo": "Un exemplu de anunț", "paragrafos": [
                "Puneți pe afiș și pe rețele o frază de tipul acesta: „Vânzările se închid sâmbătă la 20:00. Tragerea la 21:00 la sediu, cu codul drand luat în acel moment. Numerele nevândute sunt scoase și lista este afișată dinainte.” Totul este stabilit înainte să existe un câștigător, iar asta dă greutate rezultatului.",
            ]},
            {"titulo": "Ce nu face această tragere", "paragrafos": [
                "O pagină care trage numere nu dă tombolei valoare legală și nu ține loc de autorizație. Acolo unde este nevoie de autorizație, instituția care o eliberează poate cere altă metodă de tragere sau martori. Stabiliți metoda cu ea înainte de vânzare.",
                "Nici nu știe cine a cumpărat ce. Intră numere, ies numere. Lista celor care au plătit rămâne a dumneavoastră: pe foaia de control sau în CSV. Înainte de a înmâna un premiu, potriviți talonul cu numărul.",
            ]},
            {"titulo": "Distribuiți și verificați", "paragrafos": [
                "După tragere, copiați sau distribuiți linkul cu {t:web_sorteio_partilhar}. Cine îl deschide vede aceleași date și același rezultat, chiar dacă nu a fost în sală. Publicați și intervalul, lista numerelor scoase și codul.",
                "Cine vrea să meargă mai departe poate verifica pe drand valoarea acelei runde și poate repeta calculul după metoda descrisă chiar pe pagină, fără să depindă de acest site.",
                "Pentru ceremonie puteți descărca și un {t:web_cartao_titulo}, cu premiul și numărul câștigător, pentru a-l arăta pe scenă.",
            ]},
            {"titulo": "Ce să spuneți în sală", "paragrafos": [
                "Explicați tragerea în trei propoziții înainte să apăsați butonul: acestea sunt numerele vândute, codul vine de la o sursă pe care nu o controlează niciun organizator și oricine poate repeta tragerea acasă, cu linkul. Apoi proiectați ecranul sau arătați telefonul celor din apropiere.",
                "Nu repetați tragerea pentru că nu este prezent câștigătorul. Ce a ieșit rămâne valabil. Scrieți în regulament, înainte de vânzare, ce se întâmplă cu un premiu care nu este ridicat și până când poate fi ridicat. Nu aveți încă bilete? {criar:Creați-le aici}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Generator de tombole fără cont: ce rămâne salvat",
        "resumo": "Nu există înregistrare și parolă. Aflați ce se întâmplă cu modelul, cu PDF-urile și cu ce rămâne în browser și cum să ștergeți totul la final.",
        "seccoes": [
            {"titulo": "Fără înregistrare", "paragrafos": [
                "Pentru a face bilete de tombolă nu ar trebui să fie nevoie să dați o adresă de e-mail. Generatorul nu are conturi și nici parole: deschideți pagina, încărcați fișierele, alegeți numerele și descărcați. O școală, o asociație sau o tipografie îl folosesc la fel.",
                "Lipsa contului are o consecință care merită știută: site-ul nu păstrează o arhivă a dumneavoastră. PDF-ul pe care l-ați descărcat este copia dumneavoastră. Păstrați-l.",
            ]},
            {"titulo": "Ce se întâmplă cu fișierele dumneavoastră", "paragrafos": [
                "Modelul și cifrele merg într-o sesiune temporară de pe server, pentru că acolo se fac PDF-urile. Sunt șterse după {min} minute fără activitate sau imediat ce apăsați {t:limpar}. Site-ul vă avertizează când sesiunea este aproape de expirare și vă lasă să continuați.",
                "Dacă închideți pagina din greșeală și reveniți curând după aceea în același browser, sesiunea poate fi reluată. După expirarea termenului, încărcați din nou fișierele.",
            ]},
            {"titulo": "Ștergeți tot", "paragrafos": [
                "Butonul {t:limpar} șterge modelul, cifrele și fișierele generate și resetează câmpurile. Șterge și copia cifrelor păstrată în browser. Folosiți-l pe un calculator comun, cum este cel de la primărie, de la bibliotecă sau de la școală.",
                "Descărcați mai întâi PDF-urile. După ștergere, nu mai pot fi recuperate.",
            ]},
            {"titulo": "Ce rămâne în browserul dumneavoastră", "paragrafos": [
                "Ca să nu repetați munca, browserul ține minte limba, tema, ultimele valori din formular și poate păstra fișierul cu cifre. Nimic din toate acestea nu merge într-un cont.",
                "Dacă apăsați {t:web_guardados_guardar}, modelul, cifrele și opțiunile sunt salvate sub un nume în secțiunea {t:web_guardados_titulo}, doar în acel browser. Ca să le mutați pe alt dispozitiv puteți cere un cod: se transmit doar numele și opțiunile, niciodată fișierele, iar codul este valabil 90 de zile.",
                "Două tipuri de link păstrează și ele ceva. {t:web_copiar_ligacao} pune numerele și opțiunile chiar în adresă. Partajarea unui design din {editor:editor}, unde este disponibilă, îl păstrează 90 de zile, fără imagini.",
            ]},
            {"titulo": "Ce numără site-ul", "paragrafos": [
                "Ca să știe dacă serviciul este folosit, se numără: vizitele, generările, descărcările, limba, tema, tipul ecranului și codul țării. Politica spune că adresele IP, numele fișierelor și conținutul lor nu sunt stocate. Adresa IP este folosită în memorie pentru un moment, ca să limiteze cererile și să oprească abuzurile, iar furnizorul de găzduire o poate înregistra în jurnalele sale tehnice.",
                "Textul care contează este {privacidade:politica de confidențialitate}. Citiți-o, mai ales dacă reprezentați o școală sau o instituție cu reguli proprii privind datele.",
                "În articolele de pe blog, imaginea videoclipului vine de pe acest site. Playerul YouTube se deschide doar după ce apăsați pe el, iar din acel moment browserul dumneavoastră comunică cu YouTube.",
            ]},
            {"titulo": "Lucrul în echipă", "paragrafos": [
                "Fără conturi, partajarea se face prin fișiere. Cine pregătește tombola trimite PDF-ul celui care tipărește și lista CSV celui care înregistrează vânzările. Ca altcineva să repete lucrarea, trimiteți modelul, fișierul cu cifre și linkul copiat, care duce numerele și opțiunile.",
                "Fiecare filă de browser are propria sesiune, deci puteți pregăti două tombole diferite una lângă alta, fără ca una să o înlocuiască pe cealaltă.",
            ]},
            {"titulo": "Limitele", "paragrafos": [
                "Gratuit și fără cont nu înseamnă fără limite. Fiecare fișier poate avea până la {upload_mb} MB, fiecare cerere până la {max_numeros} numere, există un plafon de cereri pe minut, iar serverul face o generare pe rând. Pentru o tombolă obișnuită aproape că nu se simte.",
                "Dacă vă preocupă datele cumpărătorilor, rețineți că generatorul nu le cere. Lista cu nume și contacte este a dumneavoastră: rămâne în CSV sau pe hârtie. Tratați-o cu grijă, strângeți doar ce aveți nevoie și distrugeți-o când nu mai este necesară.",
                "Când sunteți gata, {criar:începeți de aici}. Dacă aveți întrebări, există {faq:întrebările frecvente}.",
            ]},
            {"titulo": "O rutină pentru un calculator comun", "paragrafos": [
                "Într-un sediu de asociație, același calculator servește mai multe persoane. O rutină scurtă împiedică munca unei persoane să apară la următoarea:",
            ], "lista": [
                "Generați PDF-urile și descărcați ZIP-ul.",
                "Copiați fișierele pe un stick sau trimiteți-le celui care le va tipări.",
                "Apăsați {t:limpar}.",
                "Ștergeți ZIP-ul din folderul de descărcări, care aparține calculatorului, nu site-ului.",
            ]},
        ],
    },
}
