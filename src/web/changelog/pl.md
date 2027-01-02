# Changelog (streszczenie po polsku)

Przetłumaczone streszczenie `../CHANGELOG.md`: te same wersje, sekcje i punkty, krótsze. Pełny tekst jest po portugalsku.

## 4.0.0 — 2026-12-19

- Teraz możesz [przeprowadzić losowanie](/sorteio), udostępnić wynik i pobrać kartę zwycięzcy.
- Teraz możesz [zrobić plakat na imprezę](/cartaz), w formacie A4, A3 lub A2.
- Teraz możesz [zaplanować kalendarz zajęć](/calendario-de-atividades), gotowy do druku.
- Teraz możesz [zapisać szablon i ustawienia pod nazwą](/criar), w „Moich zapisach”.
- Teraz możesz [wybrać projekt losu z galerii](/criar), bez otwierania Canvy.

### Nowości
- **[Przewodnik «rozwiązany przykład»](/exemplo-de-rifa-resolvido)**: nowa strona z pełnym, wymyślonym przypadkiem od początku do końca — szkolna loteria bożonarodzeniowa, z celem, ceną, nakładem, serią na klasę, trzema tygodniami sprzedaży i losowaniem, wszystko z konkretnymi liczbami.
- **[Przewodnik «loteria czy inny sposób»](/rifa-ou-outra-forma-de-angariar-fundos)**: nowa strona porównująca loterię z kiermaszem ciast, crowdfundingiem i dodatkową składką — pracę, zwrot i rozliczenie każdej metody.
- **Link promocyjny na stronie weryfikacji kodu QR**: strona potwierdzająca kod losu pokazuje teraz również link do strony, zapraszając do stworzenia własnej loterii za darmo.
- **Opcjonalny podpis na losie**: nowe pole wyboru (domyślnie wyłączone), które pokazuje adres strony w małej linijce u dołu każdego losu, aby ten, kto go sfotografuje lub zachowa, też znalazł generator.
- **Nowa strona główna**: `/` wyjaśnia teraz usługę; generator przenosi się na `/criar`, ze przekierowaniami ze starych linków.
- **Przeorganizowane górne menu** według kategorii (Twórz, Ucz się, Narzędzia), teraz na całą szerokość nagłówka.
- **Informacja o plikach cookie**: język, motyw i kontrast są teraz zapisywane w plikach cookie, z dyskretnym komunikatem za pierwszym razem.
- **Kalendarz aktywności**: nowe narzędzie do planowania kilku dni tygodnia, każdy z własną konfiguracją.
- **Numerowane etykiety z własnym szablonem**: rozmiar i format do wyboru, automatyczna numeracja.
- **Blog**: strona pod `/blog`, w 23 językach, z długim artykułem do każdego z dziewięciu filmów z kanału. Film łączy się z YouTube dopiero po kliknięciu w niego.
- **Plakat imprezy**: nowy generator w A4/A3/A2, z programem imprezy, własnym obrazem w tle i kodem QR (na przykład do cennika).
- **Odczytanie wylosowanego numeru na głos**: przycisk na stronie Losowania.
- **Karta zwycięzcy**: PDF z nagrodą, wylosowanym numerem i kodem QR do weryfikacji.
- **Karta zamówienia dla drukarni**: jednostronicowy PDF ze specyfikacją partii.
- **Gotowa wiadomość na WhatsApp** do kupującego, z numerem losu i godziną losowania.
- **Rozliczenie sprzedaży gotówkowej** w kalkulatorze rentowności.
- **Loteria z kilkoma nagrodami**, każda z własnym, weryfikowalnym kodem publicznym.
- **API: samoobsługowe dołączanie** do kluczy z małym limitem, bez kontaktu z właścicielem.
- **API: callback po zakończeniu partii**, zamiast tylko okresowego odpytywania.
- **API: okno żądań, klucz idempotencji, walidacja bez kosztu, bony i etykiety w partii**.
- **Strona promująca API** (`/api-publica`, w stopce), wyjaśniająca, do czego służy, i odsyłająca do dokumentacji Swagger, gdzie można już poprosić o klucz.
- **Moje zapisane**: nowy przycisk zapisuje szablon, plik z cyframi i wszystkie opcje pod wybraną nazwą do ponownego użycia później — wszystko zostaje w przeglądarce. Tylko jeśli poprosisz o kod (ważny 90 dni), aby przenieść opcje (nie pliki) na inne urządzenie, serwer przechowuje te opcje i nazwę.
- **Klucz API bez czekania na nikogo:** osoba prosząca o klucz dostaje kod i po zatwierdzeniu sama go odbiera, tylko raz. Bez konta i e-maila.
- **Poradniki z autorem i datą:** każdy poradnik podaje, kto go napisał i kiedy został zaktualizowany.
- **Panel właściciela:** liczba loterii według wielkości, roboty liczone osobno i ostrzeżenie o nieudanym generowaniu, nawet gdy baza danych nie działa.
- **Udostępnianie wyniku losowania:** jeden przycisk wysyła numery i link, aby każdy mógł je sprawdzić.
- **Kartka dla urzędu gminy:** przewodnik o losowaniu opisuje metodę na jednej kartce, do wydrukowania i dołączenia do wniosku o zezwolenie.
- **Ile losów mieści się na kartce A4:** przewodnik o liczbie losów ma tabelę z kilkoma rozmiarami.
- **Canva i Word:** najczęstsze pytania wyjaśniają, jak ponumerować losy zrobione w tych programach.
- **Edytor na telefonie:** lista pozwala wybrać dowolny element losu, bez trafiania w niego palcem na rysunku.
- **Mniejsze losy:** w galerii wybierz 5, 8 lub 10 losów na arkuszu A4 i od razu zobacz, ile arkuszy zużyjesz.
- **Cena i zezwolenie na losie:** dwa opcjonalne pola we wzorach z galerii. Numer zezwolenia drukuje się małą czcionką.
- **Ile uzbierasz:** wpisz cenę jednego losu i zobacz wynik, jeśli sprzedasz wszystkie.
- **Zacznij od wzoru:** na stronie głównej dotknij wzoru, aby otworzyć generator z już wybranym wzorem.
- **Identyfikator loterii w kodzie QR:** odróżnia Twoją loterię od innych o tej samej nazwie. Zachowaj go, aby wydrukować ponownie tę samą loterię.
- **Cytowanie komentarza:** komentując, możesz pozwolić nam go zacytować. To opcjonalne i domyślnie wyłączone.
- **Wzory losów do druku:** nowa strona z 25 wzorami według okazji; każdy otwiera generator z już wybranym wzorem.
- **Arkusz loterii na 100 numerów:** kartka A4 ze 100 polami, od 00 do 99 lub od 1 do 100, do ręcznego wpisywania imienia osoby, która bierze dany numer. Na końcu prowadzi do losowania.
- **Przewodnik dla drukarni:** strona dla tych, którzy drukują loterie dla klientów, od zamówienia po dostawę, połączona ze strony głównej, z API i z karty zamówienia.
- **Numerowanie według stosu:** potnij razem arkusze z każdego pliku PDF, a każdy stosik losów będzie od razu po kolei. Wybierasz to w „Kolejność numerów”.
- **Arkusz wydania bloczków:** podaj, ile losów ma bloczek, i pobierz PDF z wierszem na każdy bloczek oraz miejscem na sprzedawcę, datę, sprzedane, zwrócone i parafkę.
- **Losowanie tylko wśród sprzedanych losów:** w [losowaniu](/sorteio) otwórz listę losów albo wklej numery, a udział wezmą tylko one. Imiona nie opuszczają urządzenia, a kto dostanie link, może sprawdzić, której listy użyto.
- **Losowanie na pełnym ekranie:** do wyświetlenia na imprezie. W [losowaniu](/sorteio) tytuł, krótkie odliczanie i zwycięski numer wielkimi cyframi, jedna nagroda naraz.
- **Numerowanie co 2 i sufiks:** numeruj co 2, co 5 lub z innym krokiem i dodaj tekst po cyfrach (0001-A). Znajdziesz to w polach „Co ile numerować” i „Sufiks”.
- **[Identyfikatory, dyplomy i wizytówki](/crachas-e-certificados):** wklej listę nazwisk i pobierz jeden PDF A4; długie nazwiska się zmniejszają, a lista nie jest zapisywana.
- **Tablica wolnych i zajętych numerów:** na [tablicy](/quadro-de-numeros) zaznacz zajęte numery, udostępnij obraz z samymi numerami i na koniec losuj wśród zajętych. Imiona zostają na Twoim urządzeniu.
- **Tekst na odwrocie losu:** wpisz zasady, odbiór nagród lub dane kontaktowe w polu „Tekst na odwrocie”, a po każdym arkuszu PDF będzie zawierał jego odwrót, gotowy do druku dwustronnego.
- **Obraz z losowania:** w [losowaniu](/sorteio) utwórz kwadratowy lub pionowy obraz wyniku do mediów społecznościowych. Wykonane losowania są na liście tylko na tym urządzeniu.
- **Potwierdzenie losu jako obraz:** w wiadomości dla kupującego utwórz obraz z nazwą loterii, numerem i datą losowania do udostępnienia lub pobrania. Bez imienia kupującego i ceny, z informacją, że nie zastępuje losu w wersji papierowej.
- **Losowanie imion:** w [losowaniu](/sorteio) wklej listę imion i zakręć kołem, a przy długiej liście zobacz, jak imiona się przesuwają. Możesz usunąć już wylosowanych, a imiona nie opuszczają urządzenia bez Twojej prośby.
- **[Karty do bingo i losowanie](/cartoes-de-bingo):** karty z 75 lub 90 liczbami albo ze słowami, każda inna, w jednym pliku PDF. W dniu imprezy losuj na pełnym ekranie, z głosem, i sprawdź zwycięską kartę. Bez kwot pieniędzy.
- **Arkusze z perforacją:** wybierz format według wymiarów, wydrukuj stronę testową i skoryguj przesunięcie drukarki: każdy los trafia na swoją kartę.
- **Losowanie na Twojej stronie:** w [losowaniu](/sorteio) „Umieść na mojej stronie” daje kod HTML, który pokazuje wynik albo puste losowanie na stronie Twojej organizacji. Bez plików cookie i bez zapisywania czegokolwiek.
- **Kod kreskowy na losie:** numer w Code 128, który czytnik wpisze za Ciebie, na wzorach z galerii i numerowanych etykietach. Nie zastępuje kodu QR do weryfikacji.
- **Numerowane opaski:** numerowane etykiety mają rozmiar „Papierowa opaska” (19 × 256 mm, 10 na kartce A4), z pustym końcem na klej i dobrze widocznym numerem.
- **[Listy na imprezę](/folhas-de-organizacao):** wypełnij na ekranie lub wydrukuj puste listy obecności, zadań i „kto co przynosi” jako PDF A4.
- **Plan stołów:** w [planie stołów](/mapa-de-mesas) wklej imiona, rozsadź osoby i wydrukuj plan oraz listę. Ostrzega, gdy brakuje miejsc, a imiona zostają na Twoim urządzeniu.
- **Drużyny, pary i tajemniczy Mikołaj:** w [losowaniu](/sorteio) wklej imiona i utwórz drużyny lub pary albo zrób losowanie prezentów z regułami, kto kogo nie może wylosować. Każdy dostaje własny link, a imiona nie trafiają na nasz serwer.
- **Zaproszenie na telefon i kalendarz:** w [plakacie na imprezę](/cartaz) pobierz kwadratowy lub pionowy obrazek i plik do kalendarza Google, Apple lub Outlook.
- **Nazwisko na każdym losie:** otwórz arkusz w CSV i wybierz kolumnę oraz położenie: każdy wiersz to jeden los. Długie nazwiska się zmniejszają, nadmiar lub brak wierszy jest sygnalizowany, a lista nie jest zapisywana.
- W losowaniu można teraz pobrać dokładnie zapowiedzianą godzinę lub rundę drand, a wynik pokazuje rundę i czas.

