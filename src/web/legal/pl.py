"""Regulamin, prywatność i kontakt po polsku: tłumaczenie `pt.py` (te same strony, sekcje, akapity i {znaczniki}). Bez weryfikacji przez native speakerów; obowiązuje wersja portugalska."""
FRASES = {
    "responsavel_com": "Serwis prowadzi {nome}.",
    "responsavel_sem": "Serwis prowadzi jego autor, osoba, która udostępnia go w internecie.",
    "contacto_com": "Możesz się z nami skontaktować pod adresem {email}.",
    "contacto_sem": "Na razie nie ma publicznego kontaktu.",
    "contacto_pagina_com": "W razie pytań, błędów lub sugestii napisz na {email}. Reprezentujesz stowarzyszenie, urząd gminy lub drukarnię? Napisz do nas również.",
    "contacto_pagina_sem": "Na razie nie ma publicznego kontaktu. Możesz zostawić komentarz na stronie; komentarze są publiczne, więc nie wpisuj tam danych kontaktowych.",
    "atualizado": "1 stycznia 2027",
}

AVISO = ("Wersja tymczasowa, do sprawdzenia z pomocą prawną. Jeśli coś tutaj różni się od tego, co robi serwis, poproś nas o poprawkę. "
         "To tłumaczenie bez weryfikacji przez native speakerów: w razie różnic obowiązuje wersja portugalska.")

