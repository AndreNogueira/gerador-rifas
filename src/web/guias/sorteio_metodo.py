"""A secção «O que entregar à câmara» do guia do sorteio (issue #310), nas 22 línguas: a descrição do método para juntar ao pedido de autorização, que se
imprime pelo browser. A exigência só foi confirmada em Lisboa (`servicos.lisboa.pt`, 2026-12-23: linguagem de programação, algoritmo e, se subsistirem
dúvidas, uma simulação), por isso o texto di-lo e nunca promete que a câmara aceita. O exemplo e o código não estão nos textos: vêm de `EXEMPLO` e
`CODIGO`, que os testes comparam com os vetores de `tests/test_sorteio.py` (um texto traduzido nunca pode mostrar outros números). Sem revisão nativa."""

EXEMPLO = {"de": 1, "ate": 100, "quantos": 3, "codigo": "semente-um", "numeros": (29, 38, 74)}

# o algoritmo de `core/sorteio.py` sem as validações: corre sozinho, só com a biblioteca do Python (sem chavetas: no HTML estático seriam um marcador por preencher)
CODIGO = '''\
from hashlib import sha256

def abaixo_de(m, codigo, i):
    j = 0
    while True:
        texto = codigo + ":" + str(i) + ":" + str(j)
        resumo = sha256(texto.encode("utf-8")).digest()
        x = int.from_bytes(resumo[:8], "big")
        if x < 2**64 - 2**64 % m:
            return x % m
        j += 1

def sortear(de, ate, quantos, codigo, saltar=()):
    n = [x for x in range(de, ate + 1) if x not in saltar]
    for i in range(quantos):
        r = i + abaixo_de(len(n) - i, codigo.strip(), i)
        n[i], n[r] = n[r], n[i]
    return n[:quantos]

print(sortear(1, 100, 3, "semente-um"))  # [29, 38, 74]
'''