### Ulepszono
- **Samouczek i Pomoc połączone** w jedną sekcję.
- **Panel administracyjny**: tabela dziennych rekordów jest teraz stronicowana.
- **Ujednolicone e-maile raportu**; więcej krajów i botów pojawia się z nazwą w statystykach.
- **Szacunek liczby arkuszy papieru** w podsumowaniu, przed generowaniem.
- **Informacja o licencji** w pierwszym kroku generatora.
- **API: nagłówki limitu żądań** we wszystkich odpowiedziach.
- **Ostrzeżenie o wygasającej sesji**: w kroku „Utwórz” dyskretne powiadomienie ostrzega, gdy do wygaśnięcia z powodu braku aktywności zostało kilka minut, z przyciskiem umożliwiającym kontynuację bez utraty pracy.
- **Pełniejsza strona główna**: jak to działa w trzech krokach, przykłady zastosowań z linkami do poradników i skrót najczęstszych pytań.
- **Strona główna z obrazami**: ponumerowany arkusz, fragment każdego kroku i wzory z galerii, w wybranym języku. Teksty są krótsze.
- **Bez Microsoft Clarity**: strona nie używa już tego narzędzia do analizy wizyt, które zapisywało pliki cookie innych firm.
- **Publiczny kod losowania**: poradniki, pomoc i FAQ polecają teraz publiczną losowość drand zamiast loterii.
- **Strony pojawiają się szybciej:** nagłówek widać w mniej niż sekundę, nawet przy wolnej sieci, a strony nie przeskakują podczas ładowania.
- **Zainstalowana aplikacja:** otwiera się od razu w generatorze, w wybranym języku, i działa bez sieci już po pierwszej wizycie.
- **Menu „Twórz” widoczne na laptopach:** w nagłówku język to teraz globus z kodem.
- **Kalkulator:** wyniki są wyróżnione, rozumie wartości takie jak „1 500” czy „2 €” i ostrzega, gdy czegoś nie rozumie.
- **Plakat:** w A3 i A2 ten sam układ co w A4, z dużym pismem, a długi tytuł dzieli się na dwie linie.
- **Ostrzeżenie przed użyciem przykładu:** galeria i plakat pytają przed przejściem dalej z przykładowymi tekstami, gdy nic jeszcze nie wpisano.
- **Publiczne API:** dzienny limit wraca, gdy partia się nie powiedzie, a dokumentacja pozwala przesłać pliki i wyjaśnia błędy.
- **Poradniki dla szkół i stowarzyszeń:** podają limit 30 000 numerów, a szkolny zaczyna się od streszczenia kroków.
- **Łatwiejsze do zrozumienia losowanie:** „ziarno” nazywa się teraz „publicznym kodem losowania”, a pobranie go z drand to pierwszy krok.
- **Pytanie przed usunięciem:** „Zacznij od nowa” i „Wyczyść wszystko” proszą o potwierdzenie, gdy można stracić pracę.
- **Pobieranie:** przyciski pokazują, że plik jest przygotowywany, i nie pobierają go dwa razy.
- **Udostępnianie:** przycisk w nagłówku wysyła stronę, na której jesteś, a linki otwierają się w Twoim języku.
- **Przewodniki połączone z narzędziami:** kroki prowadzą do losowania, edytora, kalkulatora i pozostałych stron.
- **Zezwolenie w Portugalii:** najczęstsze pytania mówią, że wnioskuje się o nie w urzędzie gminy (câmara municipal), z linkiem do przepisu.
- **Błędy przy polu:** w „Utwórz” wyjaśnienie pojawia się pod tym, co trzeba poprawić, a „Generuj PDF” bez nazwy prowadzi prosto do pola.
- **Wynik na widoku:** postęp i gotowe pliki są tuż pod „Generuj PDF”, a ekran przewija się do nich.
- **Druk we właściwym rozmiarze:** przy pobieraniu przypominamy, aby wybrać „Rozmiar rzeczywisty” lub 100%.
- **Karta zamówienia dla drukarni:** informuje, że numeracja jest już w pliku PDF, i ma miejsce na perforację i bloczki.
- **Polityka prywatności:** mówi, jak długo przechowuje się każdą rzecz, co zostaje w kopiach zapasowych i kiedy losowanie łączy się z usługą zewnętrzną.
- **Błędy w Twojej przeglądarce:** serwis dowiaduje się o błędzie strony tylko z trzech kodów, bez niczego, co Cię identyfikuje.
- **Losowanie wyjaśnione:** strona mówi, jak losować, dlaczego wynik można sprawdzić i jak pominąć niesprzedane losy.
- **Połączone narzędzia:** z cennika, plakatu, kalendarza i kalkulatora przechodzi się do generatora, a kalkulator przenosi liczbę losów.
- **Pasek przeglądarki:** na telefonie przyjmuje kolor wybranego motywu.
- **„Modelo” zamiast „template”:** w wersji portugalskiej plik z Canvy ma teraz tę samą nazwę na wszystkich stronach.
- **Komunikaty o błędach:** mówią, co zrobić dalej, z nazwami przycisków Canvy w Twoim języku.
- **Strona główna, „O aplikacji” i najczęstsze pytania:** wszędzie podane są 23 języki i lepiej wyjaśniono, co dzieje się z Twoim szablonem.
- **Arkusz kontrolny sprzedaży:** nazwę loterii i nagłówki da się odczytać po rosyjsku, grecku, polsku, czesku, chińsku, japońsku i koreańsku.
- **Kalkulator:** powyżej limitu numerów na jedno zlecenie podaje, na ile zleceń je podzielić, i przygotowuje pierwsze.
- **Wyniki wyszukiwania:** opisy stron są pełniejsze w kilku językach.
- **Logo i QR na właściwym miejscu:** przy położeniu „Automatycznie” trafiają na wolne miejsce losu. Jeśli zakryją numer, podgląd to zgłosi.
- **Ceny zapisane tak, jak się je pisze:** cena losu i kalkulator rozpoznają więcej walut, na przykład „kr. 5” czy „50.000đ”. Źle zapisana cena jest odrzucana, a nie zgadywana.
- **Bony według rozmiaru:** w cenniku z dwoma rozmiarami powstaje bon dla każdego z nich, z własną ceną.
- **Losowanie i zezwolenie:** przewodnik i najczęstsze pytania wyjaśniają drand i przypominają, że w Portugalii metodę trzeba uzgodnić z urzędem gminy przed sprzedażą.
- **Karta zwycięzcy:** przyjmuje identyfikator loterii, a podpisy dobrze się czytają we wszystkich językach.
- **Panel właściciela:** cele, które się wpisuje, już się nie gubią, a krótka awaria bazy danych nie zostawia dziur w statystykach.
- **Łatwiejsze tworzenie losów:** widać to, co najważniejsze; reszta jest w „Więcej opcji” i „Listy i udostępnianie”, które otwierają się same, gdy trzeba. Ukończony krok ma ptaszek, widać, czego brakuje do wygenerowania, a po pobraniu podpowiadane są arkusz kontrolny i losowanie.
- **Mniej zamieszania u góry:** komentarze i zgłoszenia problemów są w menu, a stopka prowadzi do licencji.
- Strona główna pokazuje w czterech kartach, co można zrobić, osobno zalety oraz opis każdego narzędzia.
- Tytuły i opisy w wyszukiwarkach mówią najpierw o generatorze losów, a mniej o Canvie.

