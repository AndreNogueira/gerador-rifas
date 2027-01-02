ARTIGOS = {
    "passos": {
        "titulo": "Numerowane losy na loterię w 4 krokach",
        "resumo": "Pełny poradnik generatora: wgraj wzór, wybierz numery, wygeneruj PDF, kontroluj sprzedaż i wylosuj zwycięzcę, bez zakładania konta.",
        "seccoes": [
            {"titulo": "Zanim zaczniesz", "paragrafos": [
                "Loteria to trzy zadania: zrobić losy, wiedzieć, kto ma który numer, i wylosować zwycięzcę bez kłótni. Ten artykuł idzie tą kolejnością, z przykładem, który można skopiować: stowarzyszenie, które potrzebuje 1000 losów na letni festyn.",
                "Potrzebny jest komputer albo telefon z przeglądarką. Konta nie trzeba. Zasady są różne w różnych krajach, więc zanim sprzedasz pierwszy los, sprawdź wymagania u lokalnego urzędu.",
                "Jeśli chcesz użyć własnego projektu, przygotuj dwa pliki: wzór losu w PDF i drugi plik z cyframi od 0 do 9 tą samą czcionką. Jeśli nie masz żadnego projektu, na stronie jest {desenhos} gotowych.",
            ]},
            {"titulo": "Krok 1: wzór losu", "paragrafos": [
                "Otwórz stronę {criar:do tworzenia losów}. W Canvie albo w innym programie wpisz przykładowy numer 0001 na odcinku i w głównej części losu, a potem pobierz plik PDF. Numer musi być tekstem, a nie obrazkiem. Używana jest tylko pierwsza strona.",
                "Możesz wgrać jeden los albo gotowy arkusz z numerami 0001, 0002, 0003 i tak dalej. Gdy wzór ma jeden los, generator wypełni arkusz kopiami, tyle ile się zmieści, i pokaże pola {t:lay_papel}, {t:lay_margem} i {t:lay_por_folha}. Jeśli zmieści się więcej niż 24, ostrzeże, że losy będą małe i trudne do odcięcia.",
                "Bez projektu masz w tym samym kroku dwie możliwości: galerię {modelos:gotowych wzorów} albo {editor:edytor}. W obu przypadkach cyfry są już przygotowane i można pominąć krok 2.",
            ]},
            {"titulo": "Krok 2: czcionka numerów", "paragrafos": [
                "Generator wpisuje numery tą samą czcionką co Twój projekt, dlatego musi zobaczyć wszystkie dziesięć cyfr. Najlepiej PDF z tekstem 0123456789 w tej samej czcionce i grubości, bo wynik jest ostry w każdym rozmiarze. Przyjmuje też PNG lub JPG, z cyframi w jednym rzędzie i niewielkim odstępem między nimi. Każdy plik może mieć do {upload_mb} MB.",
                "Po wgraniu obu plików analiza powie, ile losów znalazła na stronie i jakie numery przykładowe odczytała. Jeśli nie znajdzie 0001, wróć do projektu i sprawdź, czy numer jest tekstem.",
            ]},
            {"titulo": "Krok 3: numery", "paragrafos": [
                "W przykładzie stowarzyszenia wpisz 1 w polu {t:de} i 1000 w polu {t:ate}. Pole {t:algarismos} określa liczbę cyfr: przy 4 pierwszy los to 0001. Jeśli chcesz sprzedawać różne bloki, wpisz prefiks w {t:web_prefixos}: A- da A-0001. Przy A-, B- każda seria powtarza zakres i ma własne pliki PDF. W {t:web_saltar} możesz pominąć numery, na przykład 13, 100-110.",
                "Jeśli będziesz ciąć arkusze gilotyną, włącz {t:web_marcas}. Jeśli wpiszesz cenę w {t:web_preco_cada}, strona pokaże, ile przyniesie loteria, gdy sprzedasz wszystko. Przy 1000 losach po 10 zł to 10 000 zł, zanim odejmiesz koszty.",
                "Są dwa sposoby odbioru wyniku. {t:modo_varios} dzieli pracę na pliki z maksymalną liczbą numerów, która musi być wielokrotnością losów na arkusz. {t:modo_unico} łączy wszystko w jeden plik.",
            ]},
            {"titulo": "Krok 4: generowanie i druk", "paragrafos": [
                "Wpisz {t:nome_ficheiros}, to pole obowiązkowe. Kliknij {t:previa}, żeby zobaczyć pierwszy arkusz z prawdziwymi numerami i sprawdzić czcionkę, rozmiar i położenie. Potem kliknij {t:gerar}. Każdy PDF jest sprawdzany na końcu: strony i numery.",
                "Jeśli powstaje jeden plik, pobierzesz PDF. Jeśli kilka, pobierzesz ZIP ze wszystkimi. Nazwy zawierają to, co wpiszesz, oraz zakres, na przykład „Festyn letni - 0001 - 0300.pdf”. Drukując, wybierz „Rozmiar rzeczywisty” albo 100 %, nigdy „Dopasuj do strony”, bo losy zmienią rozmiar.",
            ]},
            {"titulo": "Kontrola sprzedaży", "paragrafos": [
                "Numerowanie to połowa pracy. {t:web_exportar_csv} daje plik, który otworzy się w Excelu albo w LibreOffice Calc, z jednym losem w wierszu i pustymi kolumnami na imię, kontakt i płatność. {t:web_folha_controlo} daje to samo w PDF, do wydruku i wypełnienia długopisem przy stoisku bez komputera.",
                "Przycisk {t:web_copiar_ligacao} kopiuje adres z numerami i wybranymi opcjami. Nie zawiera Twojego wzoru ani cyfr: kto go otworzy, musi wgrać pliki. Służy do przekazania ustawień koledze albo do tego, żeby nie wpisywać ich drugi raz.",
            ]},
            {"titulo": "Losowanie i inne narzędzia", "paragrafos": [
                "Po sprzedaży użyj strony {sorteio:losowania}. Wpisz pierwszy i ostatni numer, odrzuć te, które się nie sprzedały, i użyj publicznego kodu, którego nikt nie kontroluje. Każdy może powtórzyć obliczenie i potwierdzić wynik.",
                "Wokół loterii są kolejne narzędzia: {calculadora:kalkulator} do ustalenia ceny, {cartaz:plakat} do ogłoszenia, {precario:generator cenników} do stoiska z jedzeniem i {calendario:kalendarz wydarzeń}. Strona jest dostępna w {n_linguas} językach. Jeśli wolisz uczyć się z obrazków, zobacz {tutorial:samouczek krok po kroku}.",
            ]},
            {"titulo": "Lista na dzień druku", "paragrafos": ["Zanim wyślesz wszystko do drukarki, poświęć pięć minut na to:"], "lista": [
                "Zgoda lub zgłoszenie potwierdzone, jeśli są wymagane.",
                "Data losowania, nagrody i kontakt widoczne na losie.",
                "Podgląd sprawdzony, z cyframi w odpowiedniej czcionce.",
                "Jeden arkusz testowy wydrukowany w 100 % i zmierzony linijką.",
                "Lista CSV albo arkusz kontrolny pobrane.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Jak zaprojektować los bez instalowania programów",
        "resumo": "Nie masz Canvy? Narysuj los w edytorze strony: teksty, kształty, odcinek i numer. Zacznij od zera albo od przykładu i wygeneruj PDF z numerami.",
        "seccoes": [
            {"titulo": "Kiedy edytor jest najlepszym wyborem", "paragrafos": [
                "{editor:Edytor} służy osobom, które potrzebują losu za kilka dni i nie chcą uczyć się programu graficznego. Rysujesz w przeglądarce myszką albo palcem, a wynik trafia prosto do generatora jako wzór.",
                "Jeśli masz już projekt w Canvie, który lubisz, nie potrzebujesz edytora: wyeksportuj PDF i wgraj go. Jeśli chcesz tylko wpisać tytuł i nagrody w gotowy układ, galeria {modelos:gotowych wzorów} jest szybsza. Edytor leży pomiędzy: masz swobodę ustawienia każdego elementu, bez instalowania czegokolwiek.",
            ]},
            {"titulo": "Zacznij od zera albo od przykładu", "paragrafos": [
                "Przycisk {t:web_editor_modelo} wstawia na ekran kompletny los: nazwę organizacji i miejsce, tytuł, dwie nagrody, datę losowania, numer na miejscu i odcinek dla sprzedawcy. To tekst przykładowy do zamiany. Dla większości loterii łatwiej zmienić ten, niż zaczynać od zera.",
                "Jeśli wolisz zacząć od pustej karty, elementów jest niewiele i wystarczą:",
            ], "lista": [
                "{t:web_editor_texto}, z rozmiarem, kolorem, pogrubieniem i wyrównaniem.",
                "{t:web_editor_retangulo}, na ramki i pasy koloru.",
                "{t:web_editor_linha}, na przykład do zaznaczenia, gdzie odcina się odcinek.",
                "{t:web_editor_numero}, przykładowy numer, który generator zamieni.",
                "{t:web_editor_imagem}, na logo, w PNG lub JPG do 1 MB.",
            ]},
            {"titulo": "Numer i odcinek", "paragrafos": [
                "Jedna zasada jest ważna. Numer 0001 pojawia się raz, albo dwa razy, jeśli los ma odcinek. Z odcinkiem ten sam numer drukuje się po obu stronach: jedna zostaje u sprzedawcy, druga idzie do kupującego. W dniu losowania to rozstrzyga wątpliwości.",
                "Inne teksty nie mogą zawierać ciągów takich jak 0123, bo generator pomyliłby je z numerem losu. Daty są w porządku. W numerze telefonu osobna grupa zaczynająca się od zera, jak 000 w „600 000 123”, zostaje odrzucona: wpisz numer bez spacji.",
            ]},
            {"titulo": "Porządek elementów", "paragrafos": [
                "Przeciągnij każdy element na miejsce. Jeśli coś schowało się za prostokątem, użyj {t:web_editor_frente}. Żeby powtórzyć linię nagrody, użyj {t:web_editor_duplicar} i zmień tylko tekst. Jeśli się pomylisz, są {t:web_editor_desfazer} i {t:web_editor_refazer}. Możesz też wybrać kolor tła, obrócić tekst o 90 stopni (przydatne na odcinku) i zmienić rozmiar losu.",
                "Praktyczna rada: mało kolorów i duża czcionka. Los czyta się w ręku, często w pośpiechu. Wyróżnij główną nagrodę, zadbaj o dobrze widoczną datę i zostaw wokół numeru trochę miejsca.",
            ]},
            {"titulo": "Przekazanie do generatora", "paragrafos": [
                "Kiedy będziesz zadowolony, kliknij {t:web_galeria_usar}. Układ staje się Twoim wzorem, cyfry są gotowe i zostaje tylko {criar:wybrać numery}. Dalej działa jak każda inna loteria: zakres, opcjonalny prefiks, znaczniki cięcia, podgląd i PDF.",
                "Na przykład klasa chce 200 losów. Projektuje los z odcinkiem, wybiera zakres od 1 do 200, sprawdza arkusz w podglądzie i generuje. Jeśli zmieszczą się 5 losów na arkuszu, wydrukuje 40 arkuszy. Jeśli 8, wydrukuje 25.",
                "Zanim wydrukujesz całość, wydrukuj pierwszy arkusz w 100 %, wytnij jeden los i sprawdź, czy rozmiar Ci odpowiada i czy małe pismo się czyta. To moment, żeby wrócić do edytora, a nie po przecięciu wszystkich 40 arkuszy.",
            ]},
            {"titulo": "Co napisać na losie", "paragrafos": [
                "Edytor niczego nie wymusza, więc warto mieć listę pod ręką przed projektowaniem. Na części dla kupującego umieść: kto organizuje, tytuł loterii, cenę, nagrody, datę, godzinę i miejsce losowania oraz numer. Jeśli licencja ma numer, wpisz go też; zapytaj osobę, która ją wydaje, co los musi zawierać.",
                "Na odcinku najważniejsze są numer i miejsce na ręczne wpisanie imienia i kontaktu kupującego. Narysuj do tego dwie długie linie. Zostaw margines między tekstem a krawędzią, żeby krzywe cięcie nie zabrało liter.",
            ]},
            {"titulo": "Zachowanie projektu na później", "paragrafos": [
                "Jeśli usługa na to pozwala, przycisk {t:web_editor_partilhar} kopiuje link do projektu. Jest przechowywany 90 dni, bez obrazków, i każdy, kto ma link, może go otworzyć, więc nie wpisuj tam danych osobowych. To dobry sposób, żeby poprosić kolegę o sprawdzenie tekstów.",
                "Po wygenerowaniu losów, jeśli nakład jest duży, zajrzyj też do {graficas:przewodnika po drukarni}: kilka uwag o marginesach i cięciu może zaoszczędzić dodruk.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Gotowe wzory losów dla osób bez Canvy",
        "resumo": "W generatorze jest {desenhos} gotowych wzorów losów z odcinkiem. Wybierz jeden, wpisz tytuł, nagrody i datę, i odbierz PDF z numerami do druku.",
        "seccoes": [
            {"titulo": "Gotowy wzór, bez eksportowania czegokolwiek", "paragrafos": [
                "Zrobienie losu od zera zajmuje czas, a poprawny odcinek jeszcze więcej. Dlatego generator ma {desenhos} oryginalnych wzorów, każdy z odcinkiem i numerem na właściwym miejscu. Nie potrzebujesz Canvy, eksportowania PDF ani pliku z cyframi: galeria się tym zajmuje.",
                "Są wzory na Boże Narodzenie, Wielkanoc, karnawał, dożynki, jesień i lato, inne dla szkół, straży pożarnej i piłki nożnej, a także bardziej neutralne, jak Gala albo Minimalista. Wszystkie zobaczysz na stronie {modelos:wzorów losów}.",
            ]},
            {"titulo": "Otwórz galerię i wybierz", "paragrafos": [
                "Na stronie {criar:do tworzenia losów} kliknij {t:web_galeria}. Przejrzyj wzory i wybierz ten, który pasuje do okazji. Pomyśl też o drukarce: jasne tła zużywają mniej tuszu, a przy druku czarno-białym wzór o dużym kontraście lepiej wygląda.",
            ]},
            {"titulo": "Wypełnij swoje dane", "paragrafos": ["Każdy wzór wymaga kilku rzeczy:"], "lista": [
                "{t:web_galeria_titulo}: na przykład „Loteria świąteczna”.",
                "{t:web_galeria_organizacao}: stowarzyszenie, klasa albo parafia.",
                "{t:web_galeria_premios}: od 3 do 10 pól, zależnie od tego, co wybierzesz w {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: wybrana w kalendarzu albo wpisana ręcznie.",
                "Cena losu i numer licencji, jeśli chcesz je wydrukować.",
            ]},
            {"titulo": "Data, nagrody i litery", "paragrafos": [
                "Data może mieć format Twojego języka i kilka słów przed sobą, na przykład „Losowanie”. Wszystkie nagrody mają ten sam rozmiar pisma, który zmniejsza się, gdy jest ich dużo albo są długie, więc pisz krótko: „Koszyk świąteczny” czyta się lepiej niż zdanie. Teksty mogą być w alfabecie łacińskim, greckim lub cyrylicy, a także po chińsku, japońsku lub koreańsku. W hindi, arabskim albo hebrajskim pojawia się ostrzeżenie, bo wzory nie mają tych liter.",
                "Numer licencji jest opcjonalny i drukuje się małą czcionką. Strona go nie sprawdza: zapytaj lokalnego urzędu, co los musi zawierać.",
            ]},
            {"titulo": "Ile losów na arkusz", "paragrafos": [
                "W {t:web_galeria_tamanho} są trzy możliwości. Przy 5 na arkusz A4 każdy los ma około 189 × 54 mm, wygodnie na imię i telefon na losie. Przy 8 mają około 98 × 70 mm, a przy 10 około 98 × 56 mm, co oszczędza papier.",
                "Dla 500 losów: przy 5 na arkusz to 100 arkuszy, przy 8 to 63, a przy 10 to 50. Przy małej loterii różnica jest niewielka; przy dużej warto się nad tym zastanowić.",
                "Jeden szczegół przy 8 na arkusz: maksymalna liczba numerów w pliku musi być wielokrotnością 8, a zwykła wartość, 300, nią nie jest. Strona ostrzega i podpowiada 296.",
            ]},
            {"titulo": "Od wzoru do PDF", "paragrafos": [
                "Sprawdź podgląd i gdy będzie dobrze, kliknij {t:web_galeria_usar}. Wzór zostaje modelem, dokładnie jak po wgraniu własnego PDF. Dalej wybierasz {t:de} i {t:ate}, prefiks, jeśli sprzedajesz blokami, {t:web_marcas}, jeśli będziesz ciąć, nazwę plików i {t:gerar}.",
                "Jeśli zostawisz pola puste, strona zapyta, czy użyć tekstu przykładowego. Przeczytaj to pytanie uważnie: nikt nie chce drukować 500 losów z wymyślonymi nagrodami.",
                "Drukując, wybierz „Rozmiar rzeczywisty” albo 100 %. Losy, które będą nosić w kieszeniach, lepiej wytrzymają papier 160 g/m² niż zwykły; sprawdź, co przyjmuje Twoja drukarka.",
            ]},
            {"titulo": "Przykład od początku do końca", "paragrafos": [
                "Komitet festynu osiedlowego chce sprzedać 400 losów po 5 zł, z koszykiem, szynką i butelką wina jako nagrodami. Otwiera galerię, wybiera Arraial, wpisuje tytuł i nazwę komitetu, trzy nagrody, datę ostatniego dnia festynu i cenę. Zostaje przy 5 losach na arkusz.",
                "Po kliknięciu przycisku użycia wzoru podaje numery od 1 do 400, włącza znaczniki cięcia i nadaje plikom nazwę „Arraial”. Wychodzi 80 arkuszy w dwóch PDF-ach, pierwszy z 300 numerami, drugi ze 100, w ZIP-ie. Drukuje, tnie jeden arkusz naraz i rozdaje każdemu sprzedawcy bloki po 20 losów, zapisując na arkuszu kontrolnym, kto ma który blok.",
            ]},
            {"titulo": "Gdy galeria nie wystarczy", "paragrafos": [
                "Gotowe wzory pozwalają zmienić tekst, kolor numerów i dodać logo, ale nie przesuwać elementów. Jeśli tego potrzebujesz, użyj {editor:edytora} i narysuj własny los albo zrób go w ulubionym programie i wgraj PDF.",
                "Gdy losy będą gotowe, {cartaz:plakat} z tymi samymi nagrodami i datą pomoże je sprzedać.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numerowanie tysięcy losów bez kopiowania stron",
        "resumo": "Jak ponumerować 5000 losów lub więcej: osobne pliki, liczenie arkuszy, serie dla sprzedawców, cięcie, kontrola sprzedaży i drukarnia.",
        "seccoes": [
            {"titulo": "Problem dużych loterii", "paragrafos": [
                "Przy pięćdziesięciu losach numery można jeszcze wpisać ręcznie. Przy 5000 powielanie stron w programie graficznym i zmienianie numer po numerze zajmuje godziny, a wystarczy jedno rozproszenie, żeby powstały dwa identyczne losy. W dniu losowania dwóch właścicieli jednego numeru to najgorsze, co może się zdarzyć.",
                "Generator robi odwrotnie: rysuje los raz, a każdy numer wpisuje na swoje miejsce. Przyjmuje do {max_numeros} numerów na jedno zamówienie.",
            ]},
            {"titulo": "Przygotowanie zamówienia", "paragrafos": [
                "Na stronie {criar:do tworzenia losów} wgraj wzór w PDF i plik z cyframi albo wybierz wzór z galerii. Potem wpisz 1 w {t:de} i 5000 w {t:ate}. Sprawdź pole {t:algarismos}: przy 4 pierwszy los to 0001, a ostatni 5000. Jeśli chcesz pięć cyfr na każdym losie, wpisz 5.",
                "Przed generowaniem podsumowanie pod polami mówi, ile będzie numerów, ile PDF-ów i ile arkuszy. To właśnie miejsce, żeby wyłapać dodatkowe zero.",
            ]},
            {"titulo": "Ile arkuszy i plików", "paragrafos": ["Liczba arkuszy zależy od tego, ile losów mieści się na każdym. Dla 5000 losów:"], "lista": [
                "5 na arkusz: 1000 arkuszy.",
                "8 na arkusz: 625 arkuszy.",
                "10 na arkusz: 500 arkuszy.",
            ]},
            {"titulo": "Dlaczego wychodzi kilka PDF-ów", "paragrafos": [
                "Domyślnie wybrane jest {t:modo_varios}, z maksymalnie 300 numerami na plik. Przy 5000 losach i 5 na arkusz wychodzi 17 plików: szesnaście po 300 numerów i ostatni z 200 końcowymi, od 4801 do 5000. Numeracja trwa dalej z jednego pliku do następnego, a wszystko pobiera się w ZIP-ie.",
                "Małe pliki są wygodne: jeden dajesz każdemu wolontariuszowi, drukujesz ponownie tylko ten, który się zaciął w drukarce, i otwierasz każdy bez czekania. Jeśli drukarnia woli jeden dokument, wybierz {t:modo_unico}. Maksimum na plik musi być wielokrotnością losów na arkusz; jeśli nie jest, strona powie o tym i podpowie wartość.",
                "Co do czasu: w naszych pomiarach, na obecnym hostingu, 5000 numerów było gotowych w około dziesięć sekund. Może zająć dłużej, bo serwer wykonuje jedną generację naraz i ktoś może być przed Tobą.",
            ]},
            {"titulo": "Serie dla kilku sprzedawców", "paragrafos": [
                "W {t:web_prefixos} wpisz na przykład A-, B-, C-. Każda seria powtarza zakres i ma własne PDF-y: A-0001, B-0001, C-0001. Uważaj na rachunki: trzy serie po 1 do 1000 to 3000 losów. Prefiks przyjmuje litery, spację, kropkę, myślnik i ukośnik, do 6 znaków, bez cyfr.",
                "Jeśli wolisz jedną ciągłą numerację, nie używaj prefiksu i rozdawaj zakresy: 1 do 100 jednej osobie, 101 do 200 następnej. Losowanie potem jest łatwiejsze.",
            ]},
            {"titulo": "Ciąć bez mieszania", "paragrafos": [
                "Włącz {t:web_marcas}, jeśli wzór to jeden los: generator rozsuwa losy i rysuje krótkie kreski na marginesach do gilotyny. Potrzebny jest margines co najmniej 3 mm.",
                "Numery idą w kolejności czytania każdego arkusza: pierwszy ma 0001 do 0005, drugi 0006 do 0010. Jeśli odetniesz cały stos naraz, każda kupka będzie miała numery co pięć. Żeby mieć kolejne bloki, tnij jeden arkusz naraz albo uwzględnij czas na ułożenie kupek po kolei.",
            ]},
            {"titulo": "Jeden arkusz testowy oszczędzi ryzy", "paragrafos": [
                "Zanim wydrukujesz setki arkuszy, wydrukuj pierwszy i ostatni. Zmierz los, wytnij go, przeczytaj numer na odcinku i na głównej części i sprawdź, czy drukarka nie obcięła czegoś przy krawędzi. Potwierdź też, że ostatni plik kończy się na numerze, o który prosiłeś.",
                "Zachowaj ZIP do losowania. Jeśli paczka zamoknie albo zginie, drukujesz ponownie tylko plik z tym zakresem, bez generowania wszystkiego od nowa i bez tworzenia powtórzonych numerów.",
            ]},
            {"titulo": "Kontrola i drukarnia", "paragrafos": [
                "Pobierz listę przez {t:web_exportar_csv} i {t:web_folha_controlo}, która mieści 36 losów na stronie. Przy seriach i pominiętych numerach oba wykazy idą za tym samym zamówieniem.",
                "Jeśli to dla drukarni, przycisk {t:web_ficha_descarregar} tworzy podsumowanie zamówienia do wypełnienia i wysłania razem z PDF-ami. Numeracja jest już w środku: napisz, żeby nie numerowali ponownie. Poproś o próbny wydruk i sprawdź, czy drukują w 100 %.",
                "Jeśli generujesz wiele zestawów z własnego programu, możesz użyć {api:publicznego API}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Loteria z logo i kolorami Twojego klubu",
        "resumo": "Umieść logo na każdym losie, zmień kolor numerów i odróżniaj serie kolorem. Działa z wzorami z Canvy, galerii i edytora.",
        "seccoes": [
            {"titulo": "Dlaczego warto", "paragrafos": [
                "W małym mieście w tym samym tygodniu może krążyć trzy loterie. Los z herbem klubu i kolorami domu rozpoznaje się, zanim ktokolwiek przeczyta numer, i kupujący bardziej mu ufa.",
                "Nie musisz na to przerabiać projektu. Generator nakłada kolor i logo na Twój gotowy wzór, bez ruszania położenia numerów. Wzór może pochodzić z Canvy, z galerii albo z {editor:edytora}.",
            ]},
            {"titulo": "Kolor numerów", "paragrafos": [
                "W kroku z numerami jest pole {t:web_cor_numeros}. Wybierz kolor, a wszystkie numery wydrukują się w nim zamiast w oryginalnym. Działa z każdym wzorem, także z gotowymi arkuszami.",
                "Wybierz ciemny odcień. Żółty albo jasnopomarańczowy na białym tle źle się czyta, zwłaszcza wieczorem na imprezie. Jeśli kolor klubu jest jasny, użyj go w projekcie, a numery zostaw ciemne.",
            ]},
            {"titulo": "Logo", "paragrafos": [
                "Pole {t:web_logotipo} pojawia się, gdy wzór to jeden los powtarzany na arkuszu. Tak jest z wzorami z galerii, z edytora i z wielu plików z Canvy. Przyjmuje PNG lub JPG do 2 MB; PNG zachowuje przezroczystość, więc odznaka bez tła wygląda lepiej.",
                "W {t:web_logo_posicao} opcja {t:web_precario_auto} szuka miejsca, w którym odznaka nie zasłania numeru; możesz też wybrać róg. Rozmiar ustawisz w {t:web_logo_tamanho}, między 10 % a 40 % wysokości losu. Logo pojawia się na każdym losie, nie tylko na pierwszym.",
                "Jeśli Twój PDF ma już kilka losów na stronie, pole się nie pojawia. Wtedy umieść herb we wzorze przed eksportem albo wyeksportuj jeden los i pozwól generatorowi złożyć arkusz.",
            ]},
            {"titulo": "Kolory według serii", "paragrafos": [
                "Jeśli sprzedajesz różne bloki, wpisz prefiksy w {t:web_prefixos}, na przykład A-, B-, i włącz {t:web_cor_serie}. Każda seria dostaje swój kolor w prefiksie i w cyfrach. Wtedy kolor serii ma pierwszeństwo przed kolorem numerów.",
                "To przydatne, by odróżnić losy dla dorosłych i dzieci, dwie sekcje klubu albo dwa losowania tego samego dnia. Kto stoi przy stoisku, od razu widzi, z której serii jest odcinek w jego ręku.",
            ]},
            {"titulo": "Zobacz przed drukiem", "paragrafos": [
                "Klikaj {t:previa} po każdej zmianie. Sprawdź, czy herb nie zasłania numeru, ceny ani daty. Jeśli coś zasłoni numer, strona ostrzeże; przesuń go w inny róg albo zmniejsz. Mały obrazek rozciągnięty na całą stronę rozmywa się na papierze, więc użyj oryginalnego pliku, a nie zrzutu ekranu z sieci społecznościowej.",
                "Jeśli będziesz drukować czarno-biało, wyobraź sobie wynik: dwa różne kolory mogą dać ten sam szary. Wtedy polegaj na prefiksie, a nie na kolorze, żeby odróżnić serie.",
            ]},
            {"titulo": "Trzy przykłady", "paragrafos": [
                "Klub piłkarski w niebieskich koszulkach wybiera jasny wzór z galerii, ciemnoniebieskie numery i herb w prawym górnym rogu. To 800 losów, 160 arkuszy po 5 na arkusz, wszystkie z tym samym wyglądem.",
                "Szkoła sprzedaje losy na festyn i na wycieczkę maturzystów. Używa tego samego wzoru, prefiksów F- i P-, koloru dla każdej serii i logo stowarzyszenia rodziców. Przy stoisku nikt nie myli bloków, a pieniądze każdej części liczy się osobno.",
                "Parafia ma już wzór zrobiony w Canvie, z witrażem kościoła. Nie chce nic zmieniać w projekcie: wybiera tylko ciemną czerwień dla numerów, taką jak w tytule, i generuje.",
            ]},
            {"titulo": "Co zostaje zapisane", "paragrafos": [
                "Logo służy do generowania i podlega tym samym zasadom co inne pliki sesji: znika z serwera po {t:limpar} albo po {min} minutach bez aktywności. Skopiowany link przenosi wybrany kolor, ale nigdy logo.",
                "Jest też opcjonalne pole {t:web_assinatura}, wyłączone domyślnie. Jeśli chcesz los tylko z nazwą klubu, zostaw je wyłączone.",
                "Żeby ogłosić loterię tym samym obrazem, zrób {cartaz:plakat} i użyj tam też herbu, żeby ludzie od razu go rozpoznali. Potem {criar:wygeneruj losy}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Jaką cenę ustalić dla losu? Policz najpierw",
        "resumo": "Policz przychód, zysk i liczbę losów potrzebną do pokrycia kosztów przed drukiem, z przykładami i zapasem na losy, które się nie sprzedadzą.",
        "seccoes": [
            {"titulo": "Pytanie, które się pomija", "paragrafos": [
                "Wybiera się nagrodę, mówi się „sprzedajemy po 10 zł” i drukuje losy. Dopiero na końcu okazuje się, że trzeba było sprzedać prawie wszystkie, żeby zapłacić za nagrodę. {calculadora:Kalkulator} odpowiada wcześniej: ile losów musisz sprzedać, żeby nie stracić pieniędzy i ile zostanie, jeśli pójdzie dobrze.",
                "Wszystko liczy się w Twojej przeglądarce. Żadna z tych wartości nie jest wysyłana na serwer, a walutę możesz wybrać.",
            ]},
            {"titulo": "Co wypełnić", "paragrafos": ["Są pięć pól:"], "lista": [
                "{t:web_calc_custo_premios}: ile zapłacisz za nagrody. Nagrody ofiarowane liczą się jako zero.",
                "{t:web_calc_outros_custos}: druk, papier, zgoda, wynajem stoiska.",
                "{t:web_calc_preco_bilhete}: cena, którą myślisz ustalić.",
                "{t:web_calc_n_bilhetes}: ile losów wystawisz na sprzedaż.",
                "{t:web_calc_percentagem}: jaką część spodziewasz się sprzedać.",
            ]},
            {"titulo": "Przykład z rachunkami", "paragrafos": [
                "Stowarzyszenie wydaje 1250 zł na nagrody i 250 zł na druk i zgodę. Planuje 500 losów po 10 zł. Koszty to 1500 zł. Gdy sprzeda się wszystko, przychód wynosi 5000 zł, a zysk 3500 zł. Żeby pokryć koszty, wystarczy 150 losów.",
                "Teraz wersja ostrożna. Jeśli sprzedasz 70 %, to 350 losów, 3500 zł przychodu i 2000 zł zysku. Tę liczbę warto brać pod uwagę, gdy coś obiecujesz, jak nowy sprzęt albo wycieczkę. Reszta to bonus.",
            ]},
            {"titulo": "Kiedy rachunki się nie zgadzają", "paragrafos": [
                "Inna sytuacja: nagrody za 3000 zł, 250 zł innych kosztów i 500 losów po 5 zł. Gdy sprzeda się wszystko, wpływa 2500 zł, a wydatki wynoszą 3250 zł. Kalkulator ostrzega, że to strata, zamiast pozwolić, by ujemna liczba przeszła niezauważona. Żeby pokryć koszty, potrzeba 650 losów, czyli więcej niż jest.",
                "Są trzy wyjścia: podnieść cenę do 10 zł (wystarczy 325 losów), obniżyć koszt nagród albo poprosić lokalne sklepy, żeby je ofiarowały. Spróbuj każdego; wyniki zmieniają się, gdy piszesz.",
            ]},
            {"titulo": "Wybór ceny", "paragrafos": [
                "Właściwa cena to taka, jaką ludzie w danym miejscu zapłacą bez namysłu. Pięć złotych sprzedaje się szybko, ale wymaga dużo ludzi. Dwadzieścia pięć złotych wymaga nagrody, którą widać. Pomyśl też o reszcie: okrągłe ceny oszczędzają zamieszania przy stoisku.",
                "Co do liczby losów, licz sprzedawców i czas. Dziesięć osób, które sprzedadzą po 40 losów, to 400, a nie 2000. Drukowanie za dużo kosztuje papier i daje więcej numerów bez właściciela w losowaniu.",
            ]},
            {"titulo": "Koszty, o których się zapomina", "paragrafos": [
                "Rachunki prawie zawsze chybiają w dół. Oprócz nagród pomyśl o papierze i tuszu albo o fakturze drukarni, o zgodzie, jeśli jest wymagana, i o wszelkich opłatach za płatności, z których korzystasz. Zsumuj to wszystko w {t:web_calc_outros_custos}.",
                "Nagroda ofiarowana nie kosztuje pieniędzy, ale ustal, kto ją przekaże i do kiedy. Jeśli darowizna nie dojdzie, stowarzyszenie musi ją kupić, więc zrób drugi rachunek z tą kwotą.",
                "Porównaj też scenariusze, zanim zdecydujesz. Przy kosztach 1500 zł z przykładu 500 losów po 5 zł sprzedanych w 70 % zostawia 250 zł. Po 10 zł, przy tym samym udziale, zostawia 2000 zł. Jeśli myślisz, że po 10 zł sprzeda się tylko połowa, zostanie 1000 zł, czyli cztery razy więcej niż przy 5 zł.",
            ]},
            {"titulo": "Po sprzedaży: sprawdź pieniądze", "paragrafos": [
                "Na tej samej stronie sekcja {t:web_reconciliar_titulo} porównuje pieniądze oddane z oczekiwanymi. Wpisz cenę, ile losów sprzedała dana osoba i ile oddała. Jeśli sprzedała 40 po 10 zł, oczekujesz 400 zł; jeśli oddała 380 zł, brakuje 20 zł.",
                "Robienie tego sprzedawca po sprzedawcy, w chwili oddania, oszczędza szukania różnicy na końcu, gdy nikt już nie pamięta.",
            ]},
            {"titulo": "Od kalkulatora do losów", "paragrafos": [
                "Gdy liczby mają sens, przycisk tworzenia losów prowadzi do {criar:generatora} z gotowym zakresem. Tam, jeśli wypełnisz {t:web_preco_cada}, znów zobaczysz, ile przyniesie loteria.",
                "Kalkulator nie uwzględnia podatków i nie zna przepisów Twojej okolicy. Przy dużej loterii porozmawiaj z osobą prowadzącą księgowość stowarzyszenia i sprawdź zgodę u lokalnego urzędu.",
                "Zapisz wartości, których użyłeś, razem z protokołem albo rozliczeniem. W następnym roku będziesz wiedzieć, ile wydałeś, ile losów wystawiono i ile sprzedano naprawdę, a procent przestanie być zgadywaniem. Jeśli w pierwszym roku sprzedano 310 z 500, zacznij drugi od 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Kod QR weryfikacyjny na każdym losie",
        "resumo": "Co potwierdza kod QR generatora, gdy się go odczyta, czego nie potwierdza, jak go włączyć i jak uniknąć sporów przy wejściu i na losowaniu.",
        "seccoes": [
            {"titulo": "Co to jest", "paragrafos": [
                "Generator może umieścić kod QR w rogu każdego losu. Każdy kod jest inny i podpisany: łączy loterię, serię i numer. Kto odczyta go aparatem telefonu, otwiera prostą stronę, która pokazuje, do której loterii i numeru należy, i czy kod jest ważny.",
                "Jeśli ktoś wymyśli numer albo zmieni zawartość kodu, podpis się nie zgadza i strona pokazuje, że kod jest nieważny albo został zmieniony. Nie potrzeba żadnej aplikacji ani specjalnego sprzętu.",
            ]},
            {"titulo": "Czego nie potwierdza", "paragrafos": [
                "Warto być jasnym wobec wszystkich. Strona nie mówi, że los został opłacony ani że wygrał: to nadal sprawa organizatora. Los skopiowany albo wykonany ponownie przez kogoś innego pokazuje ten sam kod, więc sam QR nie rozstrzyga, kto ma rację.",
                "W razie wątpliwości rozstrzyga odcinek i lista sprzedaży: kto dostał ten numer, kiedy zapłacił i komu. QR pomaga potwierdzić dane losu, ale nie zastępuje tego zapisu.",
            ]},
            {"titulo": "Jak włączyć", "paragrafos": [
                "Na stronie {criar:do tworzenia losów} wybierz wzór i numery jak zwykle. Jeśli wzór to jeden los powtarzany na arkuszu, wśród opcji pojawia się pole {t:web_qr}. Zaznacz je. W {t:web_qr_posicao} opcja {t:web_precario_auto} omija numery; możesz też wybrać róg i zmienić {t:web_qr_tamanho}. Zawsze sprawdzaj podgląd, żeby kod niczego ważnego nie zasłonił.",
                "Ma własny limit: do {max_qr} numerów na zamówienie z kodami QR, mniej niż {max_numeros} bez nich. Jeśli pole się nie pojawia, to albo wzór ma już kilka losów na stronie, albo opcja nie jest włączona w usłudze.",
            ]},
            {"titulo": "Identyfikator loterii", "paragrafos": [
                "Po włączeniu QR pole {t:web_qr_id} wypełnia się ośmioma znakami. Pojawia się na stronie, którą otwiera kod, i odróżnia Twoją loterię od innych o tej samej nazwie: jest mnóstwo „Loterii świątecznych”.",
                "Podaj go na plakacie albo w mediach społecznościowych stowarzyszenia, żeby kupujący mogli porównać. Zgodność pokazuje tylko, że loteria jest ta sama, a nie że los jest prawdziwy. Zachowaj go też dla siebie: żeby przedrukować tę samą loterię, musisz użyć tego samego identyfikatora.",
            ]},
            {"titulo": "Testuj przed drukiem wszystkiego", "paragrafos": [
                "Wydrukuj arkusz w 100 % i odczytaj dwa albo trzy kody różnymi telefonami. Jeśli trudno je odczytać, powiększ QR albo przenieś go w jasne miejsce. Błyszczący papier i słabe światło utrudniają odczyt.",
                "Sprawdź, czy numer na stronie jest taki sam, jak wydrukowany na losie. To minutowy test, który wychwyci na przykład stary arkusz wymieszany z nowymi.",
            ]},
            {"titulo": "Jak używać w dniu imprezy", "paragrafos": [
                "Przy drzwiach, gdzie jest dużo ludzi, odczytuj kod z losów, które budzą wątpliwość, a nie ze wszystkich. Porównaj trzy rzeczy: nazwę loterii, identyfikator i numer. Potem poszukaj numeru na swoim arkuszu kontrolnym.",
                "Gdy wydajesz nagrodę, poproś o los, sprawdź pasujący odcinek i dopiero potem kod QR. Samo losowanie to {sorteio:strona losowania}. Jeśli dwa losy pojawią się z tym samym numerem, rozstrzyga zapis sprzedaży, a nie to, kto pierwszy pokaże kod.",
            ]},
            {"titulo": "Przedruk bez zamieszania", "paragrafos": [
                "Czasem brakuje bloku albo drukarka zepsuje arkusz. Wygeneruj ponownie tylko brakujący zakres, z tą samą nazwą plików, prefiksami i identyfikatorem. Wtedy strona, na którą wskazuje kod, nadal mówi to samo co losy już wydane.",
                "Zniszcz zepsute arkusze. Dwa identyczne losy w obiegu to dokładnie ta kłótnia, której chciałeś uniknąć, z kodem QR albo bez.",
            ]},
            {"titulo": "Czy na pewno potrzebujesz QR?", "paragrafos": [
                "Przy klasowej loterii 100 losów sprzedanych kolegom i rodzinie wystarczy odcinek. Kod QR ma sens, gdy losy przechodzą przez wiele rąk, są sprzedawane nieznajomym albo mają cenną nagrodę, i gdy ktoś je sprawdza przy drzwiach.",
                "Jeśli go używasz, wytłumacz sprzedawcom, co robi i czego nie robi. Wystarczy jedno zdanie: potwierdza dane losu, a nie płatność. Dzięki temu nikt nie obiecuje kupującemu więcej.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Losowanie, które każdy może sprawdzić",
        "resumo": "Jak losować numery loterii w sposób powtarzalny: publiczny kod z drand, pominięte numery, kilka nagród i link, dzięki któremu można sprawdzić wynik.",
        "seccoes": [
            {"titulo": "Dlaczego są podejrzenia", "paragrafos": [
                "Ktoś wyciąga kartkę z worka, wygrywa kuzyn skarbnika i nie każdy w to wierzy. Nawet gdy wszystko było uczciwie, ci, których nie było, nie mają jak tego sprawdzić. Rozwiązaniem nie jest prośba o zaufanie, tylko losowanie, które można powtórzyć.",
                "Strona {sorteio:losowania} działa właśnie tak. Wynik zależy tylko od czterech rzeczy: zakresu numerów, numerów pominiętych, liczby losowanych i publicznego kodu losowania. Przy tych samych danych zawsze wychodzą te same numery, na każdym telefonie. Obliczenie odbywa się w przeglądarce.",
            ]},
            {"titulo": "Publiczny kod losowania", "paragrafos": [
                "Ktoś, kto wybierałby kod dowolnie, mógłby próbować kilku, aż wyjdzie to, czego chce. Dlatego kod powinien być znany dopiero po zamknięciu sprzedaży i nikt nie może go kontrolować.",
                "Nasza sugestia to drand, publiczne źródło losowych liczb, które publikuje nową wartość w regularnych odstępach. Przycisk {t:web_sorteio_drand} wpisuje coś, co zaczyna się od „drand:”, z numerem rundy i jej wartością. Użycie przycisku łączy przeglądarkę z zewnętrzną usługą, która otrzymuje Twój adres IP.",
                "Ważne jest, żeby ogłosić to wcześniej: „losowanie odbędzie się w sobotę o 21:00, po zamknięciu sprzedaży, z użyciem drand”. Jeśli wpiszesz kod ręcznie, musi to być coś, czego nikt nie kontroluje.",
            ]},
            {"titulo": "Krok po kroku", "paragrafos": ["W przykładzie sprzedano numery od 1 do 500, z wyjątkiem kilku, i są trzy nagrody."], "lista": [
                "Wpisz 1 w {t:de} i 500 w {t:ate}.",
                "W {t:web_sorteio_quantos} wpisz 3.",
                "W {t:web_saltar} wpisz te, które się nie sprzedały, na przykład 13, 100-110.",
                "Pokaż tę listę uczestnikom przed pobraniem kodu.",
                "O ogłoszonej godzinie kliknij {t:web_sorteio_drand}.",
                "Kliknij {t:web_sorteio_sortear} i odczytaj numery w kolejności, w jakiej wypadają.",
            ]},
            {"titulo": "Jedna nagroda naraz", "paragrafos": [
                "Jeśli chcesz zbudować napięcie i losować każdą nagrodę w innym momencie, zaznacz {t:web_sorteio_premios}. Każda nagroda dostaje wtedy swój kod i sprawdza się ją osobno. Przycisk {t:web_sorteio_ler_voz} odczytuje numer na głos, co pomaga w hałaśliwej sali.",
                "Jeśli loteria ma serie, jak A- i B-, uzgodnij wcześniej, czy każda ma własne losowanie. Strona losuje numery, nie litery.",
            ]},
            {"titulo": "Przykład ogłoszenia", "paragrafos": [
                "Umieść na plakacie i w mediach społecznościowych zdanie w tym stylu: „Sprzedaż kończy się w sobotę o 20:00. Losowanie o 21:00 w siedzibie, z kodem drand pobranym w tym momencie. Numery niesprzedane są pomijane, a lista zostaje wywieszona wcześniej.” Wszystko jest uzgodnione przed wyłonieniem zwycięzcy, i to daje wynikowi siłę.",
            ]},
            {"titulo": "Czego to losowanie nie robi", "paragrafos": [
                "Strona, która losuje numery, nie daje loterii mocy prawnej i nie zastępuje zgody. Tam, gdzie zgoda jest wymagana, organ, który ją wydaje, może żądać innej metody losowania albo obecności świadków. Uzgodnij metodę z nim przed sprzedażą.",
                "Nie wie też, kto co kupił. Wchodzą numery, wychodzą numery. Lista tego, kto zapłacił, nadal jest Twoja: na arkuszu kontrolnym albo w CSV. Przed wydaniem nagrody porównaj odcinek z numerem.",
            ]},
            {"titulo": "Udostępnij i sprawdź", "paragrafos": [
                "Po losowaniu skopiuj lub udostępnij link przez {t:web_sorteio_partilhar}. Kto go otworzy, zobaczy te same dane i ten sam wynik, nawet jeśli nie było go na sali. Opublikuj też zakres, listę pominiętych numerów i kod.",
                "Kto chce pójść dalej, może sprawdzić na drand wartość tej rundy i powtórzyć obliczenie metodą opisaną na samej stronie, bez potrzeby korzystania z tej strony.",
                "Na uroczystość możesz też pobrać {t:web_cartao_titulo} z nagrodą i wylosowanym numerem, do pokazania na scenie.",
            ]},
            {"titulo": "Co powiedzieć na sali", "paragrafos": [
                "Wyjaśnij losowanie w trzech zdaniach, zanim naciśniesz przycisk: to są sprzedane numery, kod pochodzi ze źródła, którego nikt z organizatorów nie kontroluje, i każdy może powtórzyć losowanie w domu, używając linku. Potem wyświetl ekran albo pokaż telefon osobom obok.",
                "Nie losuj ponownie, bo zwycięzcy nie ma na miejscu. Obowiązuje to, co wypadło. Zapisz w regulaminie, przed sprzedażą, co się dzieje z nagrodą, której nikt nie odbierze, i do kiedy można ją odebrać. Nie masz jeszcze losów? {criar:Utwórz je tutaj}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Generator losów bez konta: co zostaje zapisane",
        "resumo": "Bez rejestracji i hasła. Dowiedz się, co dzieje się z wzorem, plikami PDF i tym, co zostaje w przeglądarce, i jak wszystko wyczyścić na końcu.",
        "seccoes": [
            {"titulo": "Bez rejestracji", "paragrafos": [
                "Do tworzenia losów nie powinno być potrzebne podawanie adresu e-mail. W generatorze nie ma kont ani haseł: otwierasz stronę, wgrywasz pliki, wybierasz numery i pobierasz. Szkoła, stowarzyszenie czy drukarnia korzystają z niego tak samo.",
                "Brak konta ma konsekwencję, o której warto wiedzieć: na stronie nie ma Twojego archiwum. PDF, który pobrałeś, jest Twoją kopią. Zachowaj go.",
            ]},
            {"titulo": "Co dzieje się z Twoimi plikami", "paragrafos": [
                "Wzór i cyfry trafiają do tymczasowej sesji na serwerze, bo tam powstają PDF-y. Są usuwane po {min} minutach bez aktywności albo od razu, gdy klikniesz {t:limpar}. Strona ostrzega, gdy sesja jest bliska wygaśnięcia, i pozwala kontynuować.",
                "Jeśli przypadkiem zamkniesz stronę i wrócisz krótko potem w tej samej przeglądarce, sesja może zostać wznowiona. Po upływie terminu wgraj pliki ponownie.",
            ]},
            {"titulo": "Wyczyść wszystko", "paragrafos": [
                "Przycisk {t:limpar} usuwa wzór, cyfry i wygenerowane pliki i resetuje pola. Usuwa też kopię cyfr zapisaną w przeglądarce. Używaj go na komputerze wspólnym, jak ten w urzędzie gminy, w bibliotece albo w szkole.",
                "Najpierw pobierz PDF-y. Po wyczyszczeniu nie da się ich odzyskać.",
            ]},
            {"titulo": "Co zostaje w Twojej przeglądarce", "paragrafos": [
                "Żeby nie powtarzać pracy, przeglądarka pamięta język, motyw, ostatnie wartości formularza i może zachować plik z cyframi. Nic z tego nie trafia na konto.",
                "Jeśli klikniesz {t:web_guardados_guardar}, wzór, cyfry i opcje zostaną zapisane pod nazwą w sekcji {t:web_guardados_titulo}, tylko w tej przeglądarce. Żeby przenieść je na inne urządzenie, możesz poprosić o kod: przenoszone są tylko nazwa i opcje, nigdy pliki, a kod działa 90 dni.",
                "Są dwa linki, które też coś zapisują. {t:web_copiar_ligacao} wkłada numery i opcje do samego adresu. Udostępnienie wzoru z {editor:edytora}, jeśli jest dostępne, przechowuje go 90 dni bez obrazków.",
            ]},
            {"titulo": "Co liczy strona", "paragrafos": [
                "Żeby wiedzieć, czy usługa jest używana, zlicza się: wizyty, generowania, pobrania, język, motyw, typ ekranu i kod kraju. Polityka mówi, że adresów IP, nazw plików ani ich zawartości nie zapisuje się. Adres IP jest używany w pamięci przez chwilę, żeby ograniczać zapytania i blokować nadużycia, a dostawca hostingu może go zapisać w swoich logach technicznych.",
                "Wiążącym tekstem jest {privacidade:polityka prywatności}. Przeczytaj ją, zwłaszcza jeśli reprezentujesz szkołę albo instytucję z własnymi zasadami dotyczącymi danych.",
                "W artykułach bloga obraz wideo pochodzi z tej strony. Odtwarzacz YouTube otwiera się dopiero po kliknięciu, a od tej chwili Twoja przeglądarka łączy się z YouTube.",
            ]},
            {"titulo": "Praca w zespole", "paragrafos": [
                "Bez kont udostępnia się przez pliki. Kto przygotowuje loterię, wysyła PDF temu, kto drukuje, a listę CSV temu, kto rejestruje sprzedaż. Żeby ktoś inny powtórzył pracę, dołącz wzór, plik z cyframi i skopiowany link, który zawiera numery i opcje.",
                "Każda karta przeglądarki ma własną sesję, więc możesz przygotować dwie różne loterie obok siebie i żadna nie zastąpi drugiej.",
            ]},
            {"titulo": "Limity", "paragrafos": [
                "Bezpłatne i bez konta nie znaczy bez ograniczeń. Każdy plik może mieć do {upload_mb} MB, każde zamówienie do {max_numeros} numerów, jest limit zapytań na minutę, a serwer wykonuje jedną generację naraz. Przy zwykłej loterii prawie tego nie zauważysz.",
                "Jeśli martwią Cię dane kupujących, pamiętaj, że generator ich nie pyta. Lista imion i kontaktów jest Twoja: zostaje w CSV albo na papierze. Obchodź się z nią ostrożnie, zbieraj tylko to, czego potrzebujesz, i niszcz, gdy przestanie być potrzebna.",
                "Gdy będziesz gotowy, {criar:zacznij tutaj}. Jeśli masz pytania, są {faq:najczęściej zadawane pytania}.",
            ]},
            {"titulo": "Rutyna dla wspólnego komputera", "paragrafos": [
                "W biurze stowarzyszenia ten sam komputer służy kilku osobom. Krótka rutyna zapobiega temu, by praca jednej osoby pojawiła się u następnej:",
            ], "lista": [
                "Wygeneruj PDF-y i pobierz ZIP.",
                "Skopiuj pliki na pendrive albo wyślij je osobie, która będzie drukować.",
                "Kliknij {t:limpar}.",
                "Usuń ZIP z folderu pobrań, bo należy on do komputera, a nie do strony.",
            ]},
        ],
    },
}