METODO = {
    "pt": {
        "titulo": "O que entregar à câmara",
        "intro": "Se o sorteio for feito por computador, quem dá a autorização pode pedir a descrição do método. A Câmara Municipal de Lisboa, por exemplo, pede a linguagem de programação, o algoritmo e, se houver dúvidas, uma simulação. Esta exigência só foi confirmada em Lisboa: pergunte na sua câmara municipal o que tem de entregar. Esta folha descreve o método, não garante a autorização. Pode imprimi-la pelo browser.",
        "dados": "Junte os dados do seu sorteio: o primeiro e o último número, os números saltados, quantos prémios há e a hora a que vai obter o código público do sorteio no drand.",
        "linguagem": "Linguagem de programação: TypeScript, que corre no browser de quem faz o sorteio. O mesmo algoritmo está mais abaixo em Python e dá os mesmos números.",
        "passos": [
            "Escrevem-se por ordem todos os números, do primeiro ao último, sem os que se saltam. N é a quantidade de números da lista.",
            "Para o 1.º prémio calcula-se o SHA-256 do texto «código:0:0» (código público, posição e tentativa). Os primeiros 8 bytes formam um número inteiro x; o resto da divisão de x por N é a posição, a contar do zero, do número que sai.",
            "Para todos os números terem a mesma probabilidade, se x não for menor do que o maior múltiplo de N até 2^64, tenta-se outra vez com «código:0:1», «código:0:2» e assim por diante.",
            "O número que saiu troca de lugar com o 1.º da lista. O prémio seguinte faz-se da mesma forma com a posição seguinte («código:1:0») e só com os números que ainda não saíram: nenhum sai duas vezes.",
        ],
        "exemplo": "Simulação que qualquer pessoa pode repetir na página Sorteio: números de {de} a {ate}, {quantos} prémios, código público «{codigo}». Saem, por esta ordem: {numeros}.",
    },
    "en": {
        "titulo": "What to hand in to the authority",
        "intro": "If the draw is done by computer, whoever grants the licence may ask for a description of the method. Lisbon City Council, in Portugal, for example, asks for the programming language, the algorithm and, if in doubt, a simulation. We have only confirmed this requirement in Lisbon: ask your local authority what you need to hand in. This sheet describes the method; it does not guarantee a licence. You can print it from your browser.",
        "dados": "Add the details of your draw: the first and last number, the skipped numbers, how many prizes there are and the time at which you will get the public draw code from drand.",
        "linguagem": "Programming language: TypeScript, which runs in the browser of whoever does the draw. The same algorithm is given below in Python and produces the same numbers.",
        "passos": [
            "All the numbers are listed in order, from first to last, without the skipped ones. N is how many numbers are on the list.",
            "For the 1st prize, the SHA-256 of the text “code:0:0” (public code, position and attempt) is calculated. The first 8 bytes form a whole number x; the remainder of x divided by N is the position, counting from zero, of the number drawn.",
            "So that no number has a better chance than another, if x is not smaller than the largest multiple of N up to 2^64, it is tried again with “code:0:1”, “code:0:2” and so on.",
            "The number drawn swaps places with the 1st on the list. The next prize is done the same way with the next position (“code:1:0”) and only with the numbers not yet drawn: none can come out twice.",
        ],
        "exemplo": "A simulation anyone can repeat on the Draw page: numbers from {de} to {ate}, {quantos} prizes, public code “{codigo}”. The numbers drawn, in this order: {numeros}.",
    },
    "es": {
        "titulo": "Qué entregar al ayuntamiento",
        "intro": "Si el sorteo se hace por ordenador, quien da la autorización puede pedir la descripción del método. El Ayuntamiento de Lisboa, en Portugal, por ejemplo, pide el lenguaje de programación, el algoritmo y, si hay dudas, una simulación. Solo hemos confirmado esta exigencia en Lisboa: pregunte en su ayuntamiento qué debe entregar. Esta hoja describe el método, no garantiza la autorización. Puede imprimirla desde el navegador.",
        "dados": "Añada los datos de su sorteo: el primer y el último número, los números saltados, cuántos premios hay y la hora a la que obtendrá el código público del sorteo en drand.",
        "linguagem": "Lenguaje de programación: TypeScript, que se ejecuta en el navegador de quien hace el sorteo. El mismo algoritmo está más abajo en Python y da los mismos números.",
        "passos": [
            "Se escriben por orden todos los números, del primero al último, sin los que se saltan. N es la cantidad de números de la lista.",
            "Para el 1.º premio se calcula el SHA-256 del texto «código:0:0» (código público, posición e intento). Los primeros 8 bytes forman un número entero x; el resto de dividir x entre N es la posición, contando desde cero, del número que sale.",
            "Para que ningún número tenga más posibilidades que otro, si x no es menor que el mayor múltiplo de N hasta 2^64, se prueba de nuevo con «código:0:1», «código:0:2» y así sucesivamente.",
            "El número que salió cambia de lugar con el 1.º de la lista. El premio siguiente se hace igual con la posición siguiente («código:1:0») y solo con los números que aún no han salido: ninguno sale dos veces.",
        ],
        "exemplo": "Simulación que cualquiera puede repetir en la página Sorteo: números del {de} al {ate}, {quantos} premios, código público «{codigo}». Salen, por este orden: {numeros}.",
    },
    "fr": {
        "titulo": "Que remettre à la mairie",
        "intro": "Si le tirage est fait par ordinateur, l'autorité qui délivre l'autorisation peut demander la description de la méthode. La mairie de Lisbonne, au Portugal, demande par exemple le langage de programmation, l'algorithme et, en cas de doute, une simulation. Nous n'avons confirmé cette exigence qu'à Lisbonne : demandez à votre mairie ce qu'il faut remettre. Cette feuille décrit la méthode, elle ne garantit pas l'autorisation. Vous pouvez l'imprimer depuis le navigateur.",
        "dados": "Ajoutez les données de votre tirage : le premier et le dernier numéro, les numéros ignorés, le nombre de lots et l'heure à laquelle vous obtiendrez le code public du tirage auprès de drand.",
        "linguagem": "Langage de programmation : TypeScript, exécuté dans le navigateur de la personne qui fait le tirage. Le même algorithme figure plus bas en Python et donne les mêmes numéros.",
        "passos": [
            "On écrit dans l'ordre tous les numéros, du premier au dernier, sans ceux qu'on ignore. N est la quantité de numéros de la liste.",
            "Pour le 1er lot, on calcule le SHA-256 du texte « code:0:0 » (code public, position et essai). Les 8 premiers octets forment un nombre entier x ; le reste de la division de x par N est la position, en comptant à partir de zéro, du numéro tiré.",
            "Pour qu'aucun numéro n'ait plus de chances qu'un autre, si x n'est pas inférieur au plus grand multiple de N jusqu'à 2^64, on recommence avec « code:0:1 », « code:0:2 » et ainsi de suite.",
            "Le numéro tiré échange sa place avec le 1er de la liste. On fait de même pour le lot suivant avec la position suivante (« code:1:0 ») et seulement avec les numéros pas encore tirés : aucun ne sort deux fois.",
        ],
        "exemplo": "Simulation que chacun peut refaire sur la page Tirage : numéros de {de} à {ate}, {quantos} lots, code public « {codigo} ». Sortent, dans cet ordre : {numeros}.",
    },
    "de": {
        "titulo": "Was Sie der Behörde vorlegen",
        "intro": "Wird die Ziehung am Computer durchgeführt, kann die Genehmigungsstelle eine Beschreibung der Methode verlangen. Die Stadt Lissabon in Portugal verlangt zum Beispiel die Programmiersprache, den Algorithmus und im Zweifel eine Simulation. Bestätigt haben wir diese Anforderung nur für Lissabon: Fragen Sie Ihre Behörde, was Sie vorlegen müssen. Dieses Blatt beschreibt die Methode, es garantiert keine Genehmigung. Sie können es im Browser drucken.",
        "dados": "Ergänzen Sie die Daten Ihrer Ziehung: die erste und die letzte Nummer, die übersprungenen Nummern, die Zahl der Preise und die Uhrzeit, zu der Sie den öffentlichen Ziehungscode von drand holen.",
        "linguagem": "Programmiersprache: TypeScript, ausgeführt im Browser der Person, die die Ziehung durchführt. Derselbe Algorithmus steht weiter unten in Python und liefert dieselben Nummern.",
        "passos": [
            "Alle Nummern werden der Reihe nach aufgeschrieben, von der ersten bis zur letzten, ohne die übersprungenen. N ist die Anzahl der Nummern in der Liste.",
            "Für den 1. Preis wird der SHA-256 des Textes „Code:0:0“ (öffentlicher Code, Position und Versuch) berechnet. Die ersten 8 Bytes bilden eine ganze Zahl x; der Rest der Division von x durch N ist die Position der gezogenen Nummer, ab null gezählt.",
            "Damit keine Nummer bessere Chancen hat als eine andere, wird es mit „Code:0:1“, „Code:0:2“ und so weiter erneut versucht, wenn x nicht kleiner ist als das größte Vielfache von N bis 2^64.",
            "Die gezogene Nummer tauscht den Platz mit der 1. der Liste. Der nächste Preis läuft genauso mit der nächsten Position („Code:1:0“) und nur mit den noch nicht gezogenen Nummern: Keine kommt zweimal.",
        ],
        "exemplo": "Simulation, die jeder auf der Seite Ziehung wiederholen kann: Nummern von {de} bis {ate}, {quantos} Preise, öffentlicher Code „{codigo}“. Gezogen werden in dieser Reihenfolge: {numeros}.",
    },
    "it": {
        "titulo": "Che cosa consegnare al comune",
        "intro": "Se l'estrazione si fa al computer, chi rilascia l'autorizzazione può chiedere la descrizione del metodo. Il Comune di Lisbona, in Portogallo, per esempio, chiede il linguaggio di programmazione, l'algoritmo e, in caso di dubbi, una simulazione. Abbiamo confermato questa richiesta solo a Lisbona: chiedi al tuo comune che cosa devi consegnare. Questo foglio descrive il metodo, non garantisce l'autorizzazione. Puoi stamparlo dal browser.",
        "dados": "Aggiungi i dati della tua estrazione: il primo e l'ultimo numero, i numeri saltati, quanti premi ci sono e l'ora in cui otterrai da drand il codice pubblico dell'estrazione.",
        "linguagem": "Linguaggio di programmazione: TypeScript, eseguito nel browser di chi fa l'estrazione. Lo stesso algoritmo è riportato più sotto in Python e dà gli stessi numeri.",
        "passos": [
            "Si scrivono in ordine tutti i numeri, dal primo all'ultimo, senza quelli saltati. N è la quantità di numeri della lista.",
            "Per il 1º premio si calcola lo SHA-256 del testo «codice:0:0» (codice pubblico, posizione e tentativo). I primi 8 byte formano un numero intero x; il resto della divisione di x per N è la posizione, contando da zero, del numero estratto.",
            "Perché nessun numero abbia più possibilità di un altro, se x non è minore del più grande multiplo di N fino a 2^64 si riprova con «codice:0:1», «codice:0:2» e così via.",
            "Il numero estratto si scambia di posto con il 1º della lista. Il premio successivo si fa allo stesso modo con la posizione successiva («codice:1:0») e solo con i numeri non ancora estratti: nessuno esce due volte.",
        ],
        "exemplo": "Simulazione che chiunque può ripetere nella pagina Estrazione: numeri da {de} a {ate}, {quantos} premi, codice pubblico «{codigo}». Escono, in quest'ordine: {numeros}.",
    },
    "nl": {
        "titulo": "Wat u bij de gemeente inlevert",
        "intro": "Gebeurt de trekking per computer, dan kan de instantie die de vergunning verleent om een beschrijving van de methode vragen. De gemeente Lissabon, in Portugal, vraagt bijvoorbeeld de programmeertaal, het algoritme en bij twijfel een simulatie. Wij hebben deze eis alleen voor Lissabon bevestigd: vraag uw gemeente wat u moet inleveren. Dit blad beschrijft de methode; het garandeert geen vergunning. U kunt het vanuit de browser afdrukken.",
        "dados": "Voeg de gegevens van uw trekking toe: het eerste en het laatste nummer, de overgeslagen nummers, het aantal prijzen en het tijdstip waarop u de openbare trekkingscode bij drand ophaalt.",
        "linguagem": "Programmeertaal: TypeScript, uitgevoerd in de browser van wie de trekking doet. Hetzelfde algoritme staat hieronder in Python en geeft dezelfde nummers.",
        "passos": [
            "Alle nummers worden op volgorde opgeschreven, van het eerste tot het laatste, zonder de overgeslagen nummers. N is het aantal nummers in de lijst.",
            "Voor de 1e prijs wordt de SHA-256 van de tekst “code:0:0” (openbare code, positie en poging) berekend. De eerste 8 bytes vormen een geheel getal x; de rest van x gedeeld door N is de positie, geteld vanaf nul, van het getrokken nummer.",
            "Zodat geen nummer meer kans heeft dan een ander, wordt het opnieuw geprobeerd met “code:0:1”, “code:0:2” enzovoort als x niet kleiner is dan het grootste veelvoud van N tot 2^64.",
            "Het getrokken nummer wisselt van plaats met het 1e van de lijst. De volgende prijs gaat net zo met de volgende positie (“code:1:0”) en alleen met de nog niet getrokken nummers: geen enkel nummer komt twee keer uit.",
        ],
        "exemplo": "Simulatie die iedereen op de pagina Trekking kan herhalen: nummers van {de} tot {ate}, {quantos} prijzen, openbare code “{codigo}”. Getrokken worden, in deze volgorde: {numeros}.",
    },
    "pl": {
        "titulo": "Co złożyć w urzędzie",
        "intro": "Jeśli losowanie odbywa się komputerowo, urząd wydający zezwolenie może poprosić o opis metody. Na przykład urząd miasta Lizbona w Portugalii wymaga podania języka programowania, algorytmu i, w razie wątpliwości, symulacji. Potwierdziliśmy ten wymóg tylko w Lizbonie: zapytaj w swoim urzędzie, co trzeba złożyć. Ta karta opisuje metodę, nie gwarantuje zezwolenia. Można ją wydrukować z przeglądarki.",
        "dados": "Dołącz dane swojego losowania: pierwszy i ostatni numer, pominięte numery, liczbę nagród i godzinę, o której pobierzesz publiczny kod losowania z drand.",
        "linguagem": "Język programowania: TypeScript, działający w przeglądarce osoby prowadzącej losowanie. Ten sam algorytm jest poniżej w Pythonie i daje te same numery.",
        "passos": [
            "Zapisuje się po kolei wszystkie numery, od pierwszego do ostatniego, bez pominiętych. N to liczba numerów na liście.",
            "Dla 1. nagrody oblicza się SHA-256 tekstu „kod:0:0” (kod publiczny, pozycja i próba). Pierwsze 8 bajtów tworzy liczbę całkowitą x; reszta z dzielenia x przez N to pozycja wylosowanego numeru, licząc od zera.",
            "Aby żaden numer nie miał większych szans niż inny, jeśli x nie jest mniejsze od największej wielokrotności N do 2^64, próbuje się ponownie z „kod:0:1”, „kod:0:2” i tak dalej.",
            "Wylosowany numer zamienia się miejscem z 1. na liście. Kolejną nagrodę losuje się tak samo, z następną pozycją („kod:1:0”) i tylko spośród numerów jeszcze niewylosowanych: żaden nie wypadnie dwa razy.",
        ],
        "exemplo": "Symulacja, którą każdy może powtórzyć na stronie Losowanie: numery od {de} do {ate}, nagrody: {quantos}, kod publiczny „{codigo}”. Wypadają w tej kolejności: {numeros}.",
    },
    "sv": {
        "titulo": "Vad du lämnar till myndigheten",
        "intro": "Om dragningen görs med dator kan den som ger tillståndet be om en beskrivning av metoden. Lissabons kommun i Portugal ber till exempel om programspråket, algoritmen och, vid tvekan, en simulering. Vi har bara bekräftat kravet i Lissabon: fråga din kommun vad du behöver lämna in. Det här bladet beskriver metoden, det garanterar inget tillstånd. Du kan skriva ut det från webbläsaren.",
        "dados": "Lägg till uppgifterna om din dragning: första och sista numret, de överhoppade numren, antalet vinster och tidpunkten då du hämtar den offentliga dragningskoden från drand.",
        "linguagem": "Programspråk: TypeScript, som körs i webbläsaren hos den som gör dragningen. Samma algoritm finns längre ned i Python och ger samma nummer.",
        "passos": [
            "Alla nummer skrivs upp i ordning, från det första till det sista, utan de överhoppade. N är antalet nummer i listan.",
            "För 1:a vinsten beräknas SHA-256 av texten ”kod:0:0” (offentlig kod, position och försök). De första 8 byten bildar ett heltal x; resten när x delas med N är positionen, räknad från noll, för det dragna numret.",
            "För att inget nummer ska ha större chans än ett annat försöker man igen med ”kod:0:1”, ”kod:0:2” och så vidare om x inte är mindre än den största multipeln av N upp till 2^64.",
            "Det dragna numret byter plats med det 1:a i listan. Nästa vinst dras på samma sätt med nästa position (”kod:1:0”) och bara bland de nummer som ännu inte dragits: inget kommer upp två gånger.",
        ],
        "exemplo": "Simulering som vem som helst kan upprepa på sidan Dragning: nummer från {de} till {ate}, {quantos} vinster, offentlig kod ”{codigo}”. Dras, i denna ordning: {numeros}.",
    },
    "cs": {
        "titulo": "Co odevzdat úřadu",
        "intro": "Pokud losování probíhá na počítači, může úřad, který vydává povolení, chtít popis metody. Například magistrát Lisabonu v Portugalsku požaduje programovací jazyk, algoritmus a v případě pochybností simulaci. Tento požadavek jsme ověřili jen v Lisabonu: zeptejte se na svém úřadě, co máte odevzdat. Tento list popisuje metodu, nezaručuje povolení. Můžete ho vytisknout z prohlížeče.",
        "dados": "Přidejte údaje o svém losování: první a poslední číslo, přeskočená čísla, počet cen a hodinu, kdy získáte veřejný kód losování z drand.",
        "linguagem": "Programovací jazyk: TypeScript, který běží v prohlížeči toho, kdo losuje. Stejný algoritmus je níže v Pythonu a dává stejná čísla.",
        "passos": [
            "Popořadě se vypíší všechna čísla od prvního do posledního, bez přeskočených. N je počet čísel v seznamu.",
            "Pro 1. cenu se spočítá SHA-256 textu „kód:0:0“ (veřejný kód, pozice a pokus). Prvních 8 bajtů tvoří celé číslo x; zbytek po dělení x číslem N je pozice vylosovaného čísla, počítaná od nuly.",
            "Aby žádné číslo nemělo větší šanci než jiné, zkusí se to znovu s „kód:0:1“, „kód:0:2“ a tak dále, pokud x není menší než největší násobek N do 2^64.",
            "Vylosované číslo si vymění místo s 1. v seznamu. Další cena se losuje stejně s další pozicí („kód:1:0“) a jen z dosud nevylosovaných čísel: žádné nevyjde dvakrát.",
        ],
        "exemplo": "Simulace, kterou může kdokoli zopakovat na stránce Losování: čísla od {de} do {ate}, počet cen {quantos}, veřejný kód „{codigo}“. Vyjdou v tomto pořadí: {numeros}.",
    },
    "ro": {
        "titulo": "Ce predați la primărie",
        "intro": "Dacă tragerea se face pe calculator, cine dă autorizația poate cere descrierea metodei. Primăria Lisabona, din Portugalia, de exemplu, cere limbajul de programare, algoritmul și, dacă există îndoieli, o simulare. Am confirmat această cerință doar la Lisabona: întrebați la primăria dumneavoastră ce trebuie să predați. Această foaie descrie metoda, nu garantează autorizația. O puteți tipări din browser.",
        "dados": "Adăugați datele tragerii: primul și ultimul număr, numerele sărite, câte premii sunt și ora la care veți lua codul public al tragerii de la drand.",
        "linguagem": "Limbaj de programare: TypeScript, care rulează în browserul celui care face tragerea. Același algoritm este mai jos în Python și dă aceleași numere.",
        "passos": [
            "Se scriu în ordine toate numerele, de la primul la ultimul, fără cele sărite. N este cantitatea de numere din listă.",
            "Pentru premiul 1 se calculează SHA-256 al textului „cod:0:0” (cod public, poziție și încercare). Primii 8 octeți formează un număr întreg x; restul împărțirii lui x la N este poziția, numărând de la zero, a numărului extras.",
            "Pentru ca niciun număr să nu aibă șanse mai mari decât altul, dacă x nu este mai mic decât cel mai mare multiplu al lui N până la 2^64, se încearcă din nou cu „cod:0:1”, „cod:0:2” și așa mai departe.",
            "Numărul extras își schimbă locul cu primul din listă. Premiul următor se face la fel, cu poziția următoare („cod:1:0”) și doar cu numerele care nu au ieșit încă: niciunul nu iese de două ori.",
        ],
        "exemplo": "Simulare pe care oricine o poate repeta pe pagina Tragere: numere de la {de} la {ate}, {quantos} premii, cod public „{codigo}”. Ies, în această ordine: {numeros}.",
    },
    "el": {
        "titulo": "Τι να καταθέσετε στον δήμο",
        "intro": "Αν η κλήρωση γίνεται με υπολογιστή, όποιος δίνει την άδεια μπορεί να ζητήσει την περιγραφή της μεθόδου. Ο Δήμος Λισαβόνας, στην Πορτογαλία, για παράδειγμα, ζητά τη γλώσσα προγραμματισμού, τον αλγόριθμο και, αν υπάρχουν αμφιβολίες, μια προσομοίωση. Έχουμε επιβεβαιώσει αυτή την απαίτηση μόνο στη Λισαβόνα: ρωτήστε τον δήμο σας τι πρέπει να καταθέσετε. Αυτό το φύλλο περιγράφει τη μέθοδο, δεν εγγυάται την άδεια. Μπορείτε να το εκτυπώσετε από το πρόγραμμα περιήγησης.",
        "dados": "Προσθέστε τα στοιχεία της κλήρωσής σας: τον πρώτο και τον τελευταίο αριθμό, όσους παραλείπονται, πόσα δώρα υπάρχουν και την ώρα που θα πάρετε τον δημόσιο κωδικό κλήρωσης από το drand.",
        "linguagem": "Γλώσσα προγραμματισμού: TypeScript, που εκτελείται στο πρόγραμμα περιήγησης όποιου κάνει την κλήρωση. Ο ίδιος αλγόριθμος υπάρχει πιο κάτω σε Python και δίνει τους ίδιους αριθμούς.",
        "passos": [
            "Γράφονται με τη σειρά όλοι οι αριθμοί, από τον πρώτο ως τον τελευταίο, χωρίς όσους παραλείπονται. N είναι το πλήθος των αριθμών της λίστας.",
            "Για το 1ο δώρο υπολογίζεται το SHA-256 του κειμένου «κωδικός:0:0» (δημόσιος κωδικός, θέση και προσπάθεια). Τα πρώτα 8 byte σχηματίζουν έναν ακέραιο x· το υπόλοιπο της διαίρεσης του x με το N είναι η θέση, μετρώντας από το μηδέν, του αριθμού που κληρώνεται.",
            "Για να μην έχει κανένας αριθμός περισσότερες πιθανότητες από άλλον, αν το x δεν είναι μικρότερο από το μεγαλύτερο πολλαπλάσιο του N ως το 2^64, δοκιμάζεται ξανά με «κωδικός:0:1», «κωδικός:0:2» και ούτω καθεξής.",
            "Ο αριθμός που κληρώθηκε αλλάζει θέση με τον 1ο της λίστας. Το επόμενο δώρο γίνεται με τον ίδιο τρόπο με την επόμενη θέση («κωδικός:1:0») και μόνο με τους αριθμούς που δεν έχουν βγει: κανένας δεν βγαίνει δύο φορές.",
        ],
        "exemplo": "Προσομοίωση που μπορεί να επαναλάβει ο καθένας στη σελίδα Κλήρωση: αριθμοί από {de} ως {ate}, {quantos} δώρα, δημόσιος κωδικός «{codigo}». Βγαίνουν, με αυτή τη σειρά: {numeros}.",
    },
    "ru": {
        "titulo": "Что подать в администрацию",
        "intro": "Если розыгрыш проводится на компьютере, орган, выдающий разрешение, может попросить описание метода. Например, муниципалитет Лиссабона в Португалии просит указать язык программирования, алгоритм и, при сомнениях, провести симуляцию. Мы подтвердили это требование только для Лиссабона: спросите в своей администрации, что нужно подать. Этот лист описывает метод и не гарантирует разрешения. Его можно распечатать из браузера.",
        "dados": "Добавьте данные своего розыгрыша: первый и последний номер, пропущенные номера, число призов и время, когда вы получите публичный код розыгрыша от drand.",
        "linguagem": "Язык программирования: TypeScript, выполняется в браузере того, кто проводит розыгрыш. Тот же алгоритм приведён ниже на Python и даёт те же номера.",
        "passos": [
            "Все номера записываются по порядку, от первого до последнего, без пропущенных. N — количество номеров в списке.",
            "Для 1-го приза вычисляется SHA-256 текста «код:0:0» (публичный код, позиция и попытка). Первые 8 байт образуют целое число x; остаток от деления x на N — это позиция выпавшего номера, считая с нуля.",
            "Чтобы ни у одного номера не было больше шансов, чем у другого, если x не меньше наибольшего кратного N до 2^64, попытка повторяется с «код:0:1», «код:0:2» и так далее.",
            "Выпавший номер меняется местами с 1-м в списке. Следующий приз разыгрывается так же, со следующей позицией («код:1:0») и только среди ещё не выпавших номеров: ни один не выпадет дважды.",
        ],
        "exemplo": "Симуляция, которую любой может повторить на странице «Розыгрыш»: номера от {de} до {ate}, призов: {quantos}, публичный код «{codigo}». Выпадают в таком порядке: {numeros}.",
    },
    "tr": {
        "titulo": "Belediyeye ne vermelisiniz",
        "intro": "Çekiliş bilgisayarla yapılıyorsa izni veren kurum yöntemin açıklamasını isteyebilir. Örneğin Portekiz'deki Lizbon Belediyesi programlama dilini, algoritmayı ve kuşku olursa bir simülasyon ister. Bu koşulu yalnızca Lizbon için doğruladık: ne vermeniz gerektiğini kendi belediyenize sorun. Bu sayfa yöntemi açıklar, izin alınacağını garanti etmez. Tarayıcıdan yazdırabilirsiniz.",
        "dados": "Kendi çekilişinizin bilgilerini ekleyin: ilk ve son numara, atlanan numaralar, ödül sayısı ve herkese açık çekiliş kodunu drand'dan alacağınız saat.",
        "linguagem": "Programlama dili: TypeScript; çekilişi yapan kişinin tarayıcısında çalışır. Aynı algoritma aşağıda Python ile verilmiştir ve aynı numaraları verir.",
        "passos": [
            "İlkinden sonuncusuna kadar bütün numaralar, atlananlar dışında, sırayla yazılır. N, listedeki numara sayısıdır.",
            "1. ödül için “kod:0:0” metninin (herkese açık kod, konum ve deneme) SHA-256 değeri hesaplanır. İlk 8 bayt bir x tam sayısı oluşturur; x'in N'ye bölümünden kalan, çıkan numaranın sıfırdan sayılan konumudur.",
            "Hiçbir numaranın şansı ötekinden fazla olmasın diye, x sayısı N'nin 2^64'e kadarki en büyük katından küçük değilse “kod:0:1”, “kod:0:2” ve böylece devam edilerek yeniden denenir.",
            "Çıkan numara listenin 1. numarasıyla yer değiştirir. Sonraki ödül aynı biçimde bir sonraki konumla (“kod:1:0”) ve yalnızca henüz çıkmamış numaralarla yapılır: hiçbir numara iki kez çıkmaz.",
        ],
        "exemplo": "Çekiliş sayfasında herkesin tekrarlayabileceği simülasyon: {de} ile {ate} arası numaralar, {quantos} ödül, herkese açık kod “{codigo}”. Şu sırayla çıkar: {numeros}.",
    },
    "zh": {
        "titulo": "向主管部门提交什么",
        "intro": "如果用电脑抽奖，发放许可的部门可能会要求说明方法。例如，葡萄牙里斯本市政府要求提供编程语言、算法，如有疑问还要做一次模拟。我们只在里斯本确认过这项要求：请向当地主管部门询问需要提交什么。本页说明方法，不保证获得许可。您可以用浏览器打印。",
        "dados": "请附上您的抽奖数据：第一个和最后一个号码、跳过的号码、奖项数量，以及您从 drand 获取公开抽奖码的时间。",
        "linguagem": "编程语言：TypeScript，在抽奖者的浏览器中运行。同一算法的 Python 版本见下文，得到的号码相同。",
        "passos": [
            "按顺序写出从第一个到最后一个的所有号码，去掉跳过的号码。N 是列表中的号码数量。",
            "对第 1 个奖项，计算文本“抽奖码:0:0”（公开抽奖码、位置、尝试次数）的 SHA-256。前 8 个字节组成一个整数 x；x 除以 N 的余数就是抽中号码的位置（从零开始数）。",
            "为了让每个号码机会相同，如果 x 不小于 2^64 以内 N 的最大倍数，就用“抽奖码:0:1”、“抽奖码:0:2”依次重试。",
            "抽中的号码与列表第 1 个号码互换位置。下一个奖项用下一个位置（“抽奖码:1:0”）同样进行，只在尚未抽中的号码中抽取：任何号码都不会出现两次。",
        ],
        "exemplo": "任何人都可以在“抽奖”页面重复的模拟：号码 {de} 到 {ate}，{quantos} 个奖项，公开抽奖码“{codigo}”。依次抽出：{numeros}。",
    },
    "ja": {
        "titulo": "役所に提出するもの",
        "intro": "コンピューターで抽選する場合、許可を出す機関から方法の説明を求められることがあります。たとえばポルトガルのリスボン市は、プログラミング言語、アルゴリズム、疑問がある場合はシミュレーションを求めています。この要件を確認できたのはリスボンだけです。何を提出すべきかは、お住まいの自治体にお尋ねください。このページは方法を説明するもので、許可を保証するものではありません。ブラウザから印刷できます。",
        "dados": "ご自身の抽選のデータを添えてください：最初と最後の番号、スキップした番号、賞の数、drand から抽選の公開コードを取得する時刻。",
        "linguagem": "プログラミング言語：TypeScript（抽選する人のブラウザで動きます）。同じアルゴリズムを下に Python で示します。結果の番号は同じです。",
        "passos": [
            "最初から最後までの番号を、スキップするものを除いて順に並べます。N は一覧の番号の個数です。",
            "1等では、文字列「コード:0:0」（公開コード、位置、試行回数）の SHA-256 を計算します。先頭の 8 バイトを整数 x とし、x を N で割った余りが、当選番号の位置（0 から数えます）です。",
            "どの番号も同じ確率になるように、x が 2^64 以下で最大の N の倍数より小さくない場合は、「コード:0:1」「コード:0:2」…と順に試し直します。",
            "当選した番号を一覧の 1 番目と入れ替えます。次の賞は、次の位置（「コード:1:0」）で、まだ出ていない番号だけを使って同じように行います。同じ番号が2回出ることはありません。",
        ],
        "exemplo": "「抽選」ページで誰でも繰り返せるシミュレーション：番号 {de}～{ate}、賞の数 {quantos}、公開コード「{codigo}」。この順に出ます：{numeros}。",
    },
    "ko": {
        "titulo": "관청에 제출할 내용",
        "intro": "컴퓨터로 추첨하는 경우 허가 기관이 방법 설명을 요구할 수 있습니다. 예를 들어 포르투갈 리스본시는 프로그래밍 언어, 알고리즘, 의문이 있을 때는 시뮬레이션을 요구합니다. 이 요건은 리스본에서만 확인했습니다. 무엇을 제출해야 하는지 해당 지역 관청에 문의하세요. 이 문서는 방법을 설명할 뿐 허가를 보장하지 않습니다. 브라우저에서 인쇄할 수 있습니다.",
        "dados": "추첨 정보를 함께 적으세요. 첫 번호와 마지막 번호, 건너뛴 번호, 경품 수, drand에서 추첨 공개 코드를 가져올 시각입니다.",
        "linguagem": "프로그래밍 언어: TypeScript이며 추첨하는 사람의 브라우저에서 실행됩니다. 같은 알고리즘이 아래에 Python으로 있고 같은 번호가 나옵니다.",
        "passos": [
            "첫 번호부터 마지막 번호까지 건너뛸 번호를 빼고 순서대로 적습니다. N은 목록에 있는 번호의 개수입니다.",
            "1등 경품에는 문자열 '코드:0:0'(공개 코드, 위치, 시도 횟수)의 SHA-256을 계산합니다. 처음 8바이트가 정수 x가 되고, x를 N으로 나눈 나머지가 뽑힌 번호의 위치(0부터 셈)입니다.",
            "어떤 번호도 더 유리하지 않도록, x가 2^64 이하인 N의 가장 큰 배수보다 작지 않으면 '코드:0:1', '코드:0:2' 순으로 다시 시도합니다.",
            "뽑힌 번호는 목록의 첫 번째 번호와 자리를 바꿉니다. 다음 경품은 다음 위치('코드:1:0')로, 아직 나오지 않은 번호만으로 똑같이 진행합니다. 같은 번호는 두 번 나오지 않습니다.",
        ],
        "exemplo": "추첨 페이지에서 누구나 다시 해 볼 수 있는 시뮬레이션: 번호 {de}~{ate}, 경품 {quantos}개, 공개 코드 「{codigo}」. 다음 순서로 나옵니다: {numeros}.",
    },
    "hi": {
        "titulo": "स्थानीय निकाय को क्या देना है",
        "intro": "अगर ड्रॉ कंप्यूटर से होता है, तो अनुमति देने वाला विभाग तरीक़े का विवरण माँग सकता है। उदाहरण के लिए, पुर्तगाल की लिस्बन नगरपालिका प्रोग्रामिंग भाषा, एल्गोरिद्म और संदेह होने पर एक सिमुलेशन माँगती है। यह शर्त हमने सिर्फ़ लिस्बन में पक्की की है: आपको क्या देना है, यह अपने स्थानीय निकाय से पूछें। यह पन्ना तरीक़ा बताता है, अनुमति की गारंटी नहीं देता। इसे ब्राउज़र से छापा जा सकता है।",
        "dados": "अपने ड्रॉ की जानकारी जोड़ें: पहला और आख़िरी नंबर, छोड़े गए नंबर, कितने इनाम हैं और वह समय जब आप drand से ड्रॉ का सार्वजनिक कोड लेंगे।",
        "linguagem": "प्रोग्रामिंग भाषा: TypeScript, जो ड्रॉ करने वाले के ब्राउज़र में चलती है। वही एल्गोरिद्म नीचे Python में है और वही नंबर देता है।",
        "passos": [
            "पहले से आख़िरी तक सभी नंबर क्रम से लिखे जाते हैं, छोड़े गए नंबरों के बिना। N सूची के नंबरों की गिनती है।",
            "पहले इनाम के लिए «कोड:0:0» (सार्वजनिक कोड, स्थान और प्रयास) का SHA-256 निकाला जाता है। पहले 8 बाइट एक पूर्णांक x बनाते हैं; x को N से भाग देने पर बचा शेष, शून्य से गिनकर, निकले नंबर का स्थान है।",
            "किसी नंबर की संभावना दूसरे से ज़्यादा न हो, इसलिए अगर x, 2^64 तक N के सबसे बड़े गुणज से छोटा नहीं है, तो «कोड:0:1», «कोड:0:2» और इसी तरह आगे फिर कोशिश की जाती है।",
            "निकला नंबर सूची के पहले नंबर से जगह बदलता है। अगला इनाम इसी तरह अगले स्थान («कोड:1:0») से और सिर्फ़ उन नंबरों से निकलता है जो अभी नहीं निकले: कोई नंबर दो बार नहीं निकलता।",
        ],
        "exemplo": "ड्रॉ पेज पर कोई भी यह सिमुलेशन दोहरा सकता है: नंबर {de} से {ate}, {quantos} इनाम, सार्वजनिक कोड «{codigo}»। इस क्रम में निकलते हैं: {numeros}।",
    },
    "ca": {
        "titulo": "Què cal lliurar a l'ajuntament",
        "intro": "Si el sorteig es fa per ordinador, qui dona l'autorització pot demanar la descripció del mètode. L'Ajuntament de Lisboa, a Portugal, per exemple, demana el llenguatge de programació, l'algorisme i, si hi ha dubtes, una simulació. Només hem confirmat aquesta exigència a Lisboa: pregunteu al vostre ajuntament què heu de lliurar. Aquest full descriu el mètode, no garanteix l'autorització. El podeu imprimir des del navegador.",
        "dados": "Afegiu les dades del vostre sorteig: el primer i l'últim número, els números omesos, quants premis hi ha i l'hora en què obtindreu el codi públic del sorteig de drand.",
        "linguagem": "Llenguatge de programació: TypeScript, que s'executa al navegador de qui fa el sorteig. El mateix algorisme és més avall en Python i dona els mateixos números.",
        "passos": [
            "S'escriuen per ordre tots els números, del primer a l'últim, sense els omesos. N és la quantitat de números de la llista.",
            "Per al 1r premi es calcula el SHA-256 del text «codi:0:0» (codi públic, posició i intent). Els primers 8 bytes formen un nombre enter x; el residu de dividir x per N és la posició, comptant des de zero, del número que surt.",
            "Perquè cap número no tingui més possibilitats que un altre, si x no és més petit que el múltiple més gran de N fins a 2^64, es torna a provar amb «codi:0:1», «codi:0:2» i així successivament.",
            "El número que ha sortit canvia de lloc amb el 1r de la llista. El premi següent es fa igual amb la posició següent («codi:1:0») i només amb els números que encara no han sortit: cap no surt dues vegades.",
        ],
        "exemplo": "Simulació que qualsevol persona pot repetir a la pàgina Sorteig: números del {de} al {ate}, {quantos} premis, codi públic «{codigo}». Surten, per aquest ordre: {numeros}.",
    },
    "uk": {
        "titulo": "Що подати до місцевої влади",
        "intro": "Якщо розіграш проводять на комп'ютері, орган, що видає дозвіл, може попросити опис методу. Наприклад, муніципалітет Лісабона в Португалії просить вказати мову програмування, алгоритм і, за наявності сумнівів, провести симуляцію. Ми підтвердили цю вимогу лише для Лісабона: запитайте у своїй місцевій владі, що треба подати. Цей аркуш описує метод і не гарантує дозволу. Його можна надрукувати з браузера.",
        "dados": "Додайте дані свого розіграшу: перший і останній номер, пропущені номери, кількість призів і час, коли ви отримаєте публічний код розіграшу від drand.",
        "linguagem": "Мова програмування: TypeScript, виконується в браузері того, хто проводить розіграш. Той самий алгоритм наведено нижче мовою Python, і він дає ті самі номери.",
        "passos": [
            "Усі номери записують по порядку, від першого до останнього, без пропущених. N — кількість номерів у списку.",
            "Для 1-го призу обчислюють SHA-256 тексту «код:0:0» (публічний код, позиція та спроба). Перші 8 байтів утворюють ціле число x; остача від ділення x на N — це позиція витягнутого номера, рахуючи від нуля.",
            "Щоб жоден номер не мав більших шансів за інший, якщо x не менше за найбільше кратне N до 2^64, пробують ще раз із «код:0:1», «код:0:2» і так далі.",
            "Витягнутий номер міняється місцем із 1-м у списку. Наступний приз розігрують так само, з наступною позицією («код:1:0») і лише серед номерів, які ще не випали: жоден не випаде двічі.",
        ],
        "exemplo": "Симуляція, яку будь-хто може повторити на сторінці «Розіграш»: номери від {de} до {ate}, призів: {quantos}, публічний код «{codigo}». Випадають у такому порядку: {numeros}.",
    },
    "id": {
        "titulo": "Apa yang diserahkan ke pemda",
        "intro": "Jika pengundian dilakukan dengan komputer, pemberi izin dapat meminta uraian metodenya. Pemerintah Kota Lisboa di Portugal, misalnya, meminta bahasa pemrograman, algoritma, dan simulasi jika ada keraguan. Kami hanya memastikan persyaratan ini di Lisboa: tanyakan kepada pemerintah daerah Anda apa yang harus diserahkan. Lembar ini menjelaskan metodenya, bukan jaminan izin. Anda dapat mencetaknya dari browser.",
        "dados": "Tambahkan data pengundian Anda: nomor pertama dan terakhir, nomor yang dilewati, jumlah hadiah, dan waktu Anda akan mengambil kode publik undian dari drand.",
        "linguagem": "Bahasa pemrograman: TypeScript, yang berjalan di browser orang yang mengundi. Algoritma yang sama ada di bawah dalam Python dan menghasilkan nomor yang sama.",
        "passos": [
            "Semua nomor ditulis berurutan, dari yang pertama sampai terakhir, tanpa nomor yang dilewati. N adalah banyaknya nomor dalam daftar.",
            "Untuk hadiah ke-1 dihitung SHA-256 dari teks “kode:0:0” (kode publik, posisi, dan percobaan). Delapan byte pertama membentuk bilangan bulat x; sisa pembagian x dengan N adalah posisi nomor yang keluar, dihitung dari nol.",
            "Agar tidak ada nomor yang peluangnya lebih besar, jika x tidak lebih kecil dari kelipatan N terbesar hingga 2^64, dicoba lagi dengan “kode:0:1”, “kode:0:2”, dan seterusnya.",
            "Nomor yang keluar bertukar tempat dengan nomor ke-1 dalam daftar. Hadiah berikutnya dilakukan dengan cara yang sama memakai posisi berikutnya (“kode:1:0”) dan hanya dengan nomor yang belum keluar: tidak ada nomor yang keluar dua kali.",
        ],
        "exemplo": "Simulasi yang dapat diulang siapa pun di halaman Pengundian: nomor {de} sampai {ate}, {quantos} hadiah, kode publik “{codigo}”. Yang keluar, sesuai urutan: {numeros}.",
    },
    "vi": {
        "titulo": "Cần nộp gì cho chính quyền",
        "intro": "Nếu bốc thăm bằng máy tính, nơi cấp phép có thể yêu cầu mô tả phương pháp. Chẳng hạn, chính quyền thành phố Lisbon ở Bồ Đào Nha yêu cầu nêu ngôn ngữ lập trình, thuật toán và, nếu còn nghi ngờ, một lần mô phỏng. Chúng tôi mới chỉ xác nhận yêu cầu này ở Lisbon: hãy hỏi chính quyền địa phương xem bạn phải nộp gì. Trang này mô tả phương pháp, không bảo đảm được cấp phép. Bạn có thể in trang từ trình duyệt.",
        "dados": "Hãy kèm theo dữ liệu của lần bốc thăm: số đầu và số cuối, các số bỏ qua, có bao nhiêu giải và giờ bạn sẽ lấy mã bốc thăm công khai từ drand.",
        "linguagem": "Ngôn ngữ lập trình: TypeScript, chạy trong trình duyệt của người bốc thăm. Cùng thuật toán đó được viết bằng Python bên dưới và cho ra các số giống hệt.",
        "passos": [
            "Viết theo thứ tự tất cả các số, từ số đầu đến số cuối, trừ các số bỏ qua. N là số lượng số trong danh sách.",
            "Với giải thứ 1, tính SHA-256 của chuỗi “mã:0:0” (mã công khai, vị trí và lần thử). 8 byte đầu tạo thành số nguyên x; số dư khi chia x cho N là vị trí của số trúng, đếm từ không.",
            "Để không số nào có cơ hội cao hơn số khác, nếu x không nhỏ hơn bội số lớn nhất của N tính đến 2^64 thì thử lại với “mã:0:1”, “mã:0:2” và cứ thế tiếp tục.",
            "Số trúng đổi chỗ với số thứ 1 trong danh sách. Giải tiếp theo làm tương tự với vị trí tiếp theo (“mã:1:0”) và chỉ với các số chưa ra: không số nào ra hai lần.",
        ],
        "exemplo": "Lần mô phỏng ai cũng có thể lặp lại trên trang Bốc thăm: các số từ {de} đến {ate}, {quantos} giải, mã công khai “{codigo}”. Kết quả theo thứ tự: {numeros}.",
    },
}


def metodo(lingua: str) -> dict:
    """A secção na `lingua`, com o exemplo já escrito e os dados dele à parte (para a ligação que o repete em `/sorteio`)."""
    d = METODO[lingua]
    numeros = ", ".join(str(n) for n in EXEMPLO["numeros"])
    e = {k: EXEMPLO[k] for k in ("de", "ate", "quantos", "codigo")}
    return {**{k: d[k] for k in ("titulo", "intro", "dados", "linguagem")}, "passos": list(d["passos"]),
            "exemplo": d["exemplo"].format(**e, numeros=numeros), "codigo": CODIGO,
            "ligacao": f"/sorteio?de={e['de']}&ate={e['ate']}&n={e['quantos']}&s={e['codigo']}"}