### Naprawione
- **Losy z galerii w wybranym języku**: „Nr”, „Imię:”, „Tel.:” i tekst przykładowy były zawsze po portugalsku. Litery „Đ”, „Ď” i „ď” nie drukują się już jako kwadrat. Miniatury w wyborze wzorów też zmieniają się wraz z językiem.
- **Bezpieczniejsza strona**: nowe limity dla ogromnych plików i obrazów, uszkodzonych plików PDF i zbyt wielu żądań. Adresy IP nie pojawiają się już w dziennikach serwera, a strona QR ostrzega, że skopiowany los pokazuje ten sam kod.
- **Dwie loterie naraz:** każda karta ma własne zadanie i wzory już się nie mieszają.
- **Odświeżenie strony:** prefiks, numery do pominięcia, nazwa i wszystkie inne opcje zostają.
- **Sieć zrywa się w trakcie:** generowanie informuje o tym i samo się wznawia, a awaria nie zostawia już pustej strony ani nie kasuje wpisów.
- **Komunikaty bez sieci:** narzędzia mówią, co się nie udało, a podglądy wracają wraz z połączeniem.
- **Informacja o wygasłej sesji:** widzą ją tylko ci, którzy stracili pliki, i nigdy na stronach, które nic nie generują.
- **Losy z galerii:** długi tytuł nie wchodzi już pod numer, a wszystkie nagrody mają to samo pismo, czytelne nawet przy 10.
- **Czytelniejszy plakat:** nazwa stowarzyszenia i wolne linie są dobrze czytelne w każdym wzorze, a bez tytułu pojawia się informacja, czego brakuje.
- **Kalendarz zajęć:** każdy dzień to jeden wyrównany wiersz, a wybory mają kolor motywu.
- **Duży tekst i telefon:** dotknięcie pola na iPhonie nie powiększa już strony, a przy podwojonym tekście nie trzeba przewijać w bok.
- **Obsługa klawiaturą:** obrys jest dobrze widoczny w nagłówku w każdym motywie, a nagłówek nie łamie się na dwie linie.
- **Kopia zapasowa:** obejmuje kody z „Moje zapisy” i wzory udostępnione linkiem.
- **Link do losowania:** zawsze prowadzi do wyniku, który był na ekranie, nawet jeśli potem zmienisz pola.
- **Pliki sesji:** nie znikają już po 30 minutach, gdy strona jest używana.
- **Zmiana szablonu przy zajętym serwerze:** albo zmienia się wszystko, albo zostaje jak było; dwa szablony już się nie mieszają.
- **„Moje zapisy”:** zapisują zawsze to, co jest na ekranie, i przywracają wszystkie ustawienia, w tym kod QR, podpis i znaczniki cięcia.
- **Cennik:** ostrzega przy polu, gdy cena jest nieprawidłowa, a zmiana okazji nie usuwa już pozycji z ceną lub zdjęciem.
- **Udostępniony cennik lub projekt:** otwarcie linku nie usuwa już tego, nad czym pracujesz; możesz wrócić do swojej wersji.
- **Karta zwycięzcy:** długie nagrody i numery nie są już ucinane.
- **Czytniki ekranu i klawiatura:** wylosowane numery są odczytywane, a zdjęcie pozycji cennika można dodać bez myszy.
- **Edytor w innych językach:** początkowy szablon pojawia się w języku strony.
- **Rozwiązany przykład:** przewodnik mówi, że przypadek jest wymyślony, a rachunki się zgadzają.
- **Strony pomocnicze:** dziennik zmian zwija starsze wersje, „Kontakt” zawsze wskazuje działający sposób, a „Nie znaleziono strony” prowadzi do strony głównej i przewodników.
- **Numer wśród innych słów:** jeśli przykładowy numer jest w tym samym polu tekstowym co inne słowa, zostają one na miejscu, a numer nie drukuje się już na nich.
- **Cyfry przy gotowym wzorze:** kto korzysta z galerii, nie widzi ich już jako wymaganych.
- **Teksty z „0001”:** galeria wyjaśnia, co zmienić, gdy tekst można pomylić z numerem losu.
- **Karta zamówienia dla drukarni:** nie mówi już „tylko czarny”, gdy losy są kolorowe, i jest czytelna po rosyjsku, grecku, chińsku, japońsku i koreańsku.
- **Kopie zapasowe:** na przełomie roku również są zastępowane po 8 tygodniach.
- **Samouczek:** wszystkie tematy pozostają na stronie, więc wyszukiwarka przeglądarki je znajduje.
- **Filmy:** te, które przed odtworzeniem były białe, mają teraz obraz okładki.
- **Liczba pojedyncza i mnoga:** przy jednym losie widać teraz „1 numer” i „1 strona”, a rozmiar plików używa przecinka lub kropki Twojego języka.
- **Kwoty w kalkulatorze:** w Portugalii pisze się „1500,00 €”, a zysk pokazuje procent użyty w obliczeniach.
- **Kalendarz zajęć:** zaczyna się od dzisiejszej daty tam, gdzie jesteś, a „Dodaj dzień” nie powtarza już dni.
- **Tytuł plakatu:** jest czytelny przy dowolnych wybranych kolorach.
- **Linki i kody:** gdy nie można zapisać lub otworzyć, komunikat mówi właśnie to, a link, który nie prowadzi do projektu, nie powoduje już nieoczekiwanego błędu w edytorze.
- **Bez JavaScriptu:** informacja pojawia się w języku strony i są też linki do Regulaminu, Prywatności i dziennika zmian.
- **Polityka prywatności:** informuje, że nazwa nadana zapisowi także zostaje na serwerze, gdy poprosisz o kod.
- **Zezwolenie w Brazylii:** w wersji brazylijskiej przewodniki, najczęstsze pytania i ostrzeżenie generatora odsyłają do Ministério da Fazenda, a nie do ratusza.
- **Wygasła sesja:** strona to zgłasza i usuwa pobieranie, które już nie działało.
- **Podgląd:** tytuł pokazuje numery, które są na arkuszu, nawet przy przeskokach i seriach, a gdy serwer jest zajęty, sam ponawia próbę.
- **Wiele losów na arkuszu:** przy ponad 24 „Generuj PDF” zawsze prosi o potwierdzenie.
- **Szablony ze stroną obróconą o 90 stopni lub przycięte:** numery wychodzą proste, albo strona mówi, dlaczego PDF się nie nadaje.
- **Podobne serie:** „a-” i „A-” już nie kasują nawzajem swoich plików, a prefiks z ukośnikiem już działa.
- **Nazwa loterii w QR:** litery z akcentami zostają, bez akcentu, zamiast znikać.
- **Nieprawidłowe wartości:** niektóre wywoływały nieoczekiwany błąd; teraz komunikat mówi, co poprawić.
- **Edytor loterii:** kontur podąża za obróconymi tekstami, a „Duplikuj” przestrzega limitu obrazów.
- **Przykładowy plakat:** respektuje format, kolory, logo i tło, które wybrałeś.
- **Cennik bez strat:** to, co wpisujesz, gdy przygotowywane jest zdjęcie, zostaje, a tytuł i zestawy podążają za językiem.
- **Losowanie z wieloma nagrodami:** kod drand trafia do właściwej nagrody, a puste pole już nie liczy się jako zero.
- **Jeden los:** w kwocie do zebrania widnieje „1 los”, a komunikaty nie zawierają już słów z „(s)”.
- **Aplikacja Windows (następna wersja):** zmiana motywu lub języka już nie zamyka cennika, plakatu, kalendarza ani edytora, a wyjście z niezapisanymi zmianami najpierw pyta. Zapisane pliki znów otwierają się tak samo.
- **Polityka prywatności:** mówi, co się dzieje, gdy oglądasz film z YouTube na blogu.
- **Serie w gotowych wzorach:** prefiks („A-”) mieści się w ramce numeru i na odcinku, nie zasłaniając „Nr”.
- **Powiadomienie o sesji:** „wkrótce wygaśnie” nie pojawia się już, gdy piszesz w generatorze.
- **Obrazy na plakacie i w edytorze:** komunikat o odrzuconym obrazie podaje właściwy limit, a edytor nigdy nie przekracza 5 obrazów.
- **Cennik w aplikacji Windows (następna wersja):** otwarcie pliku lub wybór innej okazji nie kasuje już pracy bez pytania.
- **Teksty:** poprawiono brazylijski portugalski, etykiety odbioru po rosyjsku, polsku i ukraińsku oraz to, co samouczek mówi o spadach.
- **Dostępność i wygląd:** lepszy kontrast w niektórych motywach, łatwiejsze do dotknięcia opcje na telefonie, lepsza obsługa czytnika ekranu i klawiatury, a strona nie przesuwa się już w bok przy długich nazwach w komentarzach ani w Safari.
- **Generator i QR:** komunikaty o błędach podają właściwy limit, pojawia się ostrzeżenie, gdy nazwa loterii traci litery na stronie QR, zmieniony kod nie wygląda już na potwierdzony, galeria mówi, ile powstanie plików PDF, a podgląd odświeża się po ponownym wczytaniu szablonu.
- **Pobierane pliki:** nazwa jest w języku strony.
- **Cennik, kalendarz i edytor:** przy dwóch rozmiarach nic się już nie nakłada, godziny i etykiety są czytelniejsze, w hindi strony otwierają się bez błędu, nowe zajęcia zaczynają się w dniu, który się liczy, każda karta zachowuje swój cennik, stary link znika po zmianach, a w edytorze można wpisać szerokość, wysokość i rozmiar tekstu.
- **Teksty:** poprawione nazwy przycisków po ukraińsku, niemiecku i szwedzku, portugalski z Brazylii bez pozostałości z Portugalii, chińskie wiadomości bez „loterii państwowej”, poprawna liczba artykułów i poradniki z prefiksami, które generator przyjmuje.
- Aplikacja Windows: w edytorze niemożliwy wymiar jest od razu poprawiany, zamiast zatrzymywać projekt; w kalendarzu nowa aktywność zaczyna się w pierwszym dniu, który się liczy, a etykieta „Nie liczy się” jest widoczna w całości.
- W językach niderlandzkim, włoskim, rumuńskim i katalońskim tekst zwraca się teraz do czytelnika wszędzie tak samo: w interfejsie, samouczkach i na stronach pomocy.

## 3.104.0 — 2026-12-04