TEXTOS = {
    "termos": {
        "titulo": "Regulamin korzystania",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Czym jest ten serwis",
             "paragrafos": ["Generator losów tworzy ponumerowane losy i inne materiały na festyny i zbiórki, takie jak cenniki, bony, etykiety, plakaty i kalendarze. Ma też stronę do losowania liczb. Nie sprzedaje losów, nie przyjmuje pieniędzy z loterii i nie przechowuje list uczestników. Losowanie samo w sobie nie ma skutku prawnego.",
                            "{responsavel}"]},
            {"titulo": "Organizator loterii za nią odpowiada",
             "paragrafos": ["Loterie, tombole i losowania podlegają przepisom prawa (na przykład zezwoleniom urzędu gminy i zasadom dla stowarzyszeń), które zależą od przypadku. "
                            "Organizator loterii jako jedyny odpowiada za przestrzeganie prawa, pobieranie opłat i wydanie nagród. Serwis nie udziela porad prawnych."]},
            {"titulo": "Dozwolone użycie",
             "paragrafos": ["Serwis jest bezpłatny i przeznaczony do rozsądnego użytku. Nie wolno go używać do tworzenia losów do oszustw ani do przeciążania serwera: obowiązują limity rozmiaru plików, "
                            "liczby numerów w zamówieniu ({max_numeros}) i zamówień na minutę, a generowanie odbywa się po jednym naraz."]},
            {"titulo": "Twoje pliki",
             "paragrafos": ["Szablon i cyfry służą tylko do wygenerowania Twoich losów i są usuwane z serwera po {validade} minutach bez aktywności lub po kliknięciu „Wyczyść wszystko”. "
                            "Nie używamy ich do niczego innego. Pozostają Twoje: musisz tylko mieć prawo do używania tego, co wgrywasz (obrazów, czcionek, logo)."]},
            {"titulo": "Brak gwarancji",
             "paragrafos": ["Serwis jest udostępniany „tak, jak jest”, bez gwarancji stałej dostępności ani braku błędów. Zawsze sprawdź pliki PDF przed drukiem (serwis weryfikuje "
                            "wygenerowane numery, ale ostateczna kontrola należy do Ciebie). W zakresie dozwolonym prawem nie odpowiadamy za straty związane z korzystaniem z serwisu."]},
            {"titulo": "Zmiany",
             "paragrafos": ["Regulamin może się zmieniać; data ostatniej aktualizacji to {atualizado}. Jeśli serwis kiedyś stanie się płatny, zostanie to jasno powiedziane przed pobraniem opłat."]},
            {"titulo": "Kontakt", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Polityka prywatności",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Podsumowanie",
             "paragrafos": ["Nie ma kont, reklam ani narzędzi śledzących osób trzecich. Twoje pliki są usuwane z serwera w ciągu {validade} minut. "
                            "Statystyki użycia to tylko zbiorcze liczby."]},
            {"titulo": "Jakie dane przetwarzamy",
             "paragrafos": ["Pliki, które wgrywasz (szablon i cyfry), są przetwarzane tylko do wygenerowania losów, leżą w tymczasowym folderze na serwerze i są usuwane po {validade} minutach "
                            "bez aktywności lub po kliknięciu „Wyczyść wszystko”."
                            " Teksty wpisywane na losach, np. ten na odwrocie, służą tylko do utworzenia plików PDF i są usuwane razem z nimi; nie trafiają do statystyk ani do dzienników, a tekst z odwrotu nie jest też zawarty w kodzie dla innego urządzenia."
                            " Jeśli umieścisz inny tekst na każdym losie (na przykład nazwiska gości), wybrana kolumna trafia na serwer tylko po to, by zrobić podgląd i PDF. Jest przetwarzana w pamięci i po wysłaniu odpowiedzi nie jest przechowywana: ani na dysku, ani w dziennikach, statystykach czy komunikatach o błędach.",
                            "Aby wiedzieć, jak serwis jest używany, zapisujemy liczniki: ile wizyt, generowań i pobrań, wybrany język i motyw oraz typ ekranu. "
                            "Zapisujemy też kraj wizyty (tylko kod, np. «PT»), który sieć hostingu ustala na podstawie adresu IP; samego IP nie przechowujemy. Nigdy nie zapisujemy adresów IP, nazw plików, zawartości plików ani pełnego identyfikatora przeglądarki.",
                            "Adres IP jest używany tylko w pamięci, przez chwilę, do ograniczenia liczby zamówień na minutę i nie jest przez nas przechowywany. Dostawca hostingu "
                            "(Render, we Frankfurcie, w Unii Europejskiej) może zapisywać adresy IP w swoich dziennikach technicznych.",
                            "Przy identyfikatorach, dyplomach i wizytówkach lista nazwisk i teksty trafiają na serwer tylko po to, by zrobić PDF, i nie są zapisywane. W statystykach jest tylko wybrany wzór i przedział liczby nazwisk."]},
            {"titulo": "W Twojej przeglądarce",
             "paragrafos": ["W Twojej przeglądarce (pamięć lokalna) zapisujemy Twoje preferencje: język, motyw, tryb jasny lub ciemny i ostatnie wartości formularza. "
                            "Aby nie powtarzać pracy z roku na rok, plik z cyframi może też zostać w Twojej przeglądarce (nigdy na naszym serwerze); „Wyczyść wszystko” go usuwa. "
                            "Nie używamy plików cookie reklamowych ani śledzących.",
                            "Losowania wykonane na stronie losowania (data, tytuł, wylosowane numery i link) są zapisywane na liście w przeglądarce, tylko na tym urządzeniu i bez imion kupujących; na tej stronie można usunąć każde z nich lub wszystkie.",
                            "Filmy na blogu są na YouTube, należącym do Google. Odtwarzacz otwiera się dopiero po kliknięciu w film; od tego momentu YouTube otrzymuje Twój adres IP i stosuje własne zasady prywatności."]},
            {"titulo": '„Moje zapisane”',
             "paragrafos": ['Przycisk „Zapisz na następny raz” zapisuje szablon, cyfry i opcje, pod wybraną nazwą, wyłącznie w pana/pani własnej przeglądarce; nigdy nie trafiają na nasz serwer i można je usunąć w dowolnej chwili w tym samym oknie.',
                            'Jeśli poprosi pan/pani o kod, aby użyć tego samego zapisu na innym urządzeniu, na serwerze zostają tylko opcje i nadana nazwa (nigdy pliki), przez 90 dni; po tym czasie kod sam przestaje działać.']},
            {"titulo": "Podstawa prawna i przechowywanie",
             "paragrafos": ["Przetwarzamy te dane na podstawie prawnie uzasadnionego interesu w świadczeniu usługi i jej zabezpieczeniu (RODO, art. 6 ust. 1 lit. f). Pliki żyją minuty; "
                            "zbiorcze liczniki nikogo nie identyfikują."]},
            {"titulo": "Tablica numerów",
             "paragrafos": ["Na stronie „Tablica numerów” zajęte numery, wpisane imiona i nazwa loterii są zapisywane tylko w Twojej przeglądarce (pamięć lokalna), dopóki nie klikniesz „Usuń wszystko” lub nie wyczyścisz danych tej strony; niektóre przeglądarki same je usuwają po pewnym czasie bez odwiedzin. Nie wysyłamy ich na nasz serwer i nie trafiają do statystyk.",
                            "Imiona opuszczają stronę tylko wtedy, gdy je zabierasz: w pliku lub na liście, które zapiszesz, albo na obrazie, jeśli zechcesz je pokazać. Do losowania przechodzą tylko numery. To dane innych osób: organizator loterii powinien przechowywać je tylko tak długo, jak trzeba, i pokazywać tylko tym, którzy mogą je zobaczyć."]},
            {"titulo": "Karty do bingo",
             "paragrafos": ["Na stronie „Karty do bingo” słowa i nazwa imprezy są wysyłane na serwer tylko po to, by zrobić PDF, i nie są tam zapisywane. Do statystyk trafia jedynie rodzaj bingo i przybliżona liczba kart (przedział). Wybory, słowa i to, co już wylosowano, zostają w przeglądarce (pamięć lokalna), aby gra nie przepadła, dopóki nie naciśniesz „Zacznij od nowa” lub nie usuniesz danych tej witryny."]},
            {"titulo": "Listy na imprezę",
             "paragrafos": ["Na listach na imprezę (obecność, zadania i kto co przynosi) to, co wpiszesz, trafia na serwer tylko po to, by zrobić PDF, i nie jest zapisywane. Do statystyk liczy się tylko wybrana lista i to, czy była pusta."]},
            {"titulo": "Plan stołów",
             "paragrafos": ["Na stronie „Plan stołów” wklejone imiona, nazwa kolacji i stoły są zapisywane tylko w Twojej przeglądarce (pamięć lokalna), dopóki nie naciśniesz „Usuń wszystko” lub nie wyczyścisz danych tej witryny. Nie wysyłamy ich na nasz serwer i nie trafiają do statystyk. Imiona opuszczają przeglądarkę tylko wtedy, gdy je wydrukujesz. To dane innych osób: przechowuj je tylko tak długo, jak to potrzebne."]},
            {"titulo": "Twoje prawa",
             "paragrafos": ["Masz prawo dostępu, sprostowania, usunięcia i sprzeciwu oraz prawo wniesienia skargi do organu ochrony danych (w Portugalii CNPD, cnpd.pt). "
                            "Ponieważ nie przechowujemy danych, które Cię identyfikują, w praktyce jest mało do wglądu lub usunięcia; w razie wątpliwości skontaktuj się z nami."]},
            {"titulo": "Kto odpowiada", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Aktualizacja", "paragrafos": ["Ostatnia aktualizacja: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Kontakt",
        "aviso": "",
        "seccoes": [
            {"titulo": "Napisz do nas",
             "paragrafos": ["{contacto_pagina}",
                            "Jeśli znajdziesz błąd, napisz, co zrobiłeś i czego oczekiwałeś; nie wysyłaj szablonu, jeśli zawiera dane osobowe."]},
        ],
    },
}
