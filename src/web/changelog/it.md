# Changelog (riassunto in italiano)

Riassunto tradotto di `../CHANGELOG.md`: stesse versioni, sezioni e punti, più brevi. Il testo completo è in portoghese.

## 4.0.0 — 2026-12-19

- Ora puoi [fare l'estrazione](/sorteio), condividere il risultato e scaricare la carta del vincitore.
- Ora puoi [creare il cartellone della festa](/cartaz), in A4, A3 o A2.
- Ora puoi [pianificare un calendario delle attività](/calendario-de-atividades), pronto da stampare.
- Ora puoi [salvare il modello e le opzioni con un nome](/criar), in «I miei salvataggi».
- Ora puoi [scegliere la grafica della lotteria da una galleria](/criar), senza aprire Canva.

### Novità
- **[Guida «esempio risolto»](/exemplo-de-rifa-resolvido)**: nuova pagina con un caso completo e inventato, dall'inizio alla fine — la lotteria di Natale di una scuola, con l'obiettivo, il prezzo, la tiratura, una serie per classe, tre settimane di vendita e l'estrazione, tutto con numeri concreti.
- **[Guida «lotteria o altro metodo»](/rifa-ou-outra-forma-de-angariar-fundos)**: nuova pagina che confronta una lotteria con la vendita di dolci, il crowdfunding e la quota extra — impegno, resa e rendicontazione di ciascun metodo.
- **Link promozionale nella pagina di verifica del QR**: la pagina che conferma il codice di un biglietto ora mostra anche un link al sito, invitando chi la vede a creare la propria lotteria gratis.
- **Firma opzionale sul biglietto**: nuova casella (disattivata per impostazione predefinita) che mostra l'indirizzo del sito in una riga piccola a piè di ogni biglietto, così chi lo fotografa o lo conserva trova anche il generatore.
- **Nuova homepage**: `/` ora spiega il servizio; il generatore passa a `/criar`, con reindirizzamenti dai vecchi link.
- **Menu superiore riorganizzato** per categorie (Crea, Impara, Strumenti), ora su tutta la larghezza dell’intestazione.
- **Avviso sui cookie**: lingua, tema e contrasto ora si salvano nei cookie, con un avviso discreto la prima volta.
- **Calendario delle attività**: nuovo strumento per pianificare più giorni della settimana, ciascuno con la propria configurazione.
- **Etichette numerate con modello proprio**: dimensione e formato a scelta, numerazione automatica.
- **Blog**: pagina su `/blog`, in 23 lingue, con un articolo lungo per ciascuno dei nove video del canale. Il video si collega a YouTube solo dopo che vi si clicca sopra.
- **Manifesto della festa**: nuovo generatore in A4/A3/A2, con il programma della festa, un'immagine di sfondo propria e un codice QR (per esempio, per il listino prezzi).
- **Leggere ad alta voce il numero estratto**: pulsante nella pagina dell’Estrazione.
- **Cartolina del vincitore**: PDF con il premio, il numero estratto e il QR code di verifica.
- **Scheda d’ordine per la tipografia**: PDF di una pagina con le specifiche del lotto.
- **Messaggio pronto per WhatsApp** all’acquirente, con il numero del biglietto e l’orario dell’estrazione.
- **Riconciliazione delle vendite in contanti** nel calcolatore di redditività.
- **Lotteria con più premi**, ciascuno con il proprio codice pubblico verificabile.
- **API: adesione self-service** a chiavi con piccola quota, senza contattare il proprietario.
- **API: callback a fine lotto**, invece della sola interrogazione periodica.
- **API: finestra di richieste, chiave di idempotenza, validazione senza costo, buoni ed etichette per lotto**.
- **Pagina di presentazione dell'API** (`/api-publica`, collegata nel piè di pagina), che spiega a cosa serve e rimanda alla documentazione Swagger, dove è già possibile richiedere una chiave.
- **I miei salvataggi**: un nuovo pulsante salva il modello, le cifre e tutte le opzioni con un nome, da riutilizzare più avanti — tutto resta nel browser. Solo se si richiede un codice (valido 90 giorni) per portare le opzioni (non i file) su un altro dispositivo, il server conserva quelle opzioni e il nome.
- **Chiave API senza aspettare nessuno:** chi chiede una chiave riceve un codice e la ritira da sé, una sola volta, dopo l'approvazione. Senza account né e-mail.
- **Guide con autore e data:** ogni guida «come fare» dice chi l'ha scritta e quando è stata aggiornata.
- **Pannello del proprietario:** lotterie generate per dimensione, robot contati a parte e avviso quando le generazioni falliscono, anche con il database fuori servizio.
- **Condividere il risultato dell'estrazione:** un pulsante invia i numeri e il link perché chiunque possa verificarli.
- **Foglio per il comune:** la guida all'estrazione descrive il metodo in un foglio, da stampare e allegare alla richiesta di autorizzazione.
- **Quanti biglietti stanno in un foglio A4:** la guida su quanti biglietti fare ha una tabella con vari formati.
- **Canva e Word:** le domande frequenti spiegano come numerare i biglietti fatti con questi programmi.
- **Editor sul telefono:** un elenco permette di scegliere qualsiasi elemento del biglietto, senza doverlo centrare col dito sul disegno.
- **Biglietti più piccoli:** nella galleria scegli 5, 8 o 10 biglietti per foglio A4 e vedi subito quanti fogli userai.
- **Prezzo e autorizzazione sul biglietto:** due campi facoltativi nei disegni della galleria. Il numero dell'autorizzazione esce in caratteri piccoli.
- **Quanto raccoglierai:** scrivi il prezzo di ogni biglietto e vedi il totale, se li vendi tutti.
- **Partire da un disegno:** nella pagina iniziale, tocca un disegno per aprire il generatore con quel disegno già scelto.
- **Identificativo della lotteria nel QR:** distingue la tua lotteria da altre con lo stesso nome. Conservalo per ristampare la stessa lotteria.
- **Citare un commento:** quando commenti, puoi autorizzarci a citarlo. È facoltativo e disattivato per impostazione predefinita.
- **Modelli di biglietti della lotteria da stampare:** una nuova pagina con i 25 disegni per occasione; ognuno apre il generatore con il disegno già scelto.
- **Griglia da 100 numeri:** un foglio A4 con 100 caselle, da 00 a 99 o da 1 a 100, per scrivere a mano il nome di chi prende ogni numero. Alla fine rimanda all'estrazione.
- **Guida per le tipografie:** una pagina per chi stampa lotterie per i propri clienti, dall’ordine alla consegna, collegata dalla home page, dall’API e dalla scheda d’ordine.
- **Numerare per pila:** tagli insieme i fogli di ogni PDF e ogni mazzetto di biglietti esce già in ordine. Si sceglie in «Ordine dei numeri».
- **Foglio di consegna dei blocchetti:** indichi quanti biglietti ha ogni blocchetto e scarichi un PDF con una riga per blocchetto e spazio per venditore, data, venduti, resi e sigla.
- **Estrarre solo tra i biglietti venduti:** nell'[estrazione](/sorteio) apra l'elenco dei biglietti o incolli i numeri e partecipano solo quelli. I nomi non escono dal suo dispositivo, e chi riceve il link può confermare quale elenco è stato usato.
- **Estrazione a schermo intero:** da proiettare alla festa. Nell'[estrazione](/sorteio), il titolo, un breve conto alla rovescia e il numero vincente a caratteri enormi, un premio alla volta.
- **Numerare di 2 in 2 e suffisso:** conti di 2 in 2, di 5 in 5 o con un altro passo e aggiunga un testo dopo le cifre (0001-A). Si trova in «Passo della numerazione» e «Suffisso».
- **[Badge, attestati e segnaposto](/crachas-e-certificados):** incolla un elenco di nomi e scarica un unico PDF A4; i nomi lunghi si rimpiccioliscono e l'elenco non viene conservato.
- **Tabellone dei numeri liberi e occupati:** nel [tabellone](/quadro-de-numeros) segni i numeri già presi, condivida un'immagine con i soli numeri e, alla fine, estragga tra gli occupati. I nomi restano sul suo dispositivo.
- **Testo sul retro del biglietto:** scriva le regole, il ritiro dei premi o i contatti in «Testo sul retro» e, dopo ogni foglio, il PDF contiene quello del retro, pronto per la stampa fronte-retro.
- **Immagine dell'estrazione:** nell'[estrazione](/sorteio), crea un'immagine quadrata o verticale del risultato per i social. Le estrazioni fatte restano in un elenco solo su questo dispositivo.
- **Ricevuta del biglietto come immagine:** nel messaggio per l'acquirente, crei un'immagine con il nome della lotteria, il numero e la data dell'estrazione, da condividere o scaricare. Senza il nome dell'acquirente né il prezzo, e avvisa che non sostituisce il biglietto di carta.
- **Estrarre nomi:** nell'[estrazione](/sorteio), incolla un elenco di nomi e gira la ruota, o guarda scorrere i nomi se l'elenco è lungo. Puoi togliere chi è già uscito, e i nomi non lasciano il dispositivo se non lo chiedi.
- **[Cartelle del bingo ed estrazione](/cartoes-de-bingo):** cartelle da 75 o 90 numeri, o con parole, tutte diverse e in un unico PDF. Il giorno della festa estrai i numeri a schermo intero, con la voce, e controlla la cartella vincente. Senza importi in denaro.
- **Fogli pretagliati:** scelga il formato dalle misure, stampi la pagina di prova e corregga lo spostamento della stampante: ogni biglietto cade sul suo cartoncino.
- **L'estrazione nel tuo sito:** nell'[estrazione](/sorteio), «Metti sul mio sito» dà il codice HTML per mostrare il risultato, o un'estrazione da compilare, nella pagina della tua associazione. Non usa cookie e non salva nulla.
- **Codice a barre sul biglietto:** il numero in Code 128, che un lettore scrive al posto suo, nei modelli della galleria e nelle etichette numerate. Non sostituisce il QR di verifica.
- **Braccialetti numerati:** le etichette numerate hanno la misura «Braccialetto di carta» (19 × 256 mm, 10 per foglio A4), con l'estremità della colla bianca e il numero in vista.
- **[Fogli di organizzazione](/folhas-de-organizacao):** compila a schermo o stampa in bianco le liste di presenze, compiti e «chi porta cosa», in PDF A4.
- **Piano dei tavoli:** nel [piano dei tavoli](/mapa-de-mesas), incolla i nomi, distribuiscili ai tavoli e stampa il piano e l'elenco. Avvisa quando mancano posti, e i nomi restano sul tuo dispositivo.
- **Squadre, coppie e Babbo Natale segreto:** nel [sorteggio](/sorteio), incolla i nomi e forma squadre o coppie, oppure fai il Babbo Natale segreto con regole su chi non deve capitare a chi. Ognuno riceve il suo link e i nomi non vanno sul nostro server.
- **Invito per il telefono e calendario:** nel [cartellone della festa](/cartaz), scarica un'immagine quadrata o verticale e un file per il calendario di Google, Apple o Outlook.
- **Un nome su ogni biglietto:** apra un foglio di calcolo in CSV e scelga la colonna e la posizione: ogni riga dà un biglietto. I nomi lunghi si rimpiccioliscono, le righe in più o in meno vengono segnalate e l'elenco non viene conservato.
- Nell’estrazione, chi ha annunciato un orario o un round di drand può ora chiedere proprio quello, e il risultato mostra round e ora.

### Migliorato
- **Tutorial e Aiuto unificati** in un’unica sezione.
- **Pannello di amministrazione**: tabella dei registri giornalieri paginata.
- **Email del rapporto unificate**; più paesi e bot compaiono con il nome nelle statistiche.
- **Stima dei fogli di carta** nel riepilogo, prima di generare.
- **Avviso sulla licenza** nel primo passo del generatore.
- **API: intestazioni di limite di richieste** in tutte le risposte.
- **Avviso di sessione in scadenza**: nel passaggio «Crea», un avviso discreto avvisa quando mancano pochi minuti alla scadenza per inattività, con un pulsante per continuare senza perdere il lavoro.
- **Pagina iniziale più completa**: come funziona in tre passaggi, casi d’uso collegati alle guide e un riepilogo delle domande frequenti.
- **Pagina iniziale con immagini**: il foglio numerato, un ritaglio di ogni passaggio e disegni della galleria, nella lingua scelta. I testi sono più brevi.
- **Senza Microsoft Clarity**: il sito non usa più questo strumento di analisi delle visite, che impostava cookie di terze parti.
- **Codice pubblico dell'estrazione**: guide, aiuto e FAQ ora consigliano la casualità pubblica di drand invece della lotteria.
- **Pagine più veloci:** l'intestazione compare in meno di un secondo, anche con rete lenta, e le pagine non saltano più mentre si caricano.
- **App installata:** si apre direttamente sul generatore, nella lingua scelta, e funziona senza rete già dopo la prima visita.
- **Menu «Crea» visibile sui portatili:** nell'intestazione la lingua diventa un globo con il codice.
- **Calcolatrice:** i risultati sono in evidenza, capisce valori come «1.500» o «2 €» e avvisa quando non capisce.
- **Cartellone:** in A3 e A2 ha la stessa composizione dell'A4, con caratteri grandi, e un titolo lungo va su due righe.
- **Avviso prima di usare l'esempio:** la galleria e il cartellone chiedono conferma prima di usare i testi di esempio, se non è stato scritto nulla.
- **API pubblica:** la quota del giorno torna quando un lotto fallisce, e la documentazione permette di caricare i file e spiega gli errori.
- **Guide per scuole e associazioni:** indicano il limite di 30.000 numeri, e quella per le scuole inizia con un riassunto dei passi.
- **Un'estrazione più facile da capire:** il «seme» ora si chiama «codice pubblico dell'estrazione», e ottenerlo da drand è il primo passo.
- **Chiede prima di cancellare:** «Ricomincia» e «Cancella tutto» chiedono conferma quando c'è del lavoro da perdere.
- **Download:** i pulsanti mostrano che il file è in preparazione e non lo scaricano due volte.
- **Condivisione:** il pulsante nell'intestazione invia la pagina in cui ti trovi, e i link si aprono nella tua lingua.
- **Guide collegate agli strumenti:** i passi portano all'estrazione, all'editor, alla calcolatrice e alle altre pagine.
- **Autorizzazione in Portogallo:** le domande frequenti dicono che si richiede al comune (câmara municipal), con un link alla norma.
- **Errori accanto al campo:** in «Crea», la spiegazione compare sotto ciò che va corretto, e «Genera PDF» senza nome porta direttamente al campo.
- **Risultato in vista:** l'avanzamento e i file pronti compaiono subito sotto «Genera PDF», e lo schermo ti porta lì.
- **Stampare nella misura giusta:** quando scarichi, ti ricordiamo di scegliere «Dimensioni effettive» o 100 %.
- **Scheda d'ordine per la tipografia:** dice che la numerazione è già nel PDF e ha spazio per la perforazione e i blocchetti.
- **Informativa sulla privacy:** dice per quanto tempo si conserva ogni cosa, che cosa resta nelle copie di sicurezza e quando l'estrazione si collega a un servizio esterno.
- **Errori nel tuo browser:** il sito viene a sapere che una pagina ha avuto un problema solo da tre codici, senza nulla che ti identifichi.
- **L'estrazione spiegata:** la pagina dice come estrarre, perché il risultato si può verificare e come escludere i biglietti invenduti.
- **Strumenti collegati:** dal listino prezzi, dal manifesto, dal calendario e dalla calcolatrice si arriva al generatore, e la calcolatrice porta con sé la quantità di biglietti.
- **Barra del browser:** sul telefono prende il colore del tema scelto.
- **«Modelo» invece di «template»:** nella versione portoghese, il file di Canva ha ora lo stesso nome in tutte le pagine.
- **Messaggi di errore:** dicono cosa fare dopo, con i nomi dei pulsanti di Canva nella sua lingua.
- **Pagina iniziale, «Informazioni» e domande frequenti:** tutte indicano 23 lingue e spiegano meglio che cosa succede al suo modello.
- **Foglio di controllo delle vendite:** il nome della lotteria e le intestazioni si leggono in russo, greco, polacco, ceco, cinese, giapponese e coreano.
- **Calcolatrice:** oltre il limite di numeri per richiesta, dice in quante richieste dividere e prepara la prima.
- **Risultati di ricerca:** le descrizioni delle pagine sono più complete in diverse lingue.
- **Logo e QR nel posto giusto:** con la posizione «Automatico» si collocano in uno spazio libero della lotteria. Se coprono un numero, l’anteprima avvisa.
- **Prezzi come si scrivono:** il prezzo del biglietto e il calcolatore riconoscono più valute, come «kr. 5» o «50.000đ». Un prezzo scritto male viene rifiutato invece di essere indovinato.
- **Buoni per formato:** in un listino con due formati, esce un buono per ciascuno, con il suo prezzo.
- **Estrazione e licenza:** la guida e le domande frequenti spiegano drand e ricordano che, in Portogallo, il metodo va concordato con il comune prima di vendere.
- **Scheda del vincitore:** accetta l’identificativo della lotteria, e le didascalie si leggono bene in tutte le lingue.
- **Pannello del proprietario:** gli obiettivi in fase di scrittura non si perdono più, e una breve interruzione del database non lascia più buchi nelle statistiche.
- **Creare una lotteria, più semplice:** si vede l’essenziale; il resto è in «Altre opzioni» e «Liste e condivisione», che si aprono da soli quando serve. Ogni passo completato ha una spunta, si dice cosa manca per generare e, dopo il download, si suggeriscono il foglio di controllo e l’estrazione.
- **Meno rumore in alto:** commenti e segnalazioni passano nel menu, e il piè di pagina rimanda alle licenze.
- La pagina iniziale mostra in quattro schede cosa puoi fare, i vantaggi a parte e una descrizione di ogni strumento.
- I titoli e le descrizioni nei motori di ricerca parlano prima del generatore di lotterie e meno di Canva.

### Corretto
- **Biglietti della galleria nella lingua scelta**: «N°», «Nome:», «Tel.:» e il testo di esempio uscivano sempre in portoghese. Le lettere «Đ», «Ď» e «ď» non escono più come un quadrato. Anche le miniature del selettore dei disegni seguono la lingua.
- **Un sito più sicuro**: nuovi limiti per file e immagini enormi, PDF danneggiati e troppe richieste. Gli indirizzi IP non compaiono più nei registri del server e la pagina del QR avvisa che un biglietto copiato mostra lo stesso codice.
- **Due lotterie insieme:** ogni scheda ha il proprio lavoro e i disegni non si mescolano più.
- **Ricaricare la pagina:** prefisso, numeri da saltare, nome e tutte le altre opzioni restano.
- **Rete che cade a metà:** la generazione avvisa e riprende da sola, e un guasto non lascia più il sito bianco né cancella quanto scritto.
- **Messaggi senza rete:** gli strumenti dicono cosa è fallito e le anteprime tornano con la connessione.
- **Avviso di sessione scaduta:** compare solo a chi ha perso file, mai nelle pagine che non generano nulla.
- **Biglietti della galleria:** un titolo lungo non finisce più sotto il numero, e i premi hanno tutti lo stesso carattere, leggibile anche con 10.
- **Cartellone più leggibile:** il nome dell'associazione e le righe libere si leggono bene in tutti i disegni, e senza titolo si dice cosa manca.
- **Calendario delle attività:** ogni giorno occupa una riga allineata e le scelte usano il colore del tema.
- **Caratteri grandi e telefono:** toccare un campo su iPhone non ingrandisce più la pagina, e con il testo raddoppiato non serve più scorrere di lato.
- **Navigazione da tastiera:** il contorno si vede bene nell'intestazione con tutti i temi, e l'intestazione non va più su due righe.
- **Copia di sicurezza:** include i codici di «I miei salvataggi» e i disegni condivisi tramite link.
- **Link dell'estrazione:** porta sempre al risultato che era sullo schermo, anche se poi si modificano i campi.
- **File della sessione:** non spariscono più dopo 30 minuti mentre la pagina è in uso.
- **Cambiare modello con il server occupato:** o cambia tutto o resta com'era; i due non si mescolano più.
- **«I miei salvataggi»:** salva sempre ciò che è sullo schermo e ripristina tutte le opzioni, compresi QR, firma e crocini di taglio.
- **Listino prezzi:** avvisa accanto al campo quando un prezzo non è valido, e cambiare occasione non cancella più gli articoli con prezzo o foto.
- **Listino o grafica condivisi:** aprire il link non cancella più ciò che stavi preparando; puoi tornare al tuo.
- **Carta del vincitore:** premi e numeri lunghi non vengono più tagliati.
- **Lettori di schermo e tastiera:** i numeri estratti vengono annunciati, e la foto di un articolo del listino si aggiunge senza mouse.
- **Editor in altre lingue:** il modello iniziale compare nella lingua del sito.
- **Esempio risolto:** la guida dice che il caso è inventato e i conti tornano.
- **Pagine di supporto:** il changelog richiude le versioni vecchie, «Contatti» indica sempre un modo che funziona, e «Pagina non trovata» porta alla pagina iniziale e alle guide.
- **Numero in mezzo ad altre parole:** se il numero di esempio è nella stessa casella di testo di altre parole, queste restano al loro posto e il numero non viene più stampato sopra.
- **Cifre con un disegno già pronto:** chi usa la galleria non le vede più come obbligatorie.
- **Testi con «0001»:** la galleria spiega che cosa cambiare quando un testo si confonde con il numero del biglietto.
- **Scheda d'ordine per la tipografia:** non dice più «solo in nero» quando i biglietti sono a colori, e si legge in russo, greco, cinese, giapponese e coreano.
- **Copie di sicurezza:** anche a cavallo tra un anno e l'altro vengono sostituite dopo 8 settimane.
- **Tutorial:** tutti gli argomenti restano nella pagina, quindi la ricerca del browser li trova.
- **Video:** quelli che apparivano bianchi prima della riproduzione hanno ora un'immagine di copertina.
- **Singolare e plurale:** con un solo biglietto si legge «1 numero» e «1 pagina», e la dimensione dei file usa la virgola o il punto della sua lingua.
- **Importi nella calcolatrice:** in Portogallo si scrive «1500,00 €», e il guadagno mostra la percentuale usata nei calcoli.
- **Calendario delle attività:** parte dal giorno di oggi dove si trova, e «Aggiungi giorno» non ripete più i giorni.
- **Titolo del cartellone:** si legge con qualsiasi colore scelga.
- **Link e codici:** quando non è possibile salvare o aprire, il messaggio dice proprio questo, e un link che non è di un disegno non provoca più un errore inatteso nell'editor.
- **Senza JavaScript:** l'avviso appare nella lingua della pagina, e ci sono anche i link a Termini, Privacy e registro delle modifiche.
- **Informativa sulla privacy:** dice che anche il nome dato a un salvataggio resta sul server quando si richiede un codice.
- **Licenza in Brasile:** in portoghese del Brasile, le guide, le domande frequenti e l’avviso del generatore rimandano al Ministério da Fazenda, e non al comune.
- **Sessione scaduta:** la pagina avvisa e rimuove il download che non funzionava più.
- **Anteprima:** il titolo mostra i numeri presenti nel foglio, anche con salti e serie, e con il server occupato riprova da sola.
- **Molti biglietti per foglio:** con più di 24, «Genera PDF» chiede sempre conferma.
- **Modelli ruotati o ritagliati:** i numeri escono dritti, oppure la pagina dice perché il PDF non va bene.
- **Serie simili:** «a-» e «A-» non cancellano più i file l’una dell’altra, e un prefisso con barra ora funziona.
- **Nome della lotteria nel QR:** le lettere accentate si mantengono, senza accento, invece di scomparire.
- **Valori non validi:** alcuni davano un errore imprevisto; ora il messaggio dice cosa correggere.
- **Editor delle lotterie:** il contorno segue i testi ruotati, e «Duplica» rispetta il limite di immagini.
- **Manifesto di esempio:** rispetta il formato, i colori, il logo e lo sfondo scelti.
- **Listino senza perdite:** quello che si scrive mentre una foto viene preparata si conserva, e il titolo e i combo seguono la lingua.
- **Estrazione con più premi:** il codice di drand va al premio giusto, e un campo vuoto non conta più come zero.
- **Un solo biglietto:** si legge «1 biglietto» nell’importo da raccogliere, e gli avvisi non hanno più parole con «(s)».
- **App Windows (prossima versione):** cambiare tema o lingua non chiude più il listino, il manifesto, il calendario né l’editor, e uscire con modifiche non salvate chiede prima conferma. I file salvati si riaprono uguali.
- **Informativa sulla privacy:** spiega cosa succede quando si guarda un video di YouTube sul blog.
- **Serie nei modelli pronti:** il prefisso («A-») sta dentro il riquadro del numero e sulla matrice, senza coprire il «N°».
- **Avviso di sessione:** «sta per scadere» non appare più mentre si scrive nel generatore.
- **Immagini nel manifesto e nell’editor:** il messaggio di un’immagine rifiutata indica il limite giusto, e l’editor non supera mai le 5 immagini.
- **Listino nell’app Windows (prossima versione):** aprire un file o scegliere un’altra occasione non cancella più il lavoro senza chiedere.
- **Testi:** corretti il portoghese del Brasile, le etichette di ritiro in russo, polacco e ucraino e ciò che il tutorial dice dell’abbondanza.
- **Accessibilità e aspetto:** contrasto migliore in alcuni temi, opzioni più facili da toccare sul telefono, lettore di schermo e tastiera gestiti meglio, e la pagina non scorre più di lato con nomi lunghi nei commenti né in Safari.
- **Generatore e QR:** i messaggi di errore indicano il limite giusto, un avviso segnala quando il nome della lotteria perde lettere nella pagina del QR, un codice alterato non sembra più confermato, la galleria dice quanti PDF usciranno e l’anteprima si rifà quando si ricarica un modello.
- **File scaricati:** il nome è nella lingua del sito.
- **Listino, calendario ed editor:** con due formati non si sovrappone più nulla, orari ed etichette si leggono meglio, in hindi le pagine si aprono senza errori, una nuova attività parte da un giorno che conta, ogni scheda conserva il suo listino, il vecchio link non compare più dopo una modifica e nell’editor si possono digitare larghezza, altezza e dimensione del testo.
- **Testi:** corretti nomi di pulsanti in ucraino, tedesco e svedese, portoghese del Brasile senza residui del Portogallo, messaggi in cinese senza «lotteria», «1 articolo» al singolare e guide con prefissi che il generatore accetta.
- App Windows: nell’editor, una misura impossibile viene corretta subito invece di bloccare il disegno; nel calendario, una nuova attività parte dal primo giorno che conta e l’etichetta «Non conta» si legge per intero.
- In olandese, italiano, romeno e catalano il testo si rivolge ora al lettore sempre allo stesso modo: interfaccia, guide e pagine di aiuto.

## 3.104.0 — 2026-12-04

### Novità
- **Glossario degli errori nel pannello di amministrazione** (scheda «Erros»): ogni firma del registro degli errori ha ora una spiegazione in linguaggio semplice di cosa significa di solito e se il proprietario può ignorarla o deve controllare il codice, accanto al tipo, alla rotta, alla classe e al punto già mostrati. Nessun dato nuovo: interpreta solo ciò che il pannello già aveva.

## 3.103.0 — 2026-12-03

### Migliorato
- **Più paesi e robot con nome nelle statistiche:** il rapporto giornaliero e il pannello di amministrazione mostrano ora il nome di qualsiasi paese (prima solo una ventina ne avevano uno) e, per le visite dei robot, il nome di quelli conosciuti (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot o «Altro robot»). Il User-Agent grezzo non viene mai salvato: arriva alle statistiche solo questo nome di un elenco chiuso.

## 3.102.0 — 2026-12-03

### Novità
- **Nuova pagina «Domande frequenti»** (`/perguntas-frequentes`, nel menu «Aiuto»): 12 domande e risposte reali sul servizio — se è gratuito, gli account, cosa succede ai file caricati, i limiti di numeri e dimensione, cosa dimostra il codice QR del biglietto, come è verificabile l'estrazione, il cellulare e l'installazione come app, le lingue, l'app Windows e la licenza della lotteria. Nelle 23 lingue, con dati strutturati `FAQPage`.

## 3.101.0 — 2026-12-03

### Novità
- **Calcolatrice di rendimento della lotteria** (`/calculadora-de-rifa`): uno strumento di pianificazione, solo nel browser, per calcolare il guadagno prima di decidere il prezzo del biglietto — inserisci il costo dei premi, altri costi, il prezzo del biglietto e quanti pensi di venderne, e guarda i ricavi, il guadagno e quanti biglietti devi vendere solo per coprire i costi.

## 3.100.0 — 2026-12-03

### Novità
- **Nuovo glossario dei termini della lotteria** (`/glossario-de-rifas`): una pagina di riferimento che spiega in modo semplice i termini del sito e del generatore — serie e prefisso, matrice, al vivo, foglio di controllo, estrazione verificabile e il suo seme, galleria di modelli, modello, segni di taglio, QR di verifica, numero da saltare, foglio e biglietto, lotto dell'API, listino prezzi, buono a gettoni, il file delle cifre, etichette di ritiro e l'editor di modelli. Collegata dal menu «Aiuto» e dall'indice «Come fare».

## 3.98.0 — 2026-11-28

### Migliorato
- **Guida «Come fare una lotteria per l'associazione» riscritta**: non cita più altri pubblici (club, vigili del fuoco) nella propria introduzione; parla ora del direttivo che rende conto all'assemblea dei soci, dello statuto, delle quote dei soci e del tesoriere che verifica i conti prima dell'assemblea.

## 3.97.0 — 2026-11-27

### Migliorato
- **Guide «Come fare una lotteria per la scuola» e «…per i vigili del fuoco» riscritte**: non condividono più la struttura e le frasi delle altre guide per pubblico. Quella della scuola parla ora di chi decide (il comitato dei genitori o il consiglio d'istituto), del calendario scolastico (riunione di genitori, fine trimestre), e sottolinea, nel testo stesso e non solo in un consiglio, di non scrivere mai il nome di un alunno né altri dati personali sul biglietto. Quella dei vigili del fuoco parla del direttivo o del comando del corpo, di un motivo concreto (un mezzo, manichette, dispositivi di protezione), della vendita porta a porta in divisa e del QR di verifica per mantenere la fiducia di chi compra anno dopo anno.

## 3.96.0 — 2026-11-27

### Migliorato
- **Le guide del club e della festa di quartiere hanno ora contenuti propri**: `/rifas-para-clubes` e `/rifas-para-festas` non ripetono più quasi lo stesso testo delle altre guide per pubblico; ora parlano della realtà di ciascuno — il direttivo e i colori del club, gli sponsor; il comitato di vicini (o solo un gruppo di vicini, senza associazione formale) e chi è responsabile dei soldi fino all'estrazione.

## 3.95.0 — 2026-11-27

### Corretto
- **Titolo della pagina iniziale dopo il caricamento**: mostrava solo «Gerador de Rifas» invece del titolo completo che il server già manda a chi non esegue JavaScript; React ora ripristina il titolo giusto.
- **Scatto visivo nell'intestazione**: misurare cosa entra accanto al nome dell'app poteva, per un istante, far andare l'intestazione su due righe e spingere il resto della pagina in basso; si è trovata la vera causa (non la pubblicità) e si è corretta.

### Migliorato
- **La pagina iniziale non perde la spiegazione né le guide dopo il montaggio**: «Come funziona», il tutorial, il video, «Chi siamo» e le guide «Come fare» vivono ora anche nel corpo della pagina, non solo nel menu «Aiuto».
- **Le lingue si caricano in parallelo**: chiedere i testi dell'interfaccia non aspetta più l'elenco delle lingue solo per decidere la lingua della pagina, il che anticipa il primo contenuto su cellulari e connessioni lente.
- **Guida «Come fare una lotteria per la parrocchia» con voce più propria**: decidere con il consiglio pastorale, l'estrazione verificabile come risposta alla fiducia di chi compra, e non nomina più un'autorità locale precisa (varia per zona).

## 3.94.0 — 2026-11-26

### Corretto
- **Carattere piccolo nella galleria dei modelli, su cellulare**: nel pannello «Senza modello? Scegline uno dalla galleria», l'elenco «Quanti premi», il formato della data e il campo «testo prima della data» mostravano un carattere a 14 px, come i tre campi già corretti nella versione precedente. Ora hanno almeno 16 px.
- **Il passo 2 dice «(obbligatorio)» solo quando manca davvero**: scegliendo un modello dalla galleria (che fornisce già le cifre), il titolo del passo 2 non dice più «(obbligatorio)» mentre il campo è compilato.

### Migliorato
- **La descrizione della home page non richiede più Canva**: la descrizione mostrata nei motori di ricerca parlava solo del modello Canva; ora dice anche che si può scegliere un modello già pronto dalla galleria, senza bisogno di Canva.

## 3.93.0 — 2026-11-26

### Risolto
- **Testo piccolo in tre campi su telefono**: i campi del massimo per file, del colore dei numeri e del nome dei file mostravano testo sotto i 16 px, il che fa zoomare automaticamente iOS Safari quando si seleziona il campo. Ora hanno la stessa dimensione dei campi vicini.

### Migliorato
- **«Chi siamo» dice ora chi fa il Generatore di Lotterie**: quando il responsabile del servizio si identifica (la stessa configurazione di Termini e Privacy), la pagina «Chi siamo» indica ora chi l'ha creato e lo mantiene, e che l'app per Windows è nata prima.

## 3.92.0 — 2026-11-26

### Risolto
- **Testo del passo 4 («Destinazione») sul sito**: il tutorial e la home page dicevano «scegli la cartella dove salvare i PDF», vero solo nell'app Windows — sul sito i file si scaricano automaticamente dal browser. Il testo del sito non parla più di alcuna cartella.

## 3.91.0 — 2026-11-26

### Migliorato
- **La galleria dei modelli ha ora lo stesso peso visivo del caricamento del modello**: nella pagina iniziale, scegliere un modello già pronto (senza Canva) non è più un link secondario nascosto sotto il caricamento del PDF — ha ora un riquadro con lo stesso rilievo.
- **Più collegamenti tra le pagine**: le guide dell'estrazione e del listino ora collegano al proprio strumento (`/sorteio`, `/precario`) invece che al generatore di tombole, e la pagina iniziale ora collega anche all'indice delle guide «Come fare» (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Risolto
- **La pagina in portoghese non cambia più lingua da sola**: visitare un indirizzo senza prefisso (`/`, `/tutorial`, …) senza che il browser indichi il portoghese — il caso di molti crawler dei motori di ricerca e di alcuni browser — faceva riscrivere da solo l'URL e tutto il contenuto in inglese. Senza prefisso significa ora sempre portoghese, come previsto; le 21 lingue con prefisso continuano a funzionare come prima. Il `robots.txt` smette anche di bloccare del tutto `/api/linguas`, `/api/textos`, `/api/guia(s)` e la documentazione dell'API pubblica (`/api/v1/docs`), così i motori di ricerca possono renderizzare e indicizzare bene il sito.

### Migliorato
- **Selettore di lingua più veloce**: i nomi nativi delle lingue nel selettore (come «Tiếng Việt» o «Čeština») usano ora il carattere di sistema invece di quello del marchio, così la pagina non deve più scaricare glifi extra solo per mostrarli — cosa che ritardava il testo principale e a volte lo spostava.

## 3.89.0 — 2026-11-26

### Migliorato
- **Altre tre raccolte di immagini di contorno nel listino: Tabler Icons, Lucide e Material Symbols** (senza richiedere credito): oltre 100 articoli hanno guadagnato alternative da queste raccolte, scelte una per una per rappresentare davvero l'articolo (a differenza delle precedenti, non c'è un modo automatico per trovarle). A differenza delle immagini a colori, queste si colorano del colore del testo del momento — del sito, dell'app Windows o della carta scelta nel PDF — per non diventare mai invisibili su un tema scuro o una carta scura.

## 3.88.0 — 2026-11-21

### Migliorato
- **Altre due raccolte di immagini nel listino: Twemoji e OpenMoji**: si uniscono a Noto Emoji e Fluent Emoji 3D, senza sostituire nessuna immagine già presente — il selettore ora raggruppa le immagini per raccolta, con il nome di ciascuna. Twemoji (CC BY 4.0) e OpenMoji (CC BY-SA 4.0) richiedono il credito agli autori, che compare nell'Informativa sulla privacy e, solo quando si usa davvero una di queste immagini, nel piè di pagina del PDF e delle etichette di ritiro generati.

## 3.87.0 — 2026-11-21

### Migliorato
- **Più immagini tra cui scegliere nel listino prezzi, dal Fluent Emoji 3D di Microsoft (licenza MIT, senza obbligo di credito)**: tutti i 93 articoli del catalogo hanno guadagnato, oltre alle solite immagini Noto Emoji, un'alternativa in stile 3D ovunque esista per quel codice — nessuna delle immagini esistenti è stata sostituita.

## 3.86.0 — 2026-11-21

### Migliorato
- **Spazio tra i biglietti e segni di taglio tra ciascuno**: attivando i segni di taglio, lo spazio che prima ingrandiva solo il margine diventa spazio tra i biglietti, e i segni (prima solo nei margini del foglio) appaiono ora anche tra ogni biglietto.

## 3.85.0 — 2026-11-21

### Risolto
- **Vera pagina 404**: un link errato mostrava il generatore nascosto sotto lo stato 404. Ora appare una vera pagina «Pagina non trovata», tradotta, con il link per tornare.
- **Icona di riserva (favicon.ico)**: per strumenti vecchi che controllano solo quel percorso.

## 3.84.0 — 2026-11-21

### Novità
- **Disegno «Compleanno» nella galleria e nel listino**: palloncini, bandierine e coriandoli in rosa, turchese e giallo — il 25° disegno che si aggiunge a quelli già esistenti, perché la festa di compleanno abbia il suo stile su biglietti, listino e gettoni.

## 3.83.0 — 2026-11-21

### Migliorato
- **Più immagini a scelta per articolo del listino**: ogni articolo del catalogo può avere ora fino a 8 immagini (prima 5) — tutti i 93 hanno ricevuto almeno un'alternativa nuova, scelta in tema (l'acqua un'onda, il caffè un mate, la torta coriandoli…).

## 3.82.0 — 2026-11-20

### Risolto
- **Margini diversi riempiendo il foglio con meno biglietti del massimo**: chiedere meno biglietti per foglio del massimo li lasciava in alto a sinistra, con tutto lo spazio libero in basso a destra — il taglio dritto non li separava più bene. Ora restano sempre centrati, con lo stesso margine su tutti i quattro lati.

## 3.81.0 — 2026-11-20

### Novità
- **Etichette di ritiro**: si paga in un posto e si ritira in un altro? Nella pagina del listino, ogni articolo diventa un'etichetta con l'immagine, il nome, il prezzo (se vuoi) e la zona di ritiro (il bar, la cucina…), con le copie che scegli, 24 per foglio A4 con guide di taglio e un colore per zona. Un combo dà un'etichetta per articolo, ciascuna nella zona della sua sezione (sito e app Windows; tutorial e video inclusi).

## 3.80.0 — 2026-11-20

### Novità
- **Combo tra sezioni nel listino**: riunisci da 2 a 4 articoli del catalogo, anche di sezioni diverse (per esempio un panino e una bibita), a un solo prezzo. Il combo compare in una nuova sezione, «Combo e menu», con le immagini degli articoli affiancate, e può avere un nome proprio (sito e app Windows).

## 3.79.0 — 2026-11-20

### Novità
- **Colori e logo nel listino**: puoi cambiare il colore principale, quello di evidenza e quello della carta del disegno (i prezzi si adattano da soli per restare sempre leggibili) e mettere il logo della tua associazione (PNG o JPG) nell'intestazione, a sinistra o a destra, o a piè di pagina (sito e app Windows). I colori e la posizione restano nel file del listino e nel link condiviso; il logo serve solo a disegnare l'anteprima e il PDF e non viene mai salvato.

## 3.78.0 — 2026-11-20

### Novità
- **Fino a 5 immagini a scelta per articolo**: nel listino, premi l'immagine di un articolo del catalogo e scegli quella che preferisci tra un massimo di 5 (l'acqua può essere una goccia, un rubinetto, del ghiaccio, un bicchiere…). La scelta si vede nel PDF e resta nel file del listino e nel link condiviso (sito e app Windows).

## 3.77.0 — 2026-11-20

### Migliorato
- **Liste e righe del listino più ordinate**: tutti gli elenchi a discesa del sito hanno ora l'aspetto degli altri campi, con una freccia che segue il tema (chiaro e scuro). Nel listino, la × per togliere un articolo e il pulsante della foto occupano molto meno spazio, i prezzi non vanno più a una seconda riga e, sul telefono, il nome sta sopra e i campi sotto.

## 3.76.0 — 2026-11-20

### Novità
- **Foto tue nel listino**: su ogni articolo puoi premere «Foto» e mettere una tua immagine (PNG o JPG) al posto dell'icona (fino a 20 per listino; sito e app Windows). La foto viene ridotta sul tuo computer e serve solo a disegnare l'anteprima e il PDF: non viene salvata sul server, nel file del listino né nel link condiviso.

## 3.75.0 — 2026-11-20

### Novità
- **Condividere il listino con un link** (sul sito, quando il servizio ha un database): «Condividi con un link» nella pagina del listino crea un link che chiunque può aprire per vedere e continuare il tuo listino (testi, articoli, prezzi e disegno). Resta salvato 90 giorni dall'ultimo accesso, senza nulla su chi lo condivide; l'Informativa sulla privacy è stata aggiornata.

## 3.74.0 — 2026-11-20

### Novità
- **Due misure nel listino**: attiva «Due misure (due prezzi per articolo)» (sito e app Windows) per scrivere due prezzi per ogni articolo (per esempio piccolo e grande, o l'articolo e il menu). Le due colonne escono allineate, con i nomi che scegli sopra («Piccolo» e «Grande» per impostazione predefinita), e si salvano nel file del listino.

## 3.73.0 — 2026-11-20

### Novità
- **Cartoncini da tavolo**: nel formato del listino scegli «Cartoncini da tavolo (4 per foglio A4)» (sito e app Windows) e il listino esce in cartoncini A6, quattro su un foglio A4 con guide di taglio tratteggiate, pronti da stampare e tagliare per i tavoli (fino a 12 articoli).

## 3.72.0 — 2026-11-20

### Novità
- **Listino «lavagna»**: un nuovo disegno nell'elenco «Occasione e tema» (e nell'app Windows): sfondo verde scuro da lavagna scolastica, cornice di legno e testo a gesso (bianco e giallo), ideale per il chiosco, il dehors o l'aula.

## 3.71.0 — 2026-11-20

### Novità
- **Buoni di gettoni numerati** (nel listino, con una valuta inventata; e «Extras → Listino prezzi… → Buoni numerati…» nell'app Windows): scegli quanti gettoni vale ogni buono, il titolo e una nota, guarda il buono con il disegno del listino e crealo. Si continua nel generatore di lotterie, che numera i buoni con serie, QR di verifica e fogli pronti da stampare.

## 3.70.0 — 2026-11-20

### Novità
- **Generatore di listini prezzi per feste** (`/precario`, e «Extras → Listino prezzi…» nell'app Windows): scegli l'occasione (viene suggerita quella del periodo) e gli articoli da un catalogo con immagini, scrivi i prezzi nella valuta del tuo paese o in una inventata (gettoni…) e scarica il PDF (o un'immagine) pronto da stampare, in A5, A4 o A3 e con i 24 disegni della galleria. C'è anche una nuova guida: «Come fare il listino prezzi di una festa».

## 3.69.0 — 2026-11-19

### Novità
- **Portoghese del Brasile** (`/pt-br`): il sito, le guide e le pagine legali esistono anche in portoghese del Brasile, con il suo vocabolario, un'Informativa sulla privacy adattata alla LGPD brasiliana e la lingua scelta da sola quando il browser è in pt-BR. Il portoghese del Portogallo resta uguale, senza prefisso nell'indirizzo.

## 3.68.0 — 2026-11-19

### Novità
- **Tre nuove guide, per tema** (non per pubblico): come numerare i biglietti di una lotteria, come fare un'estrazione verificabile (rimanda alla pagina «Estrazione») e quanti biglietti fare e a che prezzo. Sono in «Tutte le guide» (`/como-fazer`), in 22 lingue.

## 3.67.0 — 2026-11-19

### Novità
- **Indice delle guide «Come fare»** (`/como-fazer`): una pagina con tutte le guide e un riepilogo di ciascuna; ogni guida termina con link alle altre. Anche nel menu «Aiuto» («Tutte le guide»).
- Le guide e l'indice indicano a Google il loro percorso (Home › Come fare › guida) per mostrarlo nei risultati.

## 3.66.0 — 2026-11-19

### Novità
- **Invito a lasciare un commento:** dopo aver scaricato i biglietti compare (una sola volta per dispositivo) un avviso discreto che invita a lasciare un commento, anonimo se vuoi. Puoi chiuderlo con «Non ora».

## 3.65.0 — 2026-11-19

### Migliorato
- **Un sito più leggero e più sicuro:** chi genera solo biglietti scarica il 24 % di codice in meno (il pannello di amministrazione, l'editor dei modelli e l'estrazione si caricano solo quando si apre la pagina). Il sito ora invia anche intestazioni di sicurezza e risponde ai verificatori di link e alle anteprime di condivisione.

## 3.64.0 — 2026-11-19

### Novità
- **Copia di sicurezza settimanale dei dati del pannello di amministrazione:** ogni lunedì il servizio salva, nell'archiviazione dello stesso fornitore del database, una copia di storico, obiettivi, registro delle azioni, commenti e testi SEO (ultime 8 settimane), con uno script per ripristinarla.

## 3.63.0 — 2026-11-19

### Novità
- **Prestazioni reali del sito nelle statistiche:** il pannello di amministrazione mostra, per giorno, quanto impiega la pagina ad apparire, quanto si sposta il contenuto e quanto impiega a rispondere a un clic, misurato nei browser dei visitatori (cellulare e computer). Solo tre numeri anonimi per visita; l'Informativa sulla privacy è stata aggiornata.

## 3.62.0 — 2026-11-19

### Novità
- **Provenienza delle visite nelle statistiche:** il pannello di amministrazione mostra ora da dove arrivano le visite, in categorie generali (ricerca, social network, e-mail, altri siti o dirette) e per campagna (utm_source), per misurare una diffusione. L'indirizzo della pagina di origine e l'IP non vengono mai conservati; l'Informativa sulla privacy è stata aggiornata.

## 3.61.0 — 2026-11-19

### Novità
- **Registro delle azioni nel pannello di amministrazione:** chi ha fatto cosa e quando nel pannello viene conservato per 400 giorni (accessi, commenti eliminati o nascosti, chiavi API, testi SEO, obiettivi), senza dati dei visitatori né password.

## 3.60.0 — 2026-11-19

### Novità
- **Obiettivi giornalieri nel pannello di amministrazione:** il responsabile fissa un traguardo al giorno (sessioni, generazioni, numeri generati, download…) e vede se l'ultimo giorno l'ha raggiunto, la media degli ultimi 7 giorni e in quanti è stato raggiunto; il rapporto giornaliero via e-mail ha la stessa sezione.

## 3.59.0 — 2026-11-19

### Novità
- **Commenti con stato nel pannello di amministrazione:** il responsabile può segnare ogni commento come letto, preferito o nascosto (un commento nascosto scompare dalla pagina pubblica ma non si perde), filtrare per stato e vedere quanti restano da leggere.

## 3.58.0 — 2026-11-19

### Novità
- **Quote dell'hosting gratuito nel pannello di amministrazione:** si vede quante delle 750 ore mensili di Render il servizio ha usato (con la proiezione a fine mese) e quanto spazio occupa il database nel piano gratuito di Neon, con avviso nel rapporto giornaliero via e-mail prima che le quote finiscano.

## 3.57.0 — 2026-11-19

### Novità
- **Indicatori di versione nei grafici del pannello di amministrazione:** ogni grafico giornaliero segnala il giorno in cui è arrivata una nuova versione dell'app (e il rapporto giornaliero dice quale), per collegare un aumento di errori o dei tempi di risposta all'aggiornamento che lo ha causato.

## 3.56.0 — 2026-11-19

### Novità
- **Riepilogo settimanale e mensile via e-mail per il responsabile del sito:** il lunedì arriva il riepilogo della settimana e il giorno 1 quello del mese, con i totali confrontati con il periodo precedente e una miniatura di ogni giorno. Leggono dallo storico permanente. Solo conteggi.

## 3.55.0 — 2026-11-19

### Novità
- **Avvisi immediati via e-mail per il responsabile del sito:** se c'è una serie di errori del server, riavvii del motore, memoria vicina al limite o database che non risponde, arriva subito un avviso (senza attendere il rapporto giornaliero e senza ripetersi per 6 ore). Solo conteggi.

## 3.54.0 — 2026-11-19

### Novità
- **Storico permanente nel pannello di amministrazione:** dopo la mezzanotte si salva un riepilogo di ogni giorno, quindi l'evoluzione giornaliera mostra mesi e fino a 2 anni (prima solo 90 giorni). Solo conteggi, come il resto del pannello.

## 3.53.0 — 2026-11-19

### Novità
- **Rapporto giornaliero via e-mail per il responsabile del sito:** ogni giorno, subito dopo la mezzanotte, arriva un'e-mail con tutto ciò che è stato registrato nel giorno appena finito (utilizzo, pubblico, errori e risorse del server), confrontato con la media dei 7 giorni precedenti, per seguire l'app senza aprire il pannello. Solo conteggi: mai dati dei visitatori.

## 3.52.0 — 2026-11-19

### Migliorato
- **Commenti senza indirizzo IP:** al posto dell'IP si conserva solo il paese da cui è stato inviato il commento (lo vede solo il responsabile del sito). L'indirizzo IP non viene più conservato: quelli dei commenti precedenti sono stati eliminati e l'Informativa sulla privacy è stata aggiornata.

## 3.51.0 — 2026-11-19

### Novità
- **Commenti:** una pagina «Commenti» dove tutti vedono cosa pensano gli altri del generatore, e una pagina per lasciare il proprio: si può restare anonimi o mostrare un nome (senza nome compare «Visitatore n. …»). L'indirizzo IP è conservato solo per il responsabile del sito, per limitare gli abusi, non viene mai mostrato e si elimina dopo 90 giorni.
- **Segnala un problema:** nuova pagina dove descrive un errore e, premendo «Apri», viene creato direttamente sul GitHub del progetto, senza account (il suo IP non viene inviato e le informazioni tecniche del browser solo se le aggiunge).
- Le due pagine e i pulsanti «Commenti» e «Segnala un problema» sono ben visibili nell'intestazione, nel menu e a piè di pagina; l'Informativa sulla privacy (22 lingue) spiega cosa viene conservato.

## 3.50.0 — 2026-11-18

### Migliorato
- **Un'intestazione che si adatta allo schermo:** tutte le opzioni stanno a destra, su una sola riga e senza vuoti, e mentre lo schermo si restringe passano una a una in un menu «hamburger» (prima la modalità chiaro/scuro e lo stile, per ultima la donazione). Sul telefono restano solo il nome dell'app e il pulsante del menu, che apre pagine, aiuto, condivisione e impostazioni.

## 3.49.0 — 2026-11-18

### Novità
- **Pannello con l'evoluzione giorno per giorno:** una nuova vista «Evoluzione giornaliera» mostra, fino a 90 giorni, tutto ciò che il server salva nel database (sessioni, generazioni, numeri generati, lingue, paesi, stili, galleria, editor, API, richieste, tempi di risposta, CPU e memoria…), con la tendenza di ogni indicatore e il download di tutto in CSV. È una funzione del pannello del proprietario: i visitatori non notano differenze.

## 3.48.0 — 2026-11-18

### Migliorato
- **Menu «Aiuto» nell'intestazione:** il tutorial, il video e le guide «Come fare» sono riuniti in un'unica scheda, «Aiuto». L'intestazione è più corta e il nome dell'app compare sempre per intero su una sola riga, in qualsiasi lingua e dimensione dello schermo.

## 3.47.0 — 2026-11-15

### Migliorato
- **Galleria di modelli:** l'elenco dei disegni non viene più tagliato né messo fuori posto in alcuni temi; ogni premio ha il suo numero; ogni casella di testo mostra il limite di caratteri (ad esempio 12/50); e il pulsante «Usa questo modello» non resta più attaccato all'ultima casella.
- **Data dell'estrazione in un calendario proprio:** al posto del campo del browser (che mostrava «gg/mm/aaaa» e un selettore in una lingua diversa da quella del sito) c'è un calendario nelle 22 lingue, con mesi e giorni della settimana nella lingua scelta, la data scritta come la scrive quella lingua, il giusto primo giorno della settimana e i pulsanti «Oggi» e «Cancella». Funziona con la tastiera (frecce, Pag su/giù, Home/Fine, Invio ed Esc).
- **Un «Informazioni» più completo:** il testo è stato riscritto, nelle 22 lingue, e spiega a chi è destinato il generatore, cosa fa, cosa fare dopo la stampa, come protegge la privacy e dove si può usare.

## 3.46.0 — 2026-11-15

### Migliorato
- **Donazione più visibile:** quando il servizio ha un link per le donazioni, il pulsante compare ora nell'intestazione (accanto a «Condividi») e, dopo aver generato i file, con un breve invito. Resta anche a piè di pagina.

## 3.45.0 — 2026-11-14

### Migliorato
- **Galleria di modelli su una sola riga:** i 24 disegni si scelgono ora in una casella di una riga in cui ogni opzione mostra una miniatura del modello, invece di una lunga lista di pulsanti. Funziona con mouse, tocco e tastiera (frecce, Home/Fine, una lettera, Invio ed Esc).

## 3.44.0 — 2026-11-14

### Migliorato
- **Privacy:** i conteggi d'uso includono ora il paese della visita (solo il codice, ricavato dalla rete dell'hosting; l'indirizzo IP continua a non essere conservato). L'informativa sulla privacy lo spiega in tutte le 22 lingue.

## 3.43.1 — 2026-11-14

### Migliorato
- **Piè di pagina più pulito:** le guide «Come fare» compaiono ormai solo nel gruppo dell'intestazione; non si ripetono più in fondo alla pagina.

## 3.43.0 — 2026-11-14

### Migliorato
- **Data dell'estrazione in un calendario:** nella galleria dei modelli si sceglie la data in un calendario e poi come appare sul biglietto (31/12/2026, 31 dic 2026, 31 dicembre 2026 o con il giorno della settimana), scritta nella lingua del sito. Si può ancora scrivere a mano, ora fino a 60 caratteri.
- **Testi più larghi:** le pagine di testo (guide, tutorial, termini…) ora occupano tutta la larghezza della pagina, con meno righe e paragrafi.

## 3.42.0 — 2026-11-14

### Migliorato
- **Intestazione:** il nuovo gruppo «Come fare», accanto al tutorial, raccoglie le guide (scuole, associazioni, club, vigili del fuoco, feste di quartiere e parrocchie). Il pulsante «Condividi» è passato dal piè di pagina all'intestazione, in evidenza, e il suo elenco mostra le icone di WhatsApp, Telegram, Facebook, e-mail e «Copia link».

## 3.41.0 — 2026-11-14

### Migliorato
- **Anteprima automatica:** quando cambia il modello, le cifre, il logo o qualsiasi campo che modifica la pagina finale (numeri, cifre, foglio, serie, colori, QR…), l'anteprima con numeri reali si rifà da sola, senza premere «Anteprima». Se qualcosa non va, il motivo compare accanto al visore, senza finestre.

## 3.40.0 — 2026-11-14

### Novità
- **Da 3 a 10 premi nella galleria:** nei 24 disegni della galleria si sceglie quanti premi ha il biglietto (da 3 a 10; prima al massimo 3). Da 6 in su vanno su due colonne. Anche nell'app Windows.

## 3.39.0 — 2026-11-13

### Novità
- **App Windows 2.7:** la galleria e l'editor di modelli accettano ora latino esteso, vietnamita, greco, cirillico, cinese, giapponese e coreano, come il sito dalla 3.37 (l'hindi, l'arabo e l'ebraico mancano ancora). Si scarica dalla pagina del Changelog.

## 3.38.0 — 2026-11-13

### Novità
- **Pulsante «Condividi»:** a piè di pagina e, dopo aver generato i file, nella scheda della consegna. Apre un breve elenco (condivisione del telefono o del computer, WhatsApp, Telegram, Facebook, e-mail e «Copia link») per far conoscere il generatore ad altre associazioni, scuole e comitati di feste. I link contengono solo l'indirizzo del sito nella lingua in uso: nessun tracciamento, nulla viene conservato. Ha un argomento nel tutorial e un video.

## 3.37.0 — 2026-11-13

### Novità
- **Più lettere nella galleria e nell'editor di modelli:** i testi possono ora usare il latino esteso (polacco, ceco, rumeno, turco…), il **vietnamita, il greco, il cirillico (russo, ucraino)**, il **cinese, il giapponese e il coreano**. L'hindi, l'arabo e l'ebraico mancano ancora (richiedono una tecnologia di scrittura che il generatore di PDF non ha) e mostrano un avviso invece di un'immagine rovinata. Nei PDF cambia solo il testo scritto da chi usa; ciò che usciva già uguale resta uguale.

## 3.36.0 — 2026-11-13

### Novità
- **Guida «Come fare» per le parrocchie:** «Per le parrocchie» (link a piè di pagina), con il passo passo per fare una lotteria parrocchiale: feste del patrono, sagre, lavori, cesti di Natale e catechismo. È in tutte le 22 lingue e ricorda di verificare in Comune se la lotteria richiede un'autorizzazione.

## 3.35.0 — 2026-11-13

### Novità
- **App Windows 2.6:** il menu «Extras» guadagna «Salva richiesta…» e «Apri richiesta…» (un file .rifas con i numeri, il nome, le serie, i colori e i segni di taglio, senza modello né percorsi), l'editor di modelli può aggiungere immagini (PNG o JPG) e «Vista → Visuale» passa da 2 ai 14 temi del sito (solo i colori). Porta anche ciò che è arrivato dalla 2.4: l'editor, i 24 disegni della galleria e le 22 lingue.

## 3.34.0 — 2026-11-13

### Novità
- **Tre nuove guide «Come fare»:** «Per i club», «Per i vigili del fuoco» e «Per le feste di quartiere» (link a piè di pagina), con il passo passo per fare una lotteria in ogni caso. Sono in tutte le 22 lingue e ricordano di verificare in Comune se la lotteria richiede un'autorizzazione.

## 3.33.0 — 2026-11-13

### Novità
- **API pubblica per lotti** (`/api/v1`, con Swagger su `/api/v1/docs`): permette ad altri programmi di generare più richieste di biglietti da un solo modello, con chiave, quote giornaliere e limiti. Chi usa il sito passa sempre per primo.
- **Quattro nuove lingue:** catalano, ucraino, indonesiano e vietnamita. Il sito e l'app Windows passano a 22 lingue, con tutorial, termini, privacy, guide pratiche e schermate.
- **Testi per i motori di ricerca modificabili per lingua:** il proprietario modifica nel pannello di amministrazione titoli, descrizioni e guide di ogni lingua, salvati nel database e senza nuovo deploy.

## 3.32.0 — 2026-11-13

### Novità
- **20 nuovi modelli nella galleria (24 in totale):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Tutti disegnati da zero per questo progetto, con matrice, sul sito e nell'app Windows (dove la galleria diventa un elenco a discesa).

## 3.31.0 — 2026-11-13

### Novità
- **Editor di modelli v2:** annulla e ripeti (Ctrl+Z, Ctrl+Y), duplica (Ctrl+D), cambia l'ordine di disegno, aggiungi il logo (PNG o JPG) e **condividi il disegno con un link**: resta salvato 90 giorni dall'ultimo accesso, senza immagini e senza dati su chi condivide (compare solo se il servizio ha un database). L'informativa sulla privacy lo dice.
- **App Windows 2.5:** riceve l'editor di modelli (menu Extra) e passa a Python 3.15.

### Migliorato
- Il Changelog ha un link per scaricare l'app Windows.

## 3.30.0 — 2026-11-12

### Novità
- **Pagine «Come fare»:** due guide scritte, «Per le scuole» e «Per le associazioni» (link nel piè di pagina), con il passo passo per fare una lotteria: disegnare il biglietto, una serie per classe o venditore, stampare con segni di taglio, controllare le vendite e fare un'estrazione verificabile. Sono nelle 18 lingue e ricordano di verificare in comune se la lotteria richiede un'autorizzazione.

## 3.29.0 — 2026-11-12

### Migliorato
- **Annunci ai lati:** quando gli annunci sono attivi (per ora non lo sono), sugli schermi larghi compaiono ai due lati del contenuto, uno per lato, fissi e senza spostare la pagina; sugli altri schermi c'è un solo blocco in fondo alla pagina. Continuano a non comparire nell'editor, nei file generati né nell'app Windows.

## 3.28.0 — 2026-11-12

### Novità
- **Annunci di Google (predisposti, disattivati):** il sito può mostrare un blocco di annunci di Google (AdSense) in fondo alla pagina iniziale, al tutorial, a «Informazioni», all'estrazione e al changelog. Non compaiono mai nell'editor, nei file generati, nella verifica dei biglietti, nel pannello né nell'app Windows, e nello Spazio economico europeo e nel Regno Unito solo dopo la sua scelta nel messaggio di consenso di Google. L'informativa sulla privacy lo dice, nelle 18 lingue, quando gli annunci sono attivi; per ora sono disattivati finché il titolare del servizio non li configura.

## 3.27.0 — 2026-11-12

### Novità
- **Editor di modelli:** invece di un modello di Canva, disegni il biglietto sul sito (pagina «Editor di modelli», collegata dal passo 1): aggiunga testi, rettangoli, linee e il numero 0001 (una volta, o due con la matrice), trascini ogni elemento con il mouse o le frecce, cambi colori, dimensioni e sfondo e prema «Usa questo modello». Lo schermo usa il carattere Vera, lo stesso del PDF: ciò che vede è ciò che ottiene; la bozza resta solo nel browser. I testi non possono contenere sequenze come 0123, che il programma confonderebbe con il numero del biglietto (lo schermo e il server avvisano).

## 3.26.0 — 2026-11-12

### Novità
- **Cinque nuovi temi:** Halloween, Spiaggia, Giornale antico, Terminale verde e Manifesto del circo, ciascuno in chiaro e scuro. Il sito ha ora 14 temi; la struttura è uguale in tutti (cambiano solo colori e aspetto).

## 3.25.0 — 2026-11-08

### Novità
- **Un indirizzo per lingua per i motori di ricerca:** ogni lingua ha il proprio indirizzo (/en, /ja/tutorial…) con titolo, descrizione e testo in quella lingua, e il sito indica a Google quali versioni sono equivalenti (hreflang). Il portoghese resta su /. La lingua scelta compare ora nella barra degli indirizzi.

## 3.24.1 — 2026-11-08

### Migliorato
- **Caselle allineate:** «Un colore per serie» e le altre caselle ora stanno accanto al loro testo, non all'estremità opposta della scheda.

## 3.24.0 — 2026-11-08

### Migliorato
- **Tutorial con schermate del sito:** gli argomenti di base del tutorial mostrano ora il sito stesso, in tutte le 18 lingue, invece dell'app Windows.

## 3.23.0 — 2026-11-08

### Novità
- **Tutorial e video per ogni funzione:** il tutorial ha un argomento per funzione (serie, elenco e foglio di controllo, segni di taglio, galleria, marchio proprio, QR, estrazione, salvare e condividere, installare come app, temi), ciascuno con un breve video registrato nell'interfaccia stessa, in portoghese e inglese.
- **Changelog, Termini, Privacy e Contatti in 18 lingue:** il testo appare nella lingua scelta. Il Changelog ha un riassunto tradotto di ogni versione (quello completo è in portoghese); i testi legali sono traduzioni senza revisione madrelingua e, in caso di differenze, prevale la versione portoghese.
- **App Windows 2.4** con ciò che il sito ha ottenuto dalla 3.10: menu «Extra» con serie, prefissi e colore per serie, numeri esclusi, colore dei numeri, logo, segni di taglio, galleria di modelli, estrazione verificabile ed esportazione dell'elenco (CSV) e del foglio di controllo; e l'aspetto natalizio automatico a dicembre. Il QR di verifica e l'installazione come app restano solo sul sito.

## 3.22.0 — 2026-11-08

### Migliorato
- **Contrasto dei 9 temi misurato davvero:** un test in un browser misura il testo contro i pixel reali dello sfondo, in chiaro e scuro (WCAG AA), e ciò che non passava è stato corretto.
- I grandi numeri decorativi dei passi non sono più letti dagli screen reader.

## 3.21.0 — 2026-11-08

### Novità
- **Estrazione verificabile** (pagina «Estrazione»): estrae numeri da un intervallo (con numeri da escludere) in modo che chiunque possa ripeterla e ottenere lo stesso risultato, con un seme pubblico. Avviene nel browser e «Copia collegamento» condivide la stessa estrazione.
- Il metodo è descritto passo per passo, con un'implementazione di riferimento che dà gli stessi numeri del sito.

## 3.20.0 — 2026-11-08

### Novità
- **QR su ogni biglietto:** un QR di verifica in un angolo di ogni biglietto (modelli con un solo biglietto), con scelta di angolo e dimensione. Leggerlo apre una pagina che conferma che questo servizio ha emesso il codice per quel biglietto. È firmato con una chiave che ha solo il server; nessun database. Non prova pagamento né vincita.
- Compare solo se il gestore del servizio configura la chiave. Le richieste con QR hanno un tetto di 10 000 numeri.

## 3.19.0 — 2026-11-08

### Novità
- **Marchio proprio:** il colore dei numeri (qualsiasi modello; il colore della serie prevale) e il **logo** dell'associazione su ogni biglietto (PNG o JPG fino a 2 MB, modelli con un solo biglietto), con angolo e dimensione (dal 10 al 40 %). Il PNG mantiene la trasparenza.
- Il logo resta solo nella sessione (si cancella con essa e con «Cancella tutto») e si vede nell'anteprima.

## 3.18.0 — 2026-11-08

### Novità
- **Galleria di modelli:** scelga uno di quattro disegni (Bosque, Quermesse, Natal e Gala), scriva titolo, organizzazione, fino a tre premi e data, guardi l'anteprima e prema «Usa questo modello»: modello e cifre sono pronti. Ogni disegno è un biglietto con matrice.
- I disegni sono originali di questo progetto, nel carattere libero Vera. Il carattere ha solo l'alfabeto latino: con altre lettere compare un avviso.

## 3.17.0 — 2026-11-08

### Novità
- **Segni di taglio:** una casella nel pannello del foglio (modelli con un solo biglietto) disegna brevi tratti nei margini, a prolungare ogni linea di taglio. Servono almeno 3 mm di margine.
- La **matrice** (il numero due volte su ogni biglietto) già funzionava: ora è testata e documentata.
- La **rifilatura** è già rispettata: se il PDF di Canva ha una TrimBox più piccola della pagina, il biglietto è solo ciò che sta dentro.

## 3.16.0 — 2026-11-08

### Novità
- **Esportare l'elenco dei biglietti (CSV):** un file per Excel o Calc, un biglietto per riga (serie, numero e colonne Nome, Contatto e Pagato vuote), con prefissi, serie e numeri esclusi.
- **Foglio di controllo vendite (PDF):** una tabella A4 da stampare e compilare a mano (36 biglietti per pagina, con casella «pagato»). Nelle lingue le cui lettere il PDF non sa scrivere, le intestazioni escono in inglese.
- Nulla viene conservato sul server: l'elenco nasce solo dal modulo.

## 3.15.0 — 2026-11-08

### Novità
- **Serie e prefissi:** un testo prima delle cifre (A- dà A-0001). Con più serie separate da virgole, ognuna ripete l'intervallo e ha i propri PDF. Il prefisso accetta lettere, spazio, punto, trattino e barra (fino a 6 caratteri, senza cifre).
- **Saltare numeri:** 13, 100-110 toglie quei numeri dalla sequenza (riepilogo, file e verifica contano solo ciò che si stampa).
- **Un colore per ogni serie.**
- Tutto questo va anche in «Copia collegamento» e nell'anteprima.

## 3.14.0 — 2026-11-08

### Novità
- **Installare come app (PWA):** installi il sito su telefono o computer; il guscio dell'app si apre anche senza rete (generare richiede ancora il server). Un semplice service worker conserva solo la pagina, i file dell'app e i testi dell'interfaccia, e non tocca mai i suoi file né le richieste di generazione.

## 3.13.0 — 2026-11-08

### Novità
- **Ricordare il file delle cifre:** chi torna l'anno dopo non lo ripete. Resta solo nel suo browser (mai sul server) e si riusa con un modello nuovo; sceglierne un altro lo sostituisce e «Cancella tutto» lo elimina.
- **Copia collegamento:** un pulsante che copia un collegamento con i valori del modulo (da, a, modo, massimo per file, carta, margine e nome). Chi lo apre vede gli stessi valori; i file non viaggiano mai nel collegamento.

## 3.12.0 — 2026-11-08

### Novità
- Pagine **Termini di utilizzo**, **Informativa sulla privacy** e **Contatti**, collegate a piè di pagina. Sono versioni provvisorie, da rivedere con supporto legale prima che il servizio sia a pagamento.
- **Pulsante di donazione** a piè di pagina: compare solo se il proprietario configura il collegamento. L'e-mail di contatto e il nome del responsabile vengono anch'essi dalla configurazione del server, mai dal codice.

## 3.11.0 — 2026-11-08

### Novità
- **Imbuto di utilizzo** nel pannello di amministrazione: quanti eventi ci sono a ogni fase (sessione, modello, cifre, anteprima, generazione, download) e quale parte della fase precedente è arrivata alla successiva. Mostra dove le persone rinunciano. Conta eventi, non persone.

## 3.10.0 — 2026-11-08

### Novità
- Questa pagina: il **Changelog**, con tutto ciò che cambia, versione per versione.
- A **dicembre** il tema visivo automatico è il **Natale** (per chi non ne ha mai scelto uno). Scegliere un altro tema resta memorizzato.

### Migliorato
- Una dipendenza in meno sul server (`python-multipart` non era più usato: i file arrivano come corpo grezzo).

## 3.9.0 — 2026-11-08

### Novità
- Layout pensato per **schermi grandi** (4K, ultra-wide) e **telefoni recenti**: intestazione compatta e pulsanti da 44 px.
- L'anteprima mostra un'immagine quando il browser non può mostrare PDF nella pagina (Chrome su Android).
- Il pannello di amministrazione registra il **tipo di schermo** (classe, dimensione, famiglia) senza conservare nulla di personale.
- Il servizio si richiama ogni 10 minuti per non addormentarsi.

## 3.8.0 — 2026-11-08

### Novità
- **Pannello di amministrazione** (solo per il proprietario, con password) con grafici e spiegazioni su sistema e uso: solo aggregati, mai dati personali.

## 3.7.0 — 2026-11-08

### Novità
- **SEO**: titolo, descrizione e testo per pagina, `robots.txt`, `sitemap.xml` e un vero 404 per le pagine inesistenti.

## 3.6.0 — 2026-11-08

### Migliorato
- Il sito consegna **un solo file JavaScript**, offuscato e precompresso: ciò che viaggia è molto più piccolo di prima.

## 3.5.0 — 2026-11-08

### Novità
- Tema visivo **Matrix Gamer**: pioggia di caratteri verdi e bagliore neon.

## 3.4.0 — 2026-11-08

### Migliorato
- Gli stili passano a **Sass** e escono in **un solo CSS**. La struttura della pagina è uguale in tutti i temi: un tema cambia solo colori e formattazione.

## 3.3.0 — 2026-11-07

### Novità
- **Temi visivi**: Premiado (il nuovo aspetto predefinito) e altri sette (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala e Natal), ciascuno in chiaro e scuro.
- Nuova icona dell'applicazione.