### Nowości
- **Słownik błędów w panelu administracyjnym** (zakładka „Erros”): każda sygnatura w rejestrze błędów ma teraz wyjaśnienie prostym językiem, co zwykle oznacza i czy właściciel może ją zignorować, czy musi sprawdzić kod, obok typu, trasy, klasy i miejsca, które już były pokazywane. Brak nowych danych: to tylko interpretacja tego, co panel już miał.

## 3.103.0 — 2026-12-03

### Ulepszono
- **Więcej krajów i nazwanych botów w statystykach:** dzienny raport i panel administracyjny pokazują teraz nazwę każdego kraju (wcześniej nazwę miało tylko około 20) oraz, przy wizytach botów, nazwę znanych botów (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot lub „Inny bot"). Surowy nagłówek User-Agent nigdy nie jest zapisywany: do statystyk trafia tylko ta nazwa z zamkniętej listy.

## 3.102.0 — 2026-12-03

### Nowości
- **Nowa strona «Najczęstsze pytania»** (`/perguntas-frequentes`, w menu «Pomoc»): 12 prawdziwych pytań i odpowiedzi o usłudze — czy jest darmowa, konta, co się dzieje z wgranymi plikami, limity numerów i rozmiaru, co potwierdza kod QR na losie, jak weryfikowalne jest losowanie, telefon i instalacja jako aplikacja, języki, aplikacja na Windows i licencja na loterię. We wszystkich 23 językach, z danymi strukturalnymi `FAQPage`.

## 3.101.0 — 2026-12-03

### Nowości
- **Kalkulator rentowności losów** (`/calculadora-de-rifa`): narzędzie do planowania, działające tylko w przeglądarce, do obliczenia zysku przed ustaleniem ceny losu — podaj koszt nagród, inne koszty, cenę losu i ile planujesz sprzedać, a zobaczysz przychód, zysk i ile losów musisz sprzedać, żeby tylko pokryć koszty.

## 3.100.0 — 2026-12-03

### Nowości
- **Nowy słownik terminów loterii** (`/glossario-de-rifas`): strona z prostym wyjaśnieniem terminów ze strony i generatora — seria i prefiks, odcinek, spad, arkusz kontrolny, losowanie sprawdzalne i jego ziarno, galeria wzorów, szablon, znaczniki cięcia, kod QR weryfikacji, numer do pominięcia, arkusz i los, partia w API, cennik, bon żetonowy, plik z cyframi, etykiety odbioru i edytor szablonów. Link w menu «Pomoc» i w indeksie «Jak to zrobić».

## 3.98.0 — 2026-11-28

### Ulepszono
- **Przewodnik „Jak zorganizować loterię dla stowarzyszenia” przepisany**: nie wymienia już innych odbiorców (klubów, straży pożarnej) we własnym wstępie; mówi teraz o zarządzie, który rozlicza się przed walnym zgromadzeniem, o statucie, składkach członków i skarbniku sprawdzającym rozliczenia przed zgromadzeniem.

## 3.97.0 — 2026-11-27

### Ulepszono
- **Przewodniki „Jak zorganizować loterię dla szkoły” i „…dla straży pożarnej” napisane od nowa**: nie mają już tej samej struktury i zdań co inne przewodniki dla poszczególnych odbiorców. Ten dla szkoły mówi teraz o tym, kto decyduje (rada rodziców albo rada szkoły), o kalendarzu szkolnym (zebranie z rodzicami, koniec semestru), i podkreśla, w samym tekście, a nie tylko w porada, że nigdy nie wolno wpisywać na losie imienia dziecka ani innych danych osobowych. Ten dla straży mówi o zarządzie lub dowództwie jednostki, o konkretnym powodzie (wóz, węże, sprzęt ochronny), o sprzedaży od domu do domu w mundurze i o kodzie QR weryfikacji, który pomaga zachować zaufanie tych, którzy kupują rok po roku.

## 3.96.0 — 2026-11-27

### Poprawione
- **Przewodniki dla klubu i festynu osiedlowego mają teraz własną treść**: `/rifas-para-clubes` i `/rifas-para-festas` nie powtarzają już prawie tego samego tekstu co inne przewodniki dla odbiorców; teraz mówią o tym, co jest specyficzne dla każdego — zarząd i barwy klubu, sponsorzy; komitet mieszkańców (albo po prostu grupa sąsiadów, bez formalnego stowarzyszenia) i kto odpowiada za pieniądze do losowania.

## 3.95.0 — 2026-11-27

### Naprawione
- **Tytuł strony głównej po wczytaniu**: pokazywał tylko „Gerador de Rifas” zamiast pełnego tytułu, który serwer już wysyła osobom bez JavaScriptu; React teraz przywraca właściwy tytuł.
- **Wizualne przesunięcie w nagłówku**: mierzenie, co zmieści się przy nazwie aplikacji, mogło na chwilę sprawić, że nagłówek przeszedł na dwie linie i przesunął resztę strony niżej; znaleziono prawdziwą przyczynę (nie reklamy) i naprawiono.

### Poprawione
- **Strona główna nie gubi wyjaśnienia ani przewodników po zamontowaniu**: „Jak to działa”, tutorial, wideo, „O nas” i przewodniki „Jak to zrobić” są teraz też w treści strony, nie tylko w menu „Pomoc”.
- **Języki wczytują się równolegle**: pobieranie tekstów interfejsu nie czeka już na listę języków tylko po to, by ustalić język strony, co przyspiesza pierwszą treść na telefonach i wolnych połączeniach.
- **Przewodnik „Jak zorganizować loterię dla parafii” z własniejszym głosem**: decyzja z radą parafialną, sprawdzalne losowanie jako odpowiedź na zaufanie kupujących, i już bez wskazania konkretnego urzędu (to zależy od regionu).

## 3.94.0 — 2026-11-26

### Naprawione
- **Mała czcionka w galerii wzorów, na telefonie**: w panelu „Brak szablonu? Wybierz jeden z galerii” lista „Ile nagród”, format daty i pole „tekst przed datą” miały czcionkę 14 px, podobnie jak trzy pola naprawione w poprzedniej wersji. Teraz mają co najmniej 16 px.
- **Krok 2 pokazuje „(wymagane)” tylko wtedy, gdy naprawdę brakuje**: po wybraniu wzoru z galerii (który już ma gotowe cyfry) tytuł kroku 2 nie pokazuje już „(wymagane)”, gdy pole jest wypełnione.

### Ulepszono
- **Opis strony głównej nie wymaga już Canvy**: opis widoczny w wyszukiwarkach mówił tylko o szablonie z Canvy; teraz mówi też, że można wybrać gotowy wzór z galerii, bez Canvy.

## 3.93.0 — 2026-11-26

### Naprawione
- **Mała czcionka w trzech polach na telefonie**: pola maksymalnej liczby na plik, koloru numerów i nazwy plików wyświetlały tekst mniejszy niż 16 px, co powoduje automatyczne przybliżenie w iOS Safari po kliknięciu. Teraz mają taki sam rozmiar jak pola sąsiednie.

### Ulepszono
- **„O aplikacji” mówi teraz, kto tworzy Generator Loterii**: gdy operator usługi się identyfikuje (to samo ustawienie co w Regulaminie i Prywatności), strona „O aplikacji” podaje teraz, kto ją stworzył i utrzymuje, oraz że aplikacja na Windows powstała najpierw.

## 3.92.0 — 2026-11-26

### Naprawione
- **Tekst kroku 4 („Cel”) na stronie**: samouczek i strona główna mówiły „wybierz folder, w którym zapisać pliki PDF”, co jest prawdą tylko w aplikacji Windows — na stronie pliki pobierają się automatycznie przez przeglądarkę. Tekst strony nie mówi już o żadnym folderze.

## 3.91.0 — 2026-11-26

### Ulepszono
- **Galeria szablonów ma teraz taką samą wagę wizualną jak wgrywanie szablonu**: na stronie głównej wybranie już gotowego wzoru (bez Canvy) nie jest już pomniejszym linkiem pod przesyłaniem PDF — ma teraz równie wyróżnione pole.
- **Więcej odnośników między stronami**: poradniki o losowaniu i o cenniku odsyłają teraz do swojego własnego narzędzia (`/sorteio`, `/precario`) zamiast do generatora losów, a strona główna odsyła teraz też do spisu poradników „Jak to zrobić” (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Naprawione
- **Strona po portugalsku nie zmienia już sama języka**: wejście na adres bez prefiksu (`/`, `/tutorial`, …), gdy przeglądarka nie zgłasza portugalskiego jako języka — co dotyczy wielu robotów wyszukiwarek i niektórych przeglądarek — powodowało, że strona sama przepisywała adres URL i całą treść na angielski. Brak prefiksu oznacza teraz zawsze portugalski, jak było zaplanowane; 21 języków z prefiksem działa jak dotychczas. `robots.txt` też nie blokuje już całkowicie `/api/linguas`, `/api/textos`, `/api/guia(s)` i dokumentacji publicznego API (`/api/v1/docs`), dzięki czemu wyszukiwarki mogą dobrze renderować i indeksować stronę.

### Ulepszono
- **Szybszy wybór języka**: natywne nazwy języków w selektorze (jak «Tiếng Việt» czy «Čeština») używają teraz czcionki systemowej zamiast czcionki marki, więc strona nie musi już ściągać dodatkowych glifów tylko po to, by je pokazać — co wcześniej spowalniało główny tekst i czasem go przesuwało.

## 3.89.0 — 2026-11-26

### Ulepszono
- **Trzy kolejne biblioteki obrazków konturowych w cenniku: Tabler Icons, Lucide i Material Symbols** (bez wymogu podania autora): ponad 100 artykułów zyskało alternatywy z tych bibliotek, dobrane pojedynczo, by naprawdę przedstawiały dany artykuł (w odróżnieniu od poprzednich nie ma automatycznego sposobu ich znalezienia). W odróżnieniu od kolorowych obrazków, te przyjmują kolor aktualnego tekstu — strony, aplikacji Windows albo wybranego papieru w PDF — dzięki czemu nigdy nie stają się niewidoczne w ciemnym motywie ani na ciemnym papierze.

## 3.88.0 — 2026-11-21

### Ulepszono
- **Dwie kolejne biblioteki obrazków w cenniku: Twemoji i OpenMoji**: dołączają do Noto Emoji i Fluent Emoji 3D, nie zastępując żadnego istniejącego obrazka — selektor grupuje teraz obrazki według biblioteki, z nazwą każdej z nich. Twemoji (CC BY 4.0) i OpenMoji (CC BY-SA 4.0) wymagają podania autorów, co pojawia się w Polityce prywatności oraz, tylko gdy faktycznie użyto jednego z tych obrazków, w stopce wygenerowanego PDF i etykiet odbioru.

## 3.87.0 — 2026-11-21

### Ulepszono
- **Więcej obrazków do wyboru w cenniku, z Fluent Emoji 3D od Microsoftu (licencja MIT, bez obowiązku podawania autora)**: wszystkie 93 pozycje katalogu zyskały, obok dotychczasowych obrazków Noto Emoji, alternatywę w stylu 3D wszędzie tam, gdzie istnieje dla danego kodu — żaden z dotychczasowych obrazków nie został zastąpiony.

## 3.86.0 — 2026-11-21

### Ulepszono
- **Odstęp między losami i znaczniki cięcia między każdym z nich**: po włączeniu znaczników cięcia luz, który wcześniej tylko powiększał margines, zamienia się w odstęp między losami, a znaczniki (wcześniej tylko na marginesach arkusza) pojawiają się teraz też między każdym losem.

## 3.85.0 — 2026-11-21

### Naprawione
- **Prawdziwa strona 404**: błędny odnośnik pokazywał generator skryty pod stanem 404. Teraz pojawia się prawdziwa, przetłumaczona strona „Nie znaleziono strony” z odnośnikiem powrotu.
- **Ikona zapasowa (favicon.ico)**: dla starych narzędzi sprawdzających tylko tę ścieżkę.

## 3.84.0 — 2026-11-21

### Nowości
- **Wzór „Urodziny” w galerii i w cenniku**: balony, girlandy flagowe i konfetti w różu, turkusie i żółci — 25. wzór dołączający do istniejących, żeby urodziny miały swój własny styl na losach, w cenniku i na żetonach.

## 3.83.0 — 2026-11-21

### Ulepszono
- **Więcej obrazków do wyboru dla pozycji cennika**: każda pozycja katalogu może mieć teraz do 8 obrazków (wcześniej 5) — wszystkie 93 zyskały co najmniej jedną nową, dopasowaną alternatywę (woda falę, kawa mate, tort konfetti…).

## 3.82.0 — 2026-11-20

### Naprawione
- **Nierówne marginesy przy wypełnianiu arkusza mniejszą liczbą losów niż maksymalna**: prośba o mniej losów na arkusz niż maksimum zostawiała je przy górnym lewym rogu, a cały luz zostawał w prawym dolnym — prosty cios gilotyny już nie rozdzielał ich dobrze. Teraz są zawsze wyśrodkowane, z takim samym marginesem po wszystkich czterech stronach.

## 3.81.0 — 2026-11-20

### Nowości
- **Etykiety odbioru**: płaci się w jednym miejscu, a odbiera w innym? Na stronie cennika każda pozycja staje się etykietą z obrazkiem, nazwą, ceną (jeśli chcesz) i strefą odbioru (bar, kuchnia…), w wybranej liczbie kopii, po 24 na kartce A4 z liniami cięcia i jednym kolorem na strefę. Zestaw daje jedną etykietę na pozycję, każdą w strefie jej działu (strona i aplikacja na Windows; z samouczkiem i filmami).

## 3.80.0 — 2026-11-20

### Nowości
- **Zestawy z różnych działów w cenniku**: połącz od 2 do 4 pozycji z katalogu, także z różnych działów (na przykład kanapkę i napój), w jednej cenie. Zestaw pojawia się w nowym dziale «Zestawy i menu», z obrazkami pozycji obok siebie, i może mieć własną nazwę (strona i aplikacja na Windows).

## 3.79.0 — 2026-11-20

### Nowości
- **Kolory i logo w cenniku**: możesz zmienić kolor główny, akcentu i papieru motywu (ceny dostosowują się same, by zawsze były czytelne) oraz umieścić logo swojego stowarzyszenia (PNG lub JPG) w nagłówku, po lewej lub prawej, albo w stopce (strona i aplikacja na Windows). Kolory i miejsce zostają w pliku cennika i w udostępnionym linku; logo służy tylko do narysowania podglądu i PDF i nigdy nie jest zapisywane.

## 3.78.0 — 2026-11-20

### Nowości
- **Do 5 obrazków do wyboru przy każdej pozycji**: w cenniku kliknij obraz pozycji z katalogu i wybierz ten, który najbardziej ci się podoba, spośród maksymalnie 5 (woda może być kroplą, kranem, lodem, szklanką…). Wybór widać w PDF, a zostaje też w pliku cennika i w udostępnionym linku (strona i aplikacja na Windows).

## 3.77.0 — 2026-11-20

### Ulepszono
- **Porządniejsze listy i wiersze cennika**: wszystkie listy rozwijane na stronie wyglądają teraz jak pozostałe pola, ze strzałką dopasowaną do motywu (jasnego i ciemnego). W cenniku × do usuwania pozycji i przycisk zdjęcia zajmują dużo mniej miejsca, ceny nie przeskakują do drugiego wiersza, a na telefonie nazwa jest u góry, a pola pod nią.

## 3.76.0 — 2026-11-20

### Nowości
- **Własne zdjęcia w cenniku**: przy każdej pozycji możesz kliknąć «Zdjęcie» i wstawić własny obraz (PNG lub JPG) zamiast ikony (do 20 na cennik; strona i aplikacja na Windows). Zdjęcie jest zmniejszane na twoim komputerze i służy tylko do narysowania podglądu i PDF: nie jest zapisywane na serwerze, w pliku cennika ani w udostępnionym linku.

## 3.75.0 — 2026-11-20

### Nowości
- **Udostępnianie cennika linkiem** (na stronie, gdy usługa ma bazę danych): «Udostępnij linkiem» na stronie cennika tworzy link, który każdy może otworzyć, by zobaczyć i kontynuować twój cennik (teksty, pozycje, ceny i motyw). Cennik jest przechowywany 90 dni od ostatniego dostępu, bez niczego o osobie udostępniającej; zaktualizowano Politykę prywatności.

## 3.74.0 — 2026-11-20

### Nowości
- **Dwa rozmiary w cenniku**: włącz «Dwa rozmiary (dwie ceny przy pozycji)» (strona i aplikacja na Windows), aby wpisać dwie ceny przy każdej pozycji (na przykład mały i duży albo pozycja i zestaw). Obie kolumny wychodzą wyrównane, z nazwami, które wybierzesz, nad nimi (domyślnie «Mały» i «Duży»), i zapisują się w pliku cennika.

## 3.73.0 — 2026-11-20

### Nowości
- **Karty na stół**: w formacie cennika wybierz «Karty na stół (4 na arkuszu A4)» (strona i aplikacja na Windows), a cennik wyjdzie jako karty A6, cztery na arkuszu A4 z przerywanymi liniami cięcia, gotowe do wydruku i wycięcia na stoły (do 12 pozycji).

## 3.72.0 — 2026-11-20

### Nowości
- **Cennik «tablica»**: nowy motyw na liście «Okazja i motyw» (i w aplikacji na Windows): ciemnozielone tło szkolnej tablicy, drewniana rama i tekst pisany kredą (biały i żółty), idealny na budkę z jedzeniem, ogródek lub do klasy.

## 3.71.0 — 2026-11-20

### Nowości
- **Numerowane bony na żetony** (w cenniku, przy wymyślonej walucie; oraz «Extras → Cennik… → Numerowane bony…» w aplikacji na Windows): wybierz, ile żetonów jest wart każdy bon, tytuł i uwagę, zobacz bon w motywie cennika i utwórz je. Dalej w generatorze losów, który numeruje bony z seriami, kodami QR do weryfikacji i arkuszami gotowymi do wydruku.

## 3.70.0 — 2026-11-20

### Nowości
- **Generator cenników na imprezy** (`/precario` oraz «Extras → Cennik…» w aplikacji na Windows): wybierz okazję (podpowiadana jest ta z bieżącej pory roku) i pozycje z katalogu z obrazkami, wpisz ceny w walucie swojego kraju lub wymyślonej (żetony…) i pobierz PDF (lub obraz) gotowy do wydruku, w A5, A4 lub A3 i z 24 motywami galerii. Jest też nowy poradnik: «Jak zrobić cennik na imprezę».

## 3.69.0 — 2026-11-19

### Nowości
- **Portugalski brazylijski** (`/pt-br`): strona, poradniki i strony prawne są teraz także po brazylijsku, z własnym słownictwem, polityką prywatności dostosowaną do brazylijskiej LGPD i automatycznym wyborem języka, gdy przeglądarka ma pt-BR. Portugalski europejski zostaje bez zmian, bez prefiksu w adresie.

## 3.68.0 — 2026-11-19

### Nowości
- **Trzy nowe poradniki, według tematu** (nie odbiorcy): jak numerować losy, jak przeprowadzić weryfikowalne losowanie (odsyła do strony «Losowanie») oraz ile losów zrobić i w jakiej cenie. Są we «Wszystkie poradniki» (`/como-fazer`), w 22 językach.

## 3.67.0 — 2026-11-19

### Nowości
- **Spis poradników «Jak to zrobić»** (`/como-fazer`): jedna strona z wszystkimi poradnikami i krótkim opisem każdego; każdy poradnik kończy się odnośnikami do pozostałych. Także w menu «Pomoc» («Wszystkie poradniki»).
- Poradniki i spis podają Google swoją ścieżkę (Start › Jak to zrobić › poradnik), by mogła się pokazać w wynikach.

## 3.66.0 — 2026-11-19

### Nowości
- **Zaproszenie do zostawienia komentarza:** po pobraniu losów pojawia się (raz na urządzenie) dyskretny komunikat zachęcający do zostawienia komentarza, anonimowo, jeśli wolisz. Możesz go zamknąć przyciskiem „Nie teraz”.

## 3.65.0 — 2026-11-19

### Ulepszono
- **Lżejsza i bezpieczniejsza strona:** kto tylko generuje losy, pobiera o 24 % mniej kodu (panel administracyjny, edytor szablonów i losowanie ładują się dopiero po otwarciu strony). Strona wysyła też teraz nagłówki bezpieczeństwa i odpowiada weryfikatorom linków oraz podglądom udostępniania.

## 3.64.0 — 2026-11-19

### Nowości
- **Tygodniowa kopia zapasowa danych panelu administracyjnego:** w każdy poniedziałek usługa zapisuje w magazynie tego samego dostawcy co baza danych kopię historii, celów, dziennika działań, komentarzy i tekstów SEO (ostatnie 8 tygodni), ze skryptem do przywracania.

## 3.63.0 — 2026-11-19

### Nowości
- **Rzeczywista wydajność strony w statystykach:** panel administracyjny pokazuje dzień po dniu, ile trwa pojawienie się strony, jak bardzo przesuwa się zawartość i ile trwa reakcja na kliknięcie, mierzone w przeglądarkach odwiedzających (telefon i komputer). Tylko trzy anonimowe liczby na wizytę; zaktualizowano Politykę prywatności.

## 3.62.0 — 2026-11-19

### Nowości
- **Źródło wizyt w statystykach:** panel administracyjny pokazuje teraz, skąd przychodzą wizyty, w ogólnych kategoriach (wyszukiwarka, sieci społecznościowe, e-mail, inne strony lub bezpośrednio) i według kampanii (utm_source), aby mierzyć promocję. Adres strony źródłowej i IP nigdy nie są zapisywane; zaktualizowano Politykę prywatności.

## 3.61.0 — 2026-11-19

### Nowości
- **Dziennik działań w panelu administracyjnym:** kto, co i kiedy zrobił w panelu, jest przechowywane przez 400 dni (logowania, usunięte lub ukryte komentarze, klucze API, teksty SEO, cele), bez danych odwiedzających i haseł.

## 3.60.0 — 2026-11-19

### Nowości
- **Dzienne cele w panelu administracyjnym:** administrator ustala cel na dzień (sesje, generowania, wygenerowane numery, pobrania…) i widzi, czy ostatni dzień go osiągnął, średnią z 7 dni i w ilu z nich cel zrealizowano; dzienny raport e-mail zawiera tę samą sekcję.

## 3.59.0 — 2026-11-19

### Nowości
- **Statusy komentarzy w panelu administracyjnym:** administrator może oznaczyć każdy komentarz jako przeczytany, ulubiony lub ukryty (ukryty komentarz znika ze strony publicznej, ale nie jest tracony), filtrować po statusie i widzieć, ile jest nieprzeczytanych.

## 3.58.0 — 2026-11-19

### Nowości
- **Limity darmowego hostingu w panelu administracyjnym:** widać, ile z 750 miesięcznych godzin Render usługa już zużyła (z prognozą do końca miesiąca) i ile miejsca zajmuje baza danych w darmowym planie Neon, z ostrzeżeniem w dziennym raporcie e-mail, zanim limity się skończą.

## 3.57.0 — 2026-11-19

### Nowości
- **Znaczniki wersji na wykresach panelu administracyjnego:** każdy wykres dzienny oznacza dzień, w którym pojawiła się nowa wersja aplikacji (a raport dzienny podaje którą), aby powiązać wzrost błędów lub czasu odpowiedzi z aktualizacją, która go spowodowała.

## 3.56.0 — 2026-11-19

### Nowości
- **Tygodniowe i miesięczne podsumowanie e-mailem dla administratora serwisu:** w poniedziałki przychodzi podsumowanie tygodnia, a 1. dnia miesiąca — miesiąca, z sumami porównanymi z poprzednim okresem i miniaturą każdego dnia. Czytają z trwałej historii. Tylko liczby.

## 3.55.0 — 2026-11-19

### Nowości
- **Natychmiastowe alerty e-mail dla administratora serwisu:** przy serii błędów serwera, restartach silnika, pamięci blisko limitu lub bazie danych bez odpowiedzi ostrzeżenie przychodzi od razu (bez czekania na raport dzienny i bez powtórzeń przez 6 godzin). Tylko liczby.

## 3.54.0 — 2026-11-19

### Nowości
- **Trwała historia w panelu administracyjnym:** po północy zapisywane jest podsumowanie każdego dnia, więc dzienny przebieg pokazuje teraz miesiące i do 2 lat (wcześniej tylko 90 dni). Tylko liczby, jak reszta panelu.

## 3.53.0 — 2026-11-19

### Nowości
- **Dzienny raport e-mailem dla administratora serwisu:** codziennie tuż po północy przychodzi e-mail ze wszystkim, co zapisano w minionym dniu (użycie, odbiorcy, błędy i zasoby serwera), w porównaniu ze średnią z 7 poprzednich dni, aby śledzić aplikację bez otwierania panelu. Tylko liczby: nigdy dane odwiedzających.

## 3.52.0 — 2026-11-19

### Ulepszono
- **Komentarze bez adresu IP:** zamiast IP przechowywany jest tylko kraj, z którego wysłano komentarz (widzi go tylko administrator serwisu). Adres IP nie jest już przechowywany: te z wcześniejszych komentarzy usunięto, a Politykę prywatności zaktualizowano.

## 3.51.0 — 2026-11-19

### Nowości
- **Komentarze:** strona «Komentarze», na której każdy widzi, co inni sądzą o generatorze, oraz strona do dodania własnego: można pozostać anonimowym lub pokazać imię (bez imienia pojawia się «Gość nr …»). Adres IP jest przechowywany tylko dla administratora, by ograniczać nadużycia, nigdy nie jest pokazywany i jest usuwany po 90 dniach.
- **Zgłoś problem:** nowa strona, na której opisujesz błąd; po kliknięciu «Otwórz» powstaje on bezpośrednio w GitHubie projektu, bez konta (twój IP nie jest wysyłany, a dane techniczne przeglądarki tylko jeśli je dodasz).
- Obie strony i przyciski «Komentarze» i «Zgłoś problem» są dobrze widoczne w nagłówku, menu i stopce; Polityka prywatności (22 języki) wyjaśnia, co jest przechowywane.

## 3.50.0 — 2026-11-18

### Ulepszono
- **Nagłówek dopasowany do ekranu:** wszystkie opcje są wyrównane do prawej, w jednym rzędzie i bez luk, a gdy ekran się zmniejsza, przechodzą jedna po drugiej do menu «hamburger» (najpierw tryb jasny/ciemny i styl, na końcu darowizna). Na telefonach zostaje tylko nazwa aplikacji i przycisk menu, które otwiera strony, pomoc, udostępnianie i ustawienia.

## 3.49.0 — 2026-11-18

### Nowości
- **Panel z ewolucją dzień po dniu:** nowy widok «Ewolucja dzienna» pokazuje, do 90 dni wstecz, wszystko, co serwer zapisuje w bazie danych (sesje, generowania, wygenerowane numery, języki, kraje, style, galeria, edytor, API, żądania, czasy odpowiedzi, CPU i pamięć…), z trendem każdego wskaźnika i pobraniem wszystkiego w CSV. To funkcja panelu właściciela: odwiedzający nie zauważą różnicy.

## 3.48.0 — 2026-11-18

### Ulepszono
- **Menu «Pomoc» w nagłówku:** samouczek, wideo i poradniki «Jak to zrobić» są teraz w jednej zakładce, «Pomoc». Nagłówek jest krótszy, a nazwa aplikacji zawsze widnieje w całości w jednym wierszu, w każdym języku i na każdym ekranie.

## 3.47.0 — 2026-11-15

### Ulepszono
- **Galeria szablonów:** lista wzorów nie jest już ucinana ani przesunięta w niektórych motywach; każda nagroda ma swój numer; każde pole tekstowe pokazuje limit znaków (np. 12/50); a przycisk «Użyj tego szablonu» nie jest już przyklejony do ostatniego pola.
- **Data losowania we własnym kalendarzu:** zamiast pola przeglądarki (które pokazywało «dd.mm.rrrr» i wybór w innym języku niż strona) jest kalendarz w 22 językach, z miesiącami i dniami tygodnia w wybranym języku, datą zapisaną tak, jak zapisuje ją ten język, właściwym pierwszym dniem tygodnia i przyciskami «Dzisiaj» i «Wyczyść». Działa z klawiaturą (strzałki, Page Up/Down, Home/End, Enter i Esc).
- **Pełniejsze «O programie»:** tekst został napisany od nowa, w 22 językach, i wyjaśnia, dla kogo jest generator, co robi, co zrobić po wydruku, jak chroni prywatność i gdzie można go używać.

## 3.46.0 — 2026-11-15

### Ulepszono
- **Darowizna lepiej widoczna:** gdy usługa ma link do darowizn, przycisk pojawia się teraz w nagłówku (obok «Udostępnij») oraz, po wygenerowaniu plików, z krótkim zaproszeniem. Nadal jest też w stopce.

## 3.45.0 — 2026-11-14

### Ulepszono
- **Galeria szablonów w jednej linii:** 24 wzory wybiera się teraz w jednowierszowym polu, w którym każda opcja pokazuje miniaturę szablonu, zamiast długiej listy przycisków. Działa z myszą, dotykiem i klawiaturą (strzałki, Home/End, litera, Enter i Esc).

## 3.44.0 — 2026-11-14

### Ulepszono
- **Prywatność:** liczniki użycia obejmują teraz kraj wizyty (tylko kod, ustalany przez sieć hostingu; adres IP nadal nie jest zapisywany). Polityka prywatności wyjaśnia to we wszystkich 22 językach.

## 3.43.1 — 2026-11-14

### Ulepszono
- **Czystsza stopka:** poradniki «Jak to zrobić» pojawiają się teraz tylko w grupie w nagłówku; nie powtarzają się już na dole strony.

## 3.43.0 — 2026-11-14

### Ulepszono
- **Data losowania w kalendarzu:** w galerii szablonów wybierasz datę w kalendarzu, a potem jak ma wyglądać na losie (31.12.2026, 31 gru 2026, 31 grudnia 2026 lub z dniem tygodnia), w języku strony. Nadal można ją wpisać ręcznie, teraz do 60 znaków.
- **Szersze teksty:** strony z tekstem (poradniki, samouczek, regulaminy…) zajmują teraz całą szerokość strony, z mniejszą liczbą wierszy i akapitów.

## 3.42.0 — 2026-11-14

### Ulepszono
- **Nagłówek:** nowa grupa «Jak to zrobić», obok samouczka, zbiera poradniki (szkoły, stowarzyszenia, kluby, strażacy, festyny osiedlowe i parafie). Przycisk «Udostępnij» przeniesiono ze stopki do nagłówka, wyróżniony, a jego lista pokazuje ikony WhatsApp, Telegram, Facebook, e-mail i «Kopiuj link».

## 3.41.0 — 2026-11-14

### Ulepszono
- **Automatyczny podgląd:** gdy zmienisz szablon, cyfry, logo lub dowolne pole wpływające na gotową stronę (numery, cyfry, arkusz, serie, kolory, QR…), podgląd z prawdziwymi numerami odświeża się sam, bez klikania „Podgląd”. Jeśli coś jest nie tak, powód pojawia się obok podglądu, bez okienek.

## 3.40.0 — 2026-11-14

### Nowości
- **Od 3 do 10 nagród w galerii:** we wszystkich 24 wzorach z galerii wybierasz, ile nagród ma los (od 3 do 10; wcześniej najwyżej 3). Od 6 w górę są w dwóch kolumnach. Także w aplikacji Windows.

## 3.39.0 — 2026-11-13

### Nowości
- **Aplikacja Windows 2.7:** galeria i edytor szablonów akceptują teraz rozszerzoną łacinkę, wietnamski, grecki, cyrylicę, chiński, japoński i koreański, tak jak strona od wersji 3.37 (hindi, arabski i hebrajski nadal nie działają). Do pobrania ze strony Changelog.

## 3.38.0 — 2026-11-13

### Nowości
- **Przycisk «Udostępnij»:** w stopce i, po wygenerowaniu plików, na karcie pobierania. Otwiera krótką listę (udostępnianie telefonu lub komputera, WhatsApp, Telegram, Facebook, e-mail i «Kopiuj link»), by poznały generator inne stowarzyszenia, szkoły i komitety festynów. Linki zawierają tylko adres strony w używanym języku: bez śledzenia i bez zapisywania czegokolwiek. Ma temat w samouczku i wideo.

## 3.37.0 — 2026-11-13

### Nowości
- **Więcej liter w galerii i edytorze szablonów:** teksty mogą teraz zawierać rozszerzoną łacinkę (polski, czeski, rumuński, turecki…), **wietnamski, grecki, cyrylicę (rosyjski, ukraiński)**, **chiński, japoński i koreański**. Hindi, arabski i hebrajski nadal nie działają (wymagają techniki pisma, której generator PDF nie ma) i pokazują ostrzeżenie zamiast zepsutego obrazu. W plikach PDF zmienia się tylko wpisany tekst; to, co wyglądało tak samo, wygląda tak samo.

## 3.36.0 — 2026-11-13

### Nowości
- **Poradnik «Jak to zrobić» dla parafii:** «Dla parafii» (link w stopce), z instrukcją krok po kroku, jak zorganizować loterię parafialną: odpusty, festyny, remonty, paczki świąteczne i katecheza. Jest w 22 językach i przypomina, by sprawdzić w urzędzie gminy, czy loteria wymaga zezwolenia.

## 3.35.0 — 2026-11-13

### Nowości
- **Aplikacja Windows 2.6:** menu «Extras» zyskuje «Zapisz zamówienie…» i «Otwórz zamówienie…» (plik .rifas z numerami, nazwą, seriami, kolorami i znacznikami cięcia, bez szablonu i ścieżek), edytor szablonów potrafi dodawać obrazy (PNG lub JPG), a «Widok → Wygląd» zmienia się z 2 na 14 motywów strony (tylko kolory). Dochodzi też to, co przyszło od wersji 2.4: edytor, 24 wzory z galerii i 22 języki.

## 3.34.0 — 2026-11-13

### Nowości
- **Trzy nowe poradniki „Jak to zrobić”:** „Dla klubów”, „Dla straży pożarnej” i „Dla festynów” (linki w stopce), z instrukcją krok po kroku, jak zorganizować loterię w każdym z tych przypadków. Są w 22 językach i przypominają, by sprawdzić w urzędzie gminy, czy loteria wymaga zezwolenia.

## 3.33.0 — 2026-11-13

### Nowości
- **Publiczne API do partii** (`/api/v1`, z Swaggerem pod `/api/v1/docs`): pozwala innym programom generować wiele zleceń losów z jednego szablonu, z kluczem, dziennymi limitami i ograniczeniami. Osoby korzystające ze strony zawsze mają pierwszeństwo.
- **Cztery nowe języki:** kataloński, ukraiński, indonezyjski i wietnamski. Strona i aplikacja Windows mówią teraz w 22 językach, z poradnikiem, regulaminem, prywatnością, przewodnikami i zrzutami ekranu.
- **Teksty dla wyszukiwarek edytowalne dla każdego języka:** właściciel edytuje w panelu administracyjnym tytuły, opisy i przewodniki każdego języka, zapisane w bazie danych, bez nowego wdrożenia.

## 3.32.0 — 2026-11-13

### Nowości
- **20 nowych szablonów w galerii (razem 24):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Wszystkie narysowane od zera na potrzeby tego projektu, z odcinkiem, na stronie i w aplikacji Windows (gdzie galeria staje się listą rozwijaną).

## 3.31.0 — 2026-11-13

### Nowości
- **Edytor szablonów v2:** cofnij i ponów (Ctrl+Z, Ctrl+Y), duplikuj (Ctrl+D), zmiana kolejności rysowania, dodawanie logo (PNG lub JPG) i **udostępnianie projektu linkiem**: jest przechowywany 90 dni od ostatniego dostępu, bez obrazów i bez danych o osobie udostępniającej (pojawia się tylko, gdy usługa ma bazę danych). Polityka prywatności o tym mówi.
- **Aplikacja Windows 2.5:** dostaje edytor szablonów (menu Dodatki) i przechodzi na Pythona 3.15.

### Ulepszono
- Changelog ma link do pobrania aplikacji Windows.

## 3.30.0 — 2026-11-12

### Nowości
- **Strony „Jak to zrobić”:** dwa pisane poradniki, „Dla szkół” i „Dla stowarzyszeń” (linki w stopce), z instrukcją krok po kroku, jak zorganizować loterię: zaprojektować los, seria na klasę lub sprzedawcę, wydrukować ze znacznikami cięcia, kontrolować sprzedaż i przeprowadzić weryfikowalne losowanie. Są we wszystkich 18 językach i przypominają, by sprawdzić w urzędzie gminy, czy loteria wymaga zezwolenia.

## 3.29.0 — 2026-11-12

### Ulepszono
- **Reklamy po bokach:** gdy reklamy są włączone (na razie nie są), na szerokich ekranach pojawiają się po obu stronach treści, po jednej z każdej strony, stałe i bez przesuwania strony; na innych ekranach jest jeden blok na końcu strony. Nadal nie pojawiają się w edytorze, w wygenerowanych plikach ani w aplikacji Windows.

## 3.28.0 — 2026-11-12

### Nowości
- **Reklamy Google (przygotowane, wyłączone):** strona może pokazywać blok reklam Google (AdSense) na końcu strony głównej, samouczka, „O programie”, losowania i changeloga. Nigdy nie pojawiają się w edytorze, w wygenerowanych plikach, przy weryfikacji losów, w panelu ani w aplikacji Windows, a w Europejskim Obszarze Gospodarczym i Wielkiej Brytanii dopiero po wyborze w komunikacie o zgodzie Google. Polityka prywatności mówi o tym, we wszystkich 18 językach, gdy reklamy są włączone; na razie są wyłączone, dopóki właściciel usługi ich nie skonfiguruje.

## 3.27.0 — 2026-11-12

### Nowości
- **Edytor szablonów:** zamiast szablonu z Canvy zaprojektuj los na stronie (strona „Edytor szablonów”, z linkiem od kroku 1): dodaj teksty, prostokąty, linie i numer 0001 (raz, a przy odcinku dwa razy), przeciągaj każdy element myszą lub strzałkami, zmieniaj kolory, rozmiary i tło, a potem kliknij „Użyj tego szablonu”. Ekran używa czcionki Vera, tej samej co PDF, więc to, co widzisz, to dostaniesz; szkic zostaje tylko w przeglądarce. Teksty nie mogą zawierać ciągów takich jak 0123, które program pomyliłby z numerem losu (ostrzega ekran i serwer).

## 3.26.0 — 2026-11-12

### Nowości
- **Pięć nowych motywów:** Halloween, Plaża, Stara gazeta, Zielony terminal i Plakat cyrkowy, każdy w wersji jasnej i ciemnej. Strona ma teraz 14 motywów; układ jest wszędzie taki sam (zmieniają się tylko kolory i wygląd).

## 3.25.0 — 2026-11-08

### Nowości
- **Jeden adres na język dla wyszukiwarek:** każdy język ma własny adres (/en, /ja/tutorial…) z tytułem, opisem i tekstem w tym języku, a strona podaje Google, które wersje są równoważne (hreflang). Portugalski zostaje pod /. Wybrany język widać teraz w pasku adresu.

## 3.24.1 — 2026-11-08

### Ulepszono
- **Wyrównane pola wyboru:** „Jeden kolor na serię” i pozostałe pola stoją teraz obok tekstu, a nie na drugim końcu karty.

## 3.24.0 — 2026-11-08

### Ulepszono
- **Samouczek ze zrzutami ekranu strony:** podstawowe tematy samouczka pokazują teraz samą stronę, we wszystkich 18 językach, zamiast aplikacji Windows.

## 3.23.0 — 2026-11-08

### Nowości
- **Samouczek i film do każdej funkcji:** samouczek ma temat dla każdej funkcji (serie, lista i arkusz kontrolny, znaczniki cięcia, galeria, własna marka, QR, losowanie, zapisywanie i udostępnianie, instalacja jako aplikacja, motywy), każdy z krótkim filmem nagranym w samym interfejsie, po portugalsku i angielsku.
- **Changelog, Regulamin, Prywatność i Kontakt w 18 językach:** tekst pojawia się w wybranym języku. Changelog ma przetłumaczone streszczenie każdej wersji (pełny jest po portugalsku); teksty prawne to tłumaczenia bez weryfikacji przez native speakerów, a w razie różnic obowiązuje wersja portugalska.
- **Aplikacja Windows 2.4** z tym, co strona zyskała od wersji 3.10: menu „Dodatki” z seriami, prefiksami i kolorem serii, pomijanymi numerami, kolorem numerów, logo, znacznikami cięcia, galerią szablonów, weryfikowalnym losowaniem oraz eksportem listy (CSV) i arkusza kontrolnego; do tego automatyczny wygląd świąteczny w grudniu. Weryfikacja QR i instalacja jako aplikacja zostają tylko na stronie.

## 3.22.0 — 2026-11-08

### Ulepszono
- **Kontrast 9 motywów zmierzony naprawdę:** test w przeglądarce mierzy tekst względem rzeczywistych pikseli tła, w trybie jasnym i ciemnym (WCAG AA); to, co nie przechodziło, poprawiono.
- Duże dekoracyjne numery kroków nie są już czytane przez czytniki ekranu.

## 3.21.0 — 2026-11-08

### Nowości
- **Weryfikowalne losowanie** (strona „Losowanie”): losuje numery z zakresu (z numerami do pominięcia) tak, że każdy może je powtórzyć i uzyskać ten sam wynik, dzięki publicznemu ziarnu. Wszystko dzieje się w przeglądarce, a „Kopiuj link” udostępnia to samo losowanie.
- Metodę opisano krok po kroku, wraz z implementacją referencyjną dającą te same numery co strona.

## 3.20.0 — 2026-11-08

### Nowości
- **QR na każdym losie:** kod QR weryfikacji w rogu każdego losu (szablony z jednym losem), z wyborem rogu i rozmiaru. Skan otwiera stronę potwierdzającą, że ten serwis wydał kod dla tego losu. Podpisany kluczem znanym tylko serwerowi; bez bazy danych. Nie dowodzi wpłaty ani wygranej.
- Pojawia się tylko, gdy właściciel serwisu ustawi klucz. Zamówienia z QR mają limit 10 000 numerów.

## 3.19.0 — 2026-11-08

### Nowości
- **Własna marka:** kolor numerów (każdy szablon; kolor serii ma pierwszeństwo) i **logo** stowarzyszenia na każdym losie (PNG lub JPG do 2 MB, szablony z jednym losem), z rogiem i rozmiarem (10–40 %). PNG zachowuje przezroczystość.
- Logo zostaje tylko w sesji (znika z nią i po „Wyczyść wszystko”) i widać je w podglądzie.

## 3.18.0 — 2026-11-08

### Nowości
- **Galeria szablonów:** wybierz jeden z czterech wzorów (Bosque, Quermesse, Natal i Gala), wpisz tytuł, organizację, do trzech nagród i datę, obejrzyj podgląd i kliknij „Użyj tego szablonu”: szablon i cyfry są gotowe. Każdy wzór to los z odcinkiem.
- Wzory są oryginalne dla tego projektu, w wolnej czcionce Vera. Czcionka ma tylko alfabet łaciński: inne litery wywołują ostrzeżenie.

## 3.17.0 — 2026-11-08

### Nowości
- **Znaczniki cięcia:** pole w panelu arkusza (szablony z jednym losem) rysuje krótkie kreski na marginesach, przedłużające każdą linię cięcia. Potrzeba co najmniej 3 mm marginesu.
- **Odcinek** (numer dwa razy na losie) już działał: teraz jest przetestowany i opisany.
- **Spad** jest już uwzględniany: jeśli PDF z Canvy ma TrimBox mniejszy niż strona, los to tylko to, co jest w środku.

## 3.16.0 — 2026-11-08

### Nowości
- **Eksport listy losów (CSV):** plik dla Excela lub Calc, jeden los w wierszu (seria, numer i puste kolumny Imię, Kontakt, Zapłacono), z prefiksami, seriami i pominiętymi numerami.
- **Arkusz kontrolny sprzedaży (PDF):** tabela A4 do wydruku i ręcznego wypełniania (36 losów na stronie, z polem „zapłacono”). W językach, których liter PDF nie umie zapisać, nagłówki są po angielsku.
- Nic nie jest zapisywane na serwerze: lista powstaje tylko z formularza.

## 3.15.0 — 2026-11-08

### Nowości
- **Serie i prefiksy:** tekst przed cyframi (A- daje A-0001). Przy kilku seriach oddzielonych przecinkami każda powtarza zakres i ma własne PDF. Prefiks dopuszcza litery, spację, kropkę, myślnik i ukośnik (do 6 znaków, bez cyfr).
- **Pomijanie numerów:** 13, 100-110 usuwa te numery z ciągu (podsumowanie, pliki i weryfikacja liczą tylko to, co się drukuje).
- **Osobny kolor dla każdej serii.**
- Wszystko to trafia też do „Kopiuj link” i do podglądu.

## 3.14.0 — 2026-11-08

### Nowości
- **Instalacja jako aplikacja (PWA):** zainstaluj stronę na telefonie lub komputerze; powłoka aplikacji otwiera się nawet offline (generowanie nadal wymaga serwera). Prosty service worker zapisuje tylko stronę, pliki aplikacji i teksty interfejsu i nigdy nie dotyka Twoich plików ani żądań generowania.

## 3.13.0 — 2026-11-08

### Nowości
- **Zapamiętanie pliku z cyframi:** kto wróci za rok, nie musi go powtarzać. Zostaje tylko w Twojej przeglądarce (nigdy na serwerze) i jest używany z nowym szablonem; wybór innego go zastępuje, a „Wyczyść wszystko” usuwa.
- **Kopiuj link:** przycisk kopiujący link z wartościami formularza (od, do, tryb, maksimum na plik, papier, margines i nazwa). Kto go otworzy, zobaczy te same wartości; pliki nigdy nie trafiają do linku.

## 3.12.0 — 2026-11-08

### Nowości
- Strony **Regulamin**, **Polityka prywatności** i **Kontakt**, z linkami w stopce. To wersje tymczasowe, do sprawdzenia z pomocą prawną, zanim serwis zacznie pobierać opłaty.
- **Przycisk darowizny** w stopce: pojawia się tylko, gdy właściciel ustawi link. Adres e-mail kontaktowy i nazwa osoby odpowiedzialnej też pochodzą z konfiguracji serwera, nigdy z kodu.

## 3.11.0 — 2026-11-08

### Nowości
- **Lejek użycia** w panelu administracyjnym: ile zdarzeń jest na każdym etapie (sesja, szablon, cyfry, podgląd, generowanie, pobranie) i jaka część poprzedniego etapu dotarła do następnego. Pokazuje, gdzie ludzie rezygnują. Liczy zdarzenia, nie osoby.

## 3.10.0 — 2026-11-08

### Nowości
- Ta strona: **Changelog**, ze wszystkim, co się zmienia, wersja po wersji.
- W **grudniu** automatycznym motywem jest **Boże Narodzenie** (dla tych, którzy nigdy żadnego nie wybrali). Wybór innego motywu nadal jest zapamiętywany.

### Ulepszono
- Jedna zależność mniej na serwerze (`python-multipart` nie był już używany: pliki przychodzą jako surowe ciało).

## 3.9.0 — 2026-11-08

### Nowości
- Układ dla **dużych ekranów** (4K, ultrapanoramiczne) i **nowych telefonów**: zwarty nagłówek i przyciski 44 px.
- Podgląd pokazuje obraz, gdy przeglądarka nie potrafi wyświetlić PDF na stronie (Chrome na Androidzie).
- Panel administracyjny rejestruje **typ ekranu** (klasa, rozmiar, rodzina), nie zapisując nic osobistego.
- Serwis wywołuje sam siebie co 10 minut, żeby nie zasnąć.

## 3.8.0 — 2026-11-08

### Nowości
- **Panel administracyjny** (tylko dla właściciela, z hasłem) z wykresami i objaśnieniami systemu i użycia: tylko sumy, nigdy dane osobowe.

## 3.7.0 — 2026-11-08

### Nowości
- **SEO**: tytuł, opis i tekst dla każdej strony, `robots.txt`, `sitemap.xml` i prawdziwy błąd 404 dla stron, które nie istnieją.

## 3.6.0 — 2026-11-08

### Ulepszono
- Strona dostarcza **jeden plik JavaScript**, zaciemniony i wstępnie skompresowany: to, co jest przesyłane, jest znacznie mniejsze niż wcześniej.

## 3.5.0 — 2026-11-08

### Nowości
- Motyw **Matrix Gamer**: deszcz zielonych znaków i neonowa poświata.

## 3.4.0 — 2026-11-08

### Ulepszono
- Style przechodzą na **Sass** i wychodzą jako **jeden CSS**. Struktura strony jest taka sama w każdym motywie: motyw zmienia tylko kolory i formatowanie.

## 3.3.0 — 2026-11-07

### Nowości
- **Motywy**: Premiado (nowy wygląd domyślny) i siedem kolejnych (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala i Natal), każdy jasny i ciemny.
- Nowa ikona aplikacji.
