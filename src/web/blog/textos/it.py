ARTIGOS = {
    "passos": {
        "titulo": "Come fare biglietti di lotteria numerati in 4 passaggi",
        "resumo": "Guida completa al generatore: caricare il modello, scegliere i numeri, creare il PDF, controllare le vendite ed estrarre il vincitore, senza account.",
        "seccoes": [
            {"titulo": "Prima di cominciare", "paragrafos": [
                "Una lotteria mette insieme tre lavori: fare i biglietti, sapere chi ha preso ogni numero ed estrarre il vincitore senza discussioni. Questo articolo segue questo ordine, con un esempio che puoi copiare: un'associazione che vuole 1000 biglietti per la festa d'estate.",
                "Ti serve un computer o un telefono con un browser. Non serve un account. La licenza per la lotteria si chiede all'autorità locale, perché le regole cambiano da un paese all'altro. Verificalo prima di vendere il primo biglietto.",
                "Se usi un tuo disegno, prepara due file: il modello del biglietto in PDF e un secondo file con le cifre da 0 a 9 nello stesso carattere. Se non hai nessun disegno, sul sito ce ne sono {desenhos} già pronti.",
            ]},
            {"titulo": "Passaggio 1: il modello del biglietto", "paragrafos": [
                "Apri la pagina {criar:per creare le lotterie}. In Canva, o in un altro programma, scrivi il numero di esempio 0001 sulla matrice e sulla parte principale del biglietto, poi esporta in PDF. Il numero deve essere testo, non un'immagine. Viene usata solo la prima pagina.",
                "Puoi fornire un biglietto singolo oppure un foglio già composto con 0001, 0002, 0003 e così via. Quando il modello ha un solo biglietto, il generatore riempie il foglio con tutte le copie che ci stanno e mostra i campi {t:lay_papel}, {t:lay_margem} e {t:lay_por_folha}. Se ci stanno più di 24 biglietti, ti avvisa che saranno piccoli e difficili da ritagliare.",
                "Senza disegno hai due strade nello stesso passaggio: la galleria dei {modelos:modelli pronti} oppure l'{editor}. In entrambi i casi le cifre sono già pronte e puoi saltare il passaggio 2.",
            ]},
            {"titulo": "Passaggio 2: il carattere dei numeri", "paragrafos": [
                "Il generatore scrive i numeri con lo stesso carattere del tuo disegno, quindi ha bisogno di vedere tutte e dieci le cifre. La scelta migliore è un PDF con il testo 0123456789, nello stesso carattere e spessore, perché il risultato resta nitido a ogni dimensione. Va bene anche un PNG o un JPG, con le cifre su una riga e un piccolo spazio tra una e l'altra. Ogni file può arrivare fino a {upload_mb} MB.",
                "Dopo aver caricato i due file, l'analisi ti dice quanti biglietti trova per pagina e quali numeri di esempio ha letto. Se non trova lo 0001, torna al disegno e controlla che il numero sia testo.",
            ]},
            {"titulo": "Passaggio 3: i numeri", "paragrafos": [
                "Nell'esempio dell'associazione, scrivi 1 in {t:de} e 1000 in {t:ate}. Il campo {t:algarismos} indica con quante cifre si scrive: con 4, il primo biglietto esce 0001. Se vuoi vendere blocchetti diversi, scrivi un prefisso in {t:web_prefixos}: A- dà A-0001. Con A- e B-, ogni serie ripete l'intervallo e ha i suoi PDF. In {t:web_saltar} puoi togliere dei numeri, per esempio 13, 100-110.",
                "Se tagli i fogli con la taglierina, attiva {t:web_marcas}. Se scrivi il prezzo in {t:web_preco_cada}, il sito mostra quanto rende la lotteria se vendi tutto. Con 1000 biglietti a 2 euro si fanno 2000 euro, prima di togliere le spese.",
                "Ci sono due modi per ricevere il risultato. {t:modo_varios} divide il lavoro in file con un numero massimo di numeri, che deve essere un multiplo dei biglietti per foglio. {t:modo_unico} mette tutto in un unico file.",
            ]},
            {"titulo": "Passaggio 4: generare e stampare", "paragrafos": [
                "Scrivi il {t:nome_ficheiros}, che è obbligatorio. Premi {t:previa} per vedere il primo foglio con numeri veri e controllare carattere, dimensione e posizione. Poi premi {t:gerar}. Ogni PDF viene verificato alla fine: pagine e numeri.",
                "Se esce un solo file, scarichi un PDF. Se ne escono più, scarichi uno ZIP con tutti. I nomi seguono quello che hai scritto, con l'intervallo, per esempio «Festa d'estate - 0001 - 0300.pdf». In stampa scegli «Dimensioni effettive» o 100 %, mai «Adatta alla pagina», altrimenti i biglietti cambiano misura.",
            ]},
            {"titulo": "Controllare le vendite", "paragrafos": [
                "Numerare è metà del lavoro. {t:web_exportar_csv} produce un file che si apre in Excel o in Calc, con un biglietto per riga e colonne vuote per il nome, il contatto e il pagamento. {t:web_folha_controlo} dà lo stesso in PDF, da stampare e compilare a mano a un banchetto senza computer.",
                "Il pulsante {t:web_copiar_ligacao} copia un indirizzo con i numeri e le opzioni che hai scelto. Non porta con sé il tuo modello né le cifre: chi lo apre deve caricare i file. È utile per passare le impostazioni a un collega o per non doverle riscrivere.",
            ]},
            {"titulo": "L'estrazione e gli altri strumenti", "paragrafos": [
                "Dopo la chiusura delle vendite, usa la pagina dell'{sorteio:estrazione}. Scrivi il primo e l'ultimo numero, togli quelli non venduti e usa un codice pubblico che nessuno controlla. Chiunque può ripetere il calcolo e verificare il risultato.",
                "Intorno alla lotteria ci sono altri strumenti: il {calculadora} per fissare il prezzo, il {cartaz} per annunciarla, il {precario} per il banco del cibo e il {calendario}. Il sito è disponibile in {n_linguas} lingue. Se preferisci imparare con le immagini, segui il {tutorial:tutorial passo passo}.",
            ]},
            {"titulo": "Lista per il giorno della stampa", "paragrafos": ["Prima di mandare tutto in stampa, dedica cinque minuti a questo:"], "lista": [
                "Licenza o comunicazione confermata, se serve.",
                "Data dell'estrazione, premi e contatto visibili sul biglietto.",
                "Anteprima controllata, con le cifre nel carattere giusto.",
                "Un foglio di prova stampato al 100 % e misurato con un righello.",
                "Elenco CSV o foglio di controllo scaricato.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Disegnare un biglietto di lotteria senza programmi",
        "resumo": "Non hai Canva? Disegna il biglietto nell'editor del sito: testi, forme, matrice e numero. Parti da zero o da un esempio e genera il PDF numerato.",
        "seccoes": [
            {"titulo": "Quando l'editor è la scelta giusta", "paragrafos": [
                "L'{editor} serve a chi ha bisogno di un biglietto entro pochi giorni e non vuole imparare un programma di grafica. Disegni nel browser, con il mouse o con il dito, e il risultato entra direttamente nel generatore come tuo modello.",
                "Se hai già un disegno di Canva che ti piace, non ti serve l'editor: esportalo in PDF e caricalo. Se vuoi solo scrivere il titolo e i premi in un layout già fatto, la galleria dei {modelos:modelli pronti} è più veloce. L'editor sta nel mezzo: libertà di mettere ogni elemento dove vuoi, senza installare niente.",
            ]},
            {"titulo": "Partire da zero o da un esempio", "paragrafos": [
                "Il pulsante {t:web_editor_modelo} mette sullo schermo un biglietto completo: nome dell'associazione e luogo, titolo, due premi, la data dell'estrazione, il numero al suo posto e una matrice per chi vende. Sono testi di esempio da sostituire. Per la maggior parte delle lotterie è più facile modificare questo che partire da zero.",
                "Se preferisci partire da una pagina bianca, gli elementi sono pochi e bastano:",
            ], "lista": [
                "{t:web_editor_texto}, con dimensione, colore, grassetto e allineamento.",
                "{t:web_editor_retangulo}, per cornici e fasce di colore.",
                "{t:web_editor_linha}, per esempio per segnare dove si stacca la matrice.",
                "{t:web_editor_numero}, il numero di esempio che il generatore sostituirà.",
                "{t:web_editor_imagem}, per il logo, in PNG o JPG fino a 1 MB.",
            ]},
            {"titulo": "Il numero e la matrice", "paragrafos": [
                "C'è una regola da ricordare. Il numero 0001 compare una volta, o due se il biglietto ha la matrice. Con la matrice, lo stesso numero esce su entrambi i lati: uno resta a chi vende e l'altro va con chi compra. Il giorno dell'estrazione è questo che risolve i dubbi.",
                "Gli altri testi non possono contenere sequenze come 0123, perché il generatore le scambierebbe per il numero del biglietto. Le date non sono un problema. In un numero di telefono, un gruppo isolato che inizia con zero, come il 000 di «06 000 123 45», viene rifiutato: scrivi il numero senza spazi.",
            ]},
            {"titulo": "Sistemare gli elementi", "paragrafos": [
                "Trascina ogni elemento al suo posto. Se qualcosa è nascosto dietro un rettangolo, usa {t:web_editor_frente}. Per ripetere una riga di premio, usa {t:web_editor_duplicar} e cambia solo il testo. Se sbagli, ci sono {t:web_editor_desfazer} e {t:web_editor_refazer}. Puoi anche scegliere il colore di sfondo, ruotare un testo di 90 gradi (utile su una matrice stretta) e cambiare la dimensione del biglietto.",
                "Un consiglio pratico: pochi colori e caratteri grandi. Un biglietto della lotteria si legge in mano, spesso di fretta. Metti in evidenza il premio principale, rendi ben visibile la data e lascia spazio intorno al numero.",
            ]},
            {"titulo": "Passare al generatore", "paragrafos": [
                "Quando sei soddisfatto, premi {t:web_galeria_usar}. Il layout diventa il tuo modello, le cifre sono pronte e ti resta solo da {criar:scegliere i numeri}. Da lì in poi è come per qualsiasi altra lotteria: intervallo, prefisso se lo vuoi, segni di taglio, anteprima e PDF.",
                "Ad esempio, una classe vuole 200 biglietti. Disegni il biglietto con la matrice, scegli da 1 a 200, controlli il foglio nell'anteprima e generi. Se entrano 5 biglietti per foglio, stampi 40 fogli. Se ne entrano 8, ne stampi 25.",
                "Prima di stampare tutto, stampa il primo foglio al 100 %, ritaglia un biglietto e verifica che la dimensione sia giusta e che il testo piccolo si legga. È il momento di tornare all'editor, non dopo aver ritagliato i 40 fogli.",
            ]},
            {"titulo": "Cosa scrivere su un biglietto", "paragrafos": [
                "L'editor non ti obbliga a niente, quindi conviene avere una lista a portata di mano mentre disegni. Sulla parte che porta via chi compra, scrivi chi organizza, il titolo della lotteria, il prezzo, i premi, la data, l'ora e il luogo dell'estrazione, e il numero. Se la licenza ha un numero, scrivilo anche; chiedi all'autorità locale che cosa deve riportare il biglietto.",
                "Sulla matrice l'essenziale sono il numero e uno spazio bianco per scrivere a mano il nome e il contatto di chi compra. Disegna due linee lunghe per questo. Lascia un margine tra i testi e il bordo, così un taglio storto non porta via delle lettere.",
            ]},
            {"titulo": "Salvare il disegno per dopo", "paragrafos": [
                "Quando il servizio lo consente, il pulsante {t:web_editor_partilhar} copia un link al disegno. Resta salvato per 90 giorni, senza le immagini, e chiunque abbia il link può aprirlo, quindi non scriverci dati personali. È un buon modo per chiedere a un collega di rileggere i testi.",
                "Se la tiratura è grande, leggi anche la {graficas:guida alla stampa in tipografia}: qualche controllo su margini e taglio può evitare una ristampa.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Modelli di lotteria pronti, senza Canva",
        "resumo": "Ci sono {desenhos} disegni di biglietti con matrice già nel generatore. Scegline uno, scrivi titolo, premi e data, ed esci con il PDF numerato da stampare.",
        "seccoes": [
            {"titulo": "Un disegno finito, niente da esportare", "paragrafos": [
                "Fare un biglietto da zero richiede tempo, e azzeccare la matrice ne richiede ancora di più. Per questo il generatore include {desenhos} disegni originali, già con matrice e con il numero al suo posto. Non ti servono Canva, un PDF esportato né il file delle cifre: ci pensa la galleria.",
                "Ci sono disegni per Natale, Pasqua, carnevale, le feste d'estate e la vendemmia, altri per scuole, pompieri e calcio, e alcuni più neutri, come Gala o Minimalista. Puoi vederli tutti nella pagina dei {modelos:modelli di lotteria}.",
            ]},
            {"titulo": "Aprire la galleria e scegliere", "paragrafos": [
                "Nella pagina {criar:per creare le lotterie}, premi {t:web_galeria}. Scorri i disegni e scegli quello più adatto all'occasione. Pensa anche alla stampante: gli sfondi chiari consumano meno inchiostro, e in bianco e nero un disegno molto contrastato regge meglio.",
            ]},
            {"titulo": "Compilare i tuoi dati", "paragrafos": ["Ogni disegno chiede solo poche cose:"], "lista": [
                "{t:web_galeria_titulo}: per esempio, «Lotteria di Natale».",
                "{t:web_galeria_organizacao}: l'associazione, la classe o la parrocchia.",
                "{t:web_galeria_premios}: da 3 a 10 riquadri, secondo quello che scegli in {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: scelta dal calendario o scritta a mano.",
                "Il prezzo del biglietto e il numero della licenza, se li vuoi stampati.",
            ]},
            {"titulo": "Data, premi e caratteri", "paragrafos": [
                "La data può uscire nel formato della tua lingua, con una scritta davanti, come «Estrazione il». Tutti i premi hanno la stessa dimensione di carattere, che si rimpicciolisce quando sono tanti o lunghi, quindi scrivi in modo breve: «Cesto di Natale» si legge meglio di una frase. I testi possono stare in alfabeto latino, greco o cirillico, e anche in cinese, giapponese o coreano. In hindi, arabo o ebraico compare un avviso, perché i disegni non hanno quei caratteri.",
                "Il numero della licenza è facoltativo e viene stampato in piccolo. Il sito non lo verifica: chiedi all'autorità locale che cosa deve riportare il biglietto.",
            ]},
            {"titulo": "Quanti biglietti per foglio", "paragrafos": [
                "In {t:web_galeria_tamanho} ci sono tre scelte. Con 5 per foglio A4 ogni biglietto misura circa 189 per 54 mm, comodo per scrivere nome e telefono sul biglietto. Con 8 sono circa 98 per 70 mm e con 10 circa 98 per 56 mm, il che fa risparmiare carta.",
                "Per 500 biglietti: a 5 per foglio sono 100 fogli, a 8 sono 63 e a 10 sono 50. In una lotteria piccola la differenza è poca; in una grande vale la pena pensarci.",
                "Un dettaglio se scegli 8 per foglio: il massimo di numeri per file deve essere un multiplo di 8, e il valore abituale, 300, non lo è. Il sito lo segnala e propone 296.",
            ]},
            {"titulo": "Dal disegno al PDF", "paragrafos": [
                "Controlla l'anteprima e, quando è a posto, premi {t:web_galeria_usar}. Il disegno diventa il tuo biglietto, esattamente come se avessi caricato un PDF tuo. Poi scegli {t:de} e {t:ate}, un prefisso se vendi per blocchetti, {t:web_marcas} se tagli a mano, il nome dei file e {t:gerar}.",
                "Se lasci vuoti i campi di testo, il sito chiede se vuoi usare il testo d'esempio. Leggi bene quella domanda: nessuno vuole stampare 500 biglietti con premi inventati.",
                "In stampa scegli «Dimensioni effettive» o 100 %. Per biglietti che andranno in tasca, la carta da 160 g/m² resiste meglio di quella normale; verifica che cosa accetta la tua stampante.",
            ]},
            {"titulo": "Un esempio dall'inizio alla fine", "paragrafos": [
                "Il comitato di una festa di quartiere vuole vendere 400 biglietti a 1 euro, con un cesto, un prosciutto e una bottiglia di vino come premi. Apre la galleria, sceglie Arraial, scrive il titolo e il nome del comitato, i tre premi, la data dell'ultimo giorno di festa e il prezzo. Sceglie 5 biglietti per foglio.",
                "Dopo aver usato il disegno, inserisce i numeri da 1 a 400, attiva i segni di taglio e dà ai file il nome «Arraial». Escono 80 fogli in due PDF, il primo con 300 numeri e il secondo con 100, in uno ZIP. Stampa, ritaglia un foglio alla volta e consegna a ogni venditore un blocchetto da 20 biglietti, annotando sul foglio di controllo chi ha quale blocchetto.",
            ]},
            {"titulo": "Se la galleria non basta", "paragrafos": [
                "I disegni pronti permettono di cambiare il testo, il colore dei numeri e aggiungere un logo, ma non di spostare gli elementi. Se ti serve questo, usa l'{editor} per disegnare il tuo, oppure fallo nel programma che preferisci e carica il PDF.",
                "Quando i biglietti sono pronti, un {cartaz} con gli stessi premi e la stessa data aiuta a venderli.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numerare migliaia di biglietti senza copiare le pagine",
        "resumo": "Come numerare 5000 biglietti o più: file separati, conteggio dei fogli, serie per i venditori, taglio, controllo delle vendite e tipografia.",
        "seccoes": [
            {"titulo": "Il problema delle lotterie grandi", "paragrafos": [
                "Con cinquanta biglietti si possono ancora scrivere i numeri a mano. Con 5000, duplicare pagine in un programma di grafica e cambiare numero per numero richiede ore, e basta una distrazione per avere due biglietti uguali. Il giorno dell'estrazione, due proprietari per lo stesso numero è la cosa peggiore che possa succedere.",
                "Il generatore fa il contrario: disegna il biglietto una volta sola e scrive ogni numero al suo posto. Accetta fino a {max_numeros} numeri per richiesta.",
            ]},
            {"titulo": "Preparare la richiesta", "paragrafos": [
                "Nella pagina {criar:per creare le lotterie}, carica il modello in PDF e il file delle cifre, oppure scegli un disegno dalla galleria. Poi scrivi 1 in {t:de} e 5000 in {t:ate}. Controlla {t:algarismos}: con 4, il primo esce 0001 e l'ultimo 5000. Se vuoi cinque cifre su ogni biglietto, scrivi 5.",
                "Prima di generare, il riepilogo sotto i campi dice quanti numeri, quanti PDF e quanti fogli usciranno. È il posto giusto per accorgersi di uno zero in più.",
            ]},
            {"titulo": "Quanti fogli", "paragrafos": [
                "Il numero di fogli dipende da quanti biglietti entrano in ciascuno. Per 5000 biglietti:",
            ], "lista": [
                "5 per foglio: 1000 fogli.",
                "8 per foglio: 625 fogli.",
                "10 per foglio: 500 fogli.",
            ]},
            {"titulo": "Perché escono più PDF", "paragrafos": [
                "Di default è selezionato {t:modo_varios}, con un massimo di 300 numeri per file. Con 5000 biglietti e 5 per foglio escono 17 file: sedici con 300 numeri e l'ultimo con gli ultimi 200, dal 4801 al 5000. La numerazione continua da un file all'altro, e tutto si scarica in uno ZIP.",
                "I file piccoli sono utili: ne consegni uno a ogni volontario, ristampi solo quello che si è inceppato nella stampante e apri ciascuno senza attese. Se la tipografia preferisce un unico documento, scegli {t:modo_unico}. Il massimo per file deve essere un multiplo dei biglietti per foglio; se non lo è, il sito lo dice e suggerisce un valore.",
                "Quanto al tempo: nelle nostre misurazioni, sull'hosting attuale, 5000 numeri sono stati pronti in una decina di secondi. Può richiedere di più, perché il server fa una generazione alla volta e qualcuno può essere prima di te.",
            ]},
            {"titulo": "Serie per più venditori", "paragrafos": [
                "In {t:web_prefixos}, scrivi per esempio A-, B-, C-. Ogni serie ripete l'intervallo e ha i suoi PDF: A-0001, B-0001, C-0001. Attenzione ai conti: tre serie da 1 a 1000 sono 3000 biglietti. Il prefisso accetta lettere, spazio, punto, trattino e barra, fino a 6 caratteri, senza cifre.",
                "Se preferisci una numerazione unica, non usare il prefisso e distribuisci degli intervalli: da 1 a 100 a una persona, da 101 a 200 a un'altra. Poi l'estrazione è più semplice.",
            ]},
            {"titulo": "Tagliare senza confondere", "paragrafos": [
                "Attiva {t:web_marcas} se il modello è di un solo biglietto: il generatore distanzia i biglietti e disegna linee corte sui margini per la taglierina. Servono almeno 3 mm di margine.",
                "I numeri seguono l'ordine di lettura di ogni foglio: il primo ha da 0001 a 0005, il secondo da 0006 a 0010. Se tagli un'intera risma in una volta, ogni mucchio avrà numeri di cinque in cinque. Per avere blocchetti consecutivi, taglia un foglio alla volta, oppure metti in conto il tempo per rimettere in ordine i mucchi.",
            ]},
            {"titulo": "Un foglio di prova fa risparmiare una risma", "paragrafos": [
                "Prima di stampare centinaia di fogli, stampa il primo e l'ultimo. Misura un biglietto, ritaglialo, leggi il numero sulla matrice e sulla parte principale e verifica che la stampante non abbia tagliato nulla vicino al bordo. Conferma anche che l'ultimo file finisce sul numero che hai chiesto.",
                "Conserva lo ZIP fino all'estrazione. Se un blocchetto si bagna o si perde, ristampi solo il file di quell'intervallo, senza rigenerare tutto e senza creare numeri doppi.",
            ]},
            {"titulo": "Controllare e affidare alla tipografia", "paragrafos": [
                "Scarica l'elenco con {t:web_exportar_csv} e la {t:web_folha_controlo}, che contiene 36 biglietti per pagina. Con serie e numeri saltati, entrambi seguono la stessa richiesta.",
                "Se è per una tipografia, il pulsante {t:web_ficha_descarregar} crea un riepilogo dell'ordine da compilare e inviare insieme ai PDF. La numerazione è già inclusa: avverti di non rinumerare. Chiedi una prova e verifica che stampino al 100 %.",
                "Chi genera molti set da un proprio programma può usare la {api:API pubblica}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Lotterie con il logo e i colori del tuo club",
        "resumo": "Metti il logo su ogni biglietto, cambia il colore dei numeri e distingui le serie per colore. Funziona con modelli di Canva, della galleria o dell'editor.",
        "seccoes": [
            {"titulo": "Perché conviene", "paragrafos": [
                "In un paese piccolo possono circolare tre lotterie la stessa settimana. Un biglietto con lo stemma del club e i colori della casa si riconosce prima ancora di leggere il numero, e ispira più fiducia a chi compra.",
                "Non serve rifare il disegno. Il generatore mette colore e logo sopra il modello che hai già, senza spostare la posizione dei numeri. Il modello può venire da Canva, dalla galleria o dall'{editor}.",
            ]},
            {"titulo": "Il colore dei numeri", "paragrafos": [
                "Nel passaggio dei numeri c'è il campo {t:web_cor_numeros}. Scegli un colore e tutti i numeri usciranno in quel colore invece che in quello originale. Funziona con qualsiasi modello, anche con fogli già composti.",
                "Scegli un colore scuro. Il giallo o l'arancio chiaro su fondo bianco si leggono male, soprattutto la sera durante una festa. Se il colore del club è chiaro, usalo nel disegno e tieni i numeri scuri.",
            ]},
            {"titulo": "Il logo", "paragrafos": [
                "Il campo {t:web_logotipo} compare quando il modello è di un solo biglietto ripetuto sul foglio. È il caso dei disegni della galleria, dell'editor e di molti modelli di Canva. Accetta PNG o JPG fino a 2 MB, e il PNG mantiene la trasparenza, quindi uno stemma senza sfondo viene meglio.",
                "In {t:web_logo_posicao}, l'opzione {t:web_precario_auto} cerca un punto in cui lo stemma non copra il numero; se preferisci, scegli un angolo. Imposta la dimensione in {t:web_logo_tamanho}, tra il 10 % e il 40 % dell'altezza del biglietto. Il logo esce su tutti i biglietti, non solo sul primo.",
                "Se il tuo PDF ha già più biglietti per pagina, il campo non compare. In quel caso metti lo stemma nel disegno prima di esportare, oppure esporta un solo biglietto e lascia che il generatore componga il foglio.",
            ]},
            {"titulo": "Un colore per serie", "paragrafos": [
                "Se vendi blocchetti diversi, scrivi i prefissi in {t:web_prefixos}, per esempio A- e B-, e attiva {t:web_cor_serie}. Ogni serie avrà il suo colore nel prefisso e nelle cifre. In questo caso il colore della serie prevale su quello dei numeri.",
                "È utile per distinguere biglietti per adulti e per bambini, due sezioni del club o due estrazioni nello stesso giorno. Chi è al banchetto vede subito a quale serie appartiene la matrice che ha in mano.",
            ]},
            {"titulo": "Controllare prima di stampare", "paragrafos": [
                "Premi {t:previa} dopo ogni modifica. Controlla che lo stemma non copra il numero, il prezzo o la data. Se copre un numero, il sito lo segnala; cambia angolo o riduci la dimensione. Un'immagine piccola ingrandita viene sfocata sulla carta, quindi usa il file originale e non uno screenshot preso da un social.",
                "Se stampi in bianco e nero, immagina il risultato: due colori diversi possono diventare lo stesso grigio. In quel caso affidati al prefisso, non al colore, per distinguere le serie.",
            ]},
            {"titulo": "Tre esempi", "paragrafos": [
                "Un club di calcio con la maglia azzurra usa un disegno chiaro della galleria, numeri blu scuro e lo stemma nell'angolo in alto a destra. Sono 800 biglietti, 160 fogli a 5 per foglio, tutti con lo stesso aspetto.",
                "Una scuola vende biglietti per la festa e per la gita di fine anno. Usa lo stesso modello, i prefissi F- e P-, un colore per serie e il logo dell'associazione dei genitori. Al banchetto nessuno scambia i blocchetti, e il ricavato di ciascuno viene contato a parte.",
                "Una parrocchia ha già il disegno fatto in Canva, con la vetrata della chiesa. Non vuole cambiare niente nel disegno: sceglie solo un rosso scuro per i numeri, uguale a quello del titolo, e genera.",
            ]},
            {"titulo": "Cosa resta salvato", "paragrafos": [
                "Il logo serve a generare e segue le regole degli altri file della sessione: esce dal server con {t:limpar} o dopo {min} minuti senza attività. Il link copiato porta il colore scelto, ma mai il logo.",
                "C'è anche una casella facoltativa, {t:web_assinatura}, disattivata di default. Se preferisci un biglietto con solo il nome del club, lasciala così.",
                "Per annunciare la lotteria con la stessa immagine, fai un {cartaz} e usa lo stemma anche lì, così la gente lo riconosce subito. Poi, {criar:genera i biglietti}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Che prezzo mettere alla lotteria? Fai i conti prima",
        "resumo": "Calcola incassi, guadagno e biglietti necessari per coprire le spese prima di stampare, con esempi e un margine per quelli che non si vendono.",
        "seccoes": [
            {"titulo": "La domanda che si salta", "paragrafos": [
                "Si sceglie un premio, si dice «vendiamo a 2 euro» e si stampano i biglietti. Solo alla fine ci si accorge che bisognava venderne quasi tutti per pagare il premio. La {calculadora} risponde prima: quanti biglietti bisogna vendere per non perdere soldi e quanto resta se va tutto bene.",
                "Tutto viene calcolato nel tuo browser. Nessuno di questi valori viene inviato al server, e puoi scegliere la valuta.",
            ]},
            {"titulo": "Cosa compilare", "paragrafos": [
                "Sono cinque campi:",
            ], "lista": [
                "{t:web_calc_custo_premios}: quello che pagherai per i premi. I premi offerti contano zero.",
                "{t:web_calc_outros_custos}: stampa, carta, licenza, affitto del banchetto.",
                "{t:web_calc_preco_bilhete}: il prezzo che pensi di chiedere.",
                "{t:web_calc_n_bilhetes}: quanti ne metterai in vendita.",
                "{t:web_calc_percentagem}: quota che pensi di vendere.",
            ]},
            {"titulo": "Un esempio con i conti", "paragrafos": [
                "Un'associazione spende 250 euro in premi e 50 euro in stampa e licenza. Prevede 500 biglietti a 2 euro. Le spese sono 300 euro. Vendendo tutto, l'incasso è di 1000 euro e il guadagno di 700. Bastano 150 biglietti per coprire le spese.",
                "Ora la versione prudente. Se vende il 70 %, sono 350 biglietti, 700 euro di incasso e 400 di guadagno. È questa cifra che conviene usare quando prometti qualcosa, come nuove divise o la gita. Il resto è un bonus.",
            ]},
            {"titulo": "Quando i conti non tornano", "paragrafos": [
                "Un'altra ipotesi: premi da 600 euro, 50 di altre spese e 500 biglietti a 1 euro. Vendendo tutto entrano 500 euro e ne escono 650. La calcolatrice segnala che c'è una perdita, invece di lasciare passare inosservato un numero negativo. Per coprire le spese servirebbero 650 biglietti, più di quelli che ci sono.",
                "Ci sono tre vie d'uscita: alzare il prezzo a 2 euro (bastano 325 biglietti), abbassare il costo dei premi o chiedere ai commercianti della zona di offrirli. Prova ciascuna; i risultati cambiano mentre scrivi.",
            ]},
            {"titulo": "Scegliere il prezzo", "paragrafos": [
                "Il prezzo giusto è quello che la gente paga senza pensarci troppo in quel posto. Un euro si vende in fretta, ma richiede tanta gente. Cinque euro chiedono un premio che si veda. Pensa anche al resto: i prezzi tondi evitano confusione al banchetto.",
                "Quanto al numero di biglietti, conta venditori e tempo. Dieci persone che vendono 40 biglietti ciascuna sono 400, non 2000. Stampare di più costa carta e lascia più numeri senza proprietario all'estrazione.",
            ]},
            {"titulo": "Le spese che si dimenticano", "paragrafos": [
                "I conti sbagliano quasi sempre per difetto. Oltre ai premi, pensa a carta e inchiostro o alla fattura della tipografia, alla licenza o comunicazione, quando è richiesta, e a eventuali commissioni di pagamento. Sommale tutte in {t:web_calc_outros_custos}.",
                "Un premio offerto non costa soldi, ma bisogna concordare chi lo consegna e fino a quando. Se la donazione salta, è l'associazione a doverlo comprare, quindi fai un secondo calcolo con quel valore incluso.",
                "Confronta anche più scenari prima di decidere. Con i 300 euro di spese dell'esempio, 500 biglietti a 1 euro venduti al 70 % lasciano 50 euro. A 2 euro, con la stessa percentuale, ne lasciano 400. Se pensi di venderne solo la metà a 2 euro, restano 200, comunque quattro volte di più.",
            ]},
            {"titulo": "Dopo la vendita: controllare i soldi", "paragrafos": [
                "Nella stessa pagina, la sezione {t:web_reconciliar_titulo} confronta il denaro consegnato con quello atteso. Scrivi il prezzo, quanti biglietti ha venduto la persona e quanto ha consegnato. Se ne ha venduti 40 a 2 euro, ci si aspettano 80; se ne consegna 76, ne mancano 4.",
                "Farlo venditore per venditore, al momento della consegna, evita di cercare la differenza alla fine, quando ormai nessuno se la ricorda.",
            ]},
            {"titulo": "Dalla calcolatrice ai biglietti", "paragrafos": [
                "Quando i numeri ti tornano, il pulsante per creare i biglietti ti porta al {criar:generatore} con l'intervallo già pronto. Lì, se compili {t:web_preco_cada}, rivedi quanto rende la lotteria.",
                "La calcolatrice non include le tasse e non conosce le regole del tuo comune. Se la lotteria è grande, parla con chi tiene i conti dell'associazione e conferma la licenza.",
                "Conserva i valori usati insieme al verbale o ai conti. L'anno dopo saprai quanto hai speso, quanti biglietti hai messo in vendita e quanti ne hai venduti davvero, e la percentuale smetterà di essere un'ipotesi. Se il primo anno ne hai venduti 310 su 500, inizia il secondo con il 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Codice QR di verifica su ogni biglietto della lotteria",
        "resumo": "Cosa conferma il QR del generatore quando lo leggi, cosa non conferma, come attivarlo e come evitare discussioni alla porta e all'estrazione.",
        "seccoes": [
            {"titulo": "Che cos'è", "paragrafos": [
                "Il generatore può mettere un codice QR in un angolo di ogni biglietto. Ogni codice è diverso e firmato: unisce la lotteria, la serie e il numero. Chi lo legge con la fotocamera del telefono apre una pagina semplice che mostra a quale lotteria e a quale numero corrisponde, e se il codice è valido.",
                "Se qualcuno inventa un numero o altera il contenuto del codice, la firma non torna e la pagina dice che il codice non è valido o che è stato alterato. Non serve nessuna app né attrezzatura speciale.",
            ]},
            {"titulo": "Cosa non conferma", "paragrafos": [
                "Meglio essere chiari con tutti. La pagina non dice che il biglietto è stato pagato né che ha vinto: resta compito di chi organizza. Un biglietto copiato o rifatto da un'altra persona mostra lo stesso codice, quindi il QR da solo non serve a decidere chi ha ragione.",
                "In caso di dubbio, a risolvere è la matrice e l'elenco delle vendite: chi si è preso quel numero, quando ha pagato e a chi. Il QR aiuta a confermare i dati del biglietto, ma non sostituisce quel registro.",
            ]},
            {"titulo": "Come attivarlo", "paragrafos": [
                "Nel {criar:generatore di lotterie}, scegli modello e numeri come al solito. Se il modello è di un solo biglietto ripetuto sul foglio, tra le opzioni compare la casella {t:web_qr}. Spuntala. In {t:web_qr_posicao}, l'opzione {t:web_precario_auto} sta lontana dai numeri; puoi anche scegliere un angolo e cambiare {t:web_qr_tamanho}. Controlla sempre l'anteprima, così il codice non copre niente di importante.",
                "Ha un limite proprio: fino a {max_qr} numeri per richiesta con QR, meno dei {max_numeros} senza. Se la casella non compare, o il modello ha già più biglietti per pagina, oppure l'opzione non è attiva sul servizio.",
            ]},
            {"titulo": "L'identificativo della lotteria", "paragrafos": [
                "Quando attivi il QR, il campo {t:web_qr_id} si riempie con otto caratteri. Compare nella pagina che apre il codice e distingue la tua lotteria da altre con lo stesso nome: di «lotterie di Natale» ce ne sono tante.",
                "Pubblicalo sul manifesto o sui social dell'associazione, perché chi compra possa confrontare. Se coincide, dimostra soltanto che la lotteria è la stessa, non che il biglietto è autentico. Tienilo anche per te: per ristampare la stessa lotteria devi usare lo stesso identificativo.",
            ]},
            {"titulo": "Provare prima di stampare tutto", "paragrafos": [
                "Stampa un foglio al 100 % e leggi due o tre codici con telefoni diversi. Se fatichi a leggerli, ingrandisci il QR o spostalo in una zona a fondo chiaro. La carta lucida e la poca luce rendono difficile la lettura.",
                "Verifica che il numero nella pagina sia lo stesso stampato sul biglietto. È un controllo di un minuto e individua, per esempio, un foglio vecchio mescolato a quelli nuovi.",
            ]},
            {"titulo": "Come usarlo il giorno dell'evento", "paragrafos": [
                "In una porta molto affollata, leggi il codice dei biglietti che sollevano dubbi, non di tutti. Confronta tre cose: il nome della lotteria, l'identificativo e il numero. Poi cerca il numero nel tuo foglio di controllo.",
                "Quando consegni un premio, chiedi il biglietto, controlla la matrice corrispondente e solo dopo il QR. Per l'estrazione in sé c'è la {sorteio:pagina dell'estrazione}. Se due biglietti hanno lo stesso numero, decidi in base al registro delle vendite, non a chi mostra per primo il codice.",
            ]},
            {"titulo": "Ristampare senza confusione", "paragrafos": [
                "A volte manca un blocchetto, o la stampante rovina un foglio. Rigenera di nuovo solo l'intervallo mancante, con lo stesso nome dei file, gli stessi prefissi e lo stesso identificativo. Così la pagina a cui porta il codice continuerà a dire la stessa cosa dei biglietti già distribuiti.",
                "Distruggi i fogli rovinati. Due biglietti uguali in giro sono proprio la discussione che si voleva evitare, con o senza QR.",
            ]},
            {"titulo": "Ti serve davvero il QR?", "paragrafos": [
                "Per una lotteria di classe con 100 biglietti venduti a compagni e familiari, la matrice basta e avanza. Il QR ha più senso quando i biglietti passano per tante mani, vengono venduti a sconosciuti o hanno un premio di valore, e quando c'è qualcuno che li controlla alla porta.",
                "Se lo usi, spiega ai venditori che cosa fa e che cosa non fa. Basta una frase: conferma i dati del biglietto, non il pagamento. Così nessuno promette al compratore più di questo.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Estrazione della lotteria che chiunque può verificare",
        "resumo": "Come estrarre i numeri di una lotteria in modo ripetibile: codice pubblico di drand, numeri non venduti, più premi e il link per verificare.",
        "seccoes": [
            {"titulo": "Perché nascono i sospetti", "paragrafos": [
                "Qualcuno tira un foglietto da un sacchetto, vince il cugino del tesoriere, e c'è chi non ci crede. Anche quando tutto è stato onesto, chi non c'era non ha modo di saperlo. La soluzione non è chiedere fiducia: è fare un'estrazione che si possa ripetere.",
                "La pagina dell'{sorteio:estrazione} funziona così. Il risultato dipende solo da quattro cose: l'intervallo di numeri, i numeri lasciati fuori, quanti se ne estraggono e un codice pubblico dell'estrazione. Con gli stessi dati escono sempre gli stessi numeri, su qualsiasi telefono. Il calcolo avviene nel browser.",
            ]},
            {"titulo": "Il codice pubblico dell'estrazione", "paragrafos": [
                "Chi potesse scegliere il codice a piacimento potrebbe provarne tanti finché non esce quello che vuole. Perciò il codice va conosciuto solo dopo la chiusura delle vendite, e nessuno deve poterlo controllare.",
                "Il nostro suggerimento è drand, una fonte pubblica di numeri casuali che pubblica un valore nuovo a intervalli regolari. Il pulsante {t:web_sorteio_drand} scrive una stringa che inizia con «drand:», seguita dal numero del round e dal suo valore. Usare il pulsante collega il tuo browser a un servizio esterno, che riceve il tuo indirizzo IP.",
                "L'importante è annunciarlo prima: «l'estrazione usa drand sabato alle 21, dopo la chiusura delle vendite». Se scrivi un codice a mano, deve essere qualcosa che nessuno controlla.",
            ]},
            {"titulo": "Passo dopo passo", "paragrafos": ["Nell'esempio sono stati venduti i numeri da 1 a 500, meno alcuni, e ci sono tre premi."], "lista": [
                "Scrivi 1 in {t:de} e 500 in {t:ate}.",
                "In {t:web_sorteio_quantos}, scrivi 3.",
                "In {t:web_saltar}, scrivi quelli non venduti, per esempio 13, 100-110.",
                "Mostra questo elenco ai partecipanti prima di ottenere il codice.",
                "All'ora annunciata, premi {t:web_sorteio_drand}.",
                "Premi {t:web_sorteio_sortear} e leggi i numeri nell'ordine in cui escono.",
            ]},
            {"titulo": "Un premio alla volta", "paragrafos": [
                "Se vuoi creare suspense ed estrarre ogni premio in un momento diverso, attiva {t:web_sorteio_premios}. Ogni premio avrà il suo codice e si verifica separatamente. Il pulsante {t:web_sorteio_ler_voz} legge il numero ad alta voce, utile in una sala rumorosa.",
                "Se la lotteria ha delle serie, come A- e B-, concordate prima se c'è un'estrazione per serie. La pagina estrae numeri, non lettere.",
            ]},
            {"titulo": "Un esempio di annuncio", "paragrafos": [
                "Metti sul manifesto e sui social una frase come questa: «Vendite fino a sabato alle 20. Estrazione alle 21, in sede, con il codice di drand ottenuto in quel momento. I numeri non venduti restano fuori e l'elenco viene pubblicato prima.» Tutto è concordato prima che ci sia un vincitore, ed è questo che dà forza al risultato.",
            ]},
            {"titulo": "Cosa questa estrazione non fa", "paragrafos": [
                "Una pagina che estrae numeri non dà valore legale a una lotteria né sostituisce una licenza. La licenza la rilascia l'autorità locale, che può pretendere un altro metodo di estrazione o la presenza di testimoni. Concorda il metodo con lei prima di vendere.",
                "Non sa nemmeno chi ha comprato cosa. Entrano numeri, escono numeri. L'elenco di chi ha pagato resta tuo, sul foglio di controllo o nel CSV. Prima di consegnare un premio, controlla la matrice con il numero.",
            ]},
            {"titulo": "Condividere e verificare", "paragrafos": [
                "Dopo l'estrazione, copia o condividi il link con {t:web_sorteio_partilhar}. Chi lo apre vede gli stessi dati e lo stesso risultato, anche se non era in sala. Pubblica anche l'intervallo, l'elenco dei numeri esclusi e il codice.",
                "Chi vuole andare oltre può verificare su drand il valore di quel round e ripetere il calcolo con il metodo descritto nella stessa pagina, senza dipendere da questo sito.",
                "Per la cerimonia puoi anche scaricare una {t:web_cartao_titulo}, con il premio e il numero estratto, da mostrare sul palco.",
            ]},
            {"titulo": "Cosa dire in sala", "paragrafos": [
                "Spiega l'estrazione in tre frasi prima di premere il pulsante: questi sono i numeri venduti, il codice arriva da una fonte che nessuno dell'organizzazione controlla, e chiunque può ripetere l'estrazione a casa con il link. Poi proietta lo schermo o mostra il telefono a chi è vicino.",
                "Non ripetere l'estrazione perché il vincitore non è presente. Quello che è uscito vale. Scrivi nel regolamento, prima di vendere, che cosa succede a un premio che nessuno ritira e fino a quando si può ritirare. Non hai ancora i biglietti? {criar:Creali qui}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Generatore di lotterie senza account: cosa resta salvato",
        "resumo": "Nessuna registrazione né password. Scopri che fine fanno il modello, i PDF e ciò che resta nel browser, e come cancellare tutto quando hai finito.",
        "seccoes": [
            {"titulo": "Senza registrazione", "paragrafos": [
                "Per fare lotterie non dovrebbe servire lasciare un indirizzo e-mail. Nel generatore non ci sono account né password: apri la pagina, carichi i file, scegli i numeri e scarichi. Una scuola, un'associazione o una tipografia lo usano allo stesso modo.",
                "Senza account c'è una conseguenza da conoscere: sul sito non esiste un archivio tuo. Il PDF che hai scaricato è la tua copia. Conservalo.",
            ]},
            {"titulo": "Che fine fanno i tuoi file", "paragrafos": [
                "Il modello e le cifre vanno in una sessione temporanea sul server, perché è lì che si generano i PDF. Vengono cancellati dopo {min} minuti senza attività, oppure appena premi {t:limpar}. Il sito ti avvisa quando la sessione sta per scadere e ti lascia continuare.",
                "Se chiudi la pagina per sbaglio e torni poco dopo nello stesso browser, la sessione può essere ripresa. Passato il termine, carica di nuovo i file.",
            ]},
            {"titulo": "Cancellare tutto", "paragrafos": [
                "Il pulsante {t:limpar} elimina il modello, le cifre e i file generati, e ripristina i campi. Cancella anche la copia delle cifre salvata nel browser. Usalo quando lavori su un computer condiviso, come quello della sede di quartiere, della biblioteca o della scuola.",
                "Scarica prima i PDF. Dopo la cancellazione non c'è modo di recuperarli.",
            ]},
            {"titulo": "Cosa resta nel tuo browser", "paragrafos": [
                "Per non ripetere il lavoro, il browser ricorda la lingua, il tema, gli ultimi valori del modulo e può conservare il file delle cifre. Niente di tutto questo finisce in un account.",
                "Se premi {t:web_guardados_guardar}, il modello, le cifre e le opzioni vengono salvati con un nome nella sezione {t:web_guardados_titulo}, solo in quel browser. Per trasferirli su un altro dispositivo puoi chiedere un codice: viaggiano solo il nome e le opzioni, mai i file, e il codice vale 90 giorni.",
                "Ci sono due link che conservano qualcosa. {t:web_copiar_ligacao} mette i numeri e le opzioni nell'indirizzo stesso. La condivisione di un disegno dell'{editor}, quando disponibile, lo conserva per 90 giorni senza le immagini.",
            ]},
            {"titulo": "Cosa conta il sito", "paragrafos": [
                "Per capire se il servizio viene usato, si registrano dei contatori: visite, generazioni, download, lingua, tema, tipo di schermo e codice del paese. La politica dice che non si conservano indirizzi IP, nomi dei file né il loro contenuto. L'indirizzo IP viene usato in memoria, per un istante, per limitare le richieste e frenare gli abusi, e il fornitore di hosting può registrarlo nei suoi log tecnici.",
                "La {privacidade:informativa sulla privacy} è il testo che fa fede. Leggila, soprattutto se rappresenti una scuola o un ente con regole proprie sui dati.",
                "Negli articoli del blog, l'immagine del video viene da questo sito. Il lettore di YouTube si apre solo dopo che clicchi, e da quel momento il tuo browser parla con YouTube.",
            ]},
            {"titulo": "Lavorare in più persone", "paragrafos": [
                "Senza account, la condivisione avviene con i file. Chi prepara la lotteria manda il PDF a chi stampa, e l'elenco CSV a chi registra le vendite. Perché un'altra persona ripeta il lavoro, unisci il modello, il file delle cifre e il link copiato, che porta con sé numeri e opzioni.",
                "Ogni scheda del browser ha la sua sessione, quindi puoi preparare due lotterie diverse una accanto all'altra senza che una sostituisca l'altra.",
            ]},
            {"titulo": "I limiti", "paragrafos": [
                "Gratuito e senza account non vuol dire senza limiti. Ogni file può arrivare fino a {upload_mb} MB, ogni richiesta fino a {max_numeros} numeri, c'è un massimo di richieste al minuto e il server fa una generazione alla volta. Per l'uso normale di una lotteria quasi non te ne accorgi.",
                "Se ti preoccupano i dati dei compratori, sappi che il generatore non li chiede. L'elenco di nomi e contatti è tuo: resta nel CSV o su carta. Trattalo con cura, raccogli solo ciò che ti serve e distruggilo quando non serve più.",
                "Quando sei pronto, {criar:inizia da qui}. Se hai dubbi, ci sono le {faq:domande frequenti}.",
            ]},
            {"titulo": "Una routine per un computer di tutti", "paragrafos": [
                "In una sede di associazione lo stesso computer serve più persone. Una routine breve evita che il lavoro di una compaia in quello della successiva:",
            ], "lista": [
                "Genera i PDF e scarica lo ZIP.",
                "Copia i file su una chiavetta USB o inviali a chi li deve stampare.",
                "Premi {t:limpar}.",
                "Cancella lo ZIP dalla cartella dei download, che appartiene al computer e non al sito.",
            ]},
        ],
    },
}
