"""Termini, privacy e contatti in italiano: traduzione di `pt.py` (stesse pagine, sezioni, paragrafi e {segnaposto}). Senza revisione madrelingua; prevale il portoghese."""
FRASES = {
    "responsavel_com": "Il servizio è gestito da {nome}.",
    "responsavel_sem": "Il servizio è gestito dal suo autore, la persona che lo rende disponibile online.",
    "contacto_com": "Può contattarci a {email}.",
    "contacto_sem": "Al momento non c'è un contatto pubblico.",
    "contacto_pagina_com": "Per dubbi, errori o suggerimenti scriva a {email}. Rappresenta un'associazione, un comune o una tipografia? Scriva anche a noi.",
    "contacto_pagina_sem": "Al momento non c'è un contatto pubblico. Può lasciare un commento sul sito; i commenti sono pubblici, quindi non vi scriva i suoi recapiti.",
    "atualizado": "1 gennaio 2027",
}

AVISO = ("Versione provvisoria, da rivedere con supporto legale. Se qualcosa qui differisce da ciò che fa il servizio, ci chieda di correggerlo. "
         "È una traduzione senza revisione madrelingua: in caso di differenze prevale la versione portoghese.")

TEXTOS = {
    "termos": {
        "titulo": "Termini di utilizzo",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Che cos'è questo servizio",
             "paragrafos": ["Il Generatore di rifle crea biglietti numerati e altri materiali per feste e raccolte fondi, come listini, buoni, etichette, manifesti e calendari. Ha anche una pagina per estrarre numeri. Non vende biglietti, non riceve il denaro della lotteria e non conserva elenchi di partecipanti. L'estrazione non ha, di per sé, valore legale.",
                            "{responsavel}"]},
            {"titulo": "Chi organizza la lotteria ne è responsabile",
             "paragrafos": ["Lotterie, tombole ed estrazioni sono soggette a norme di legge (per esempio autorizzazioni del comune e regole per le associazioni) che variano caso per caso. "
                            "Chi organizza la lotteria è l'unico responsabile del rispetto della legge, della riscossione e della consegna dei premi. Questo servizio non fornisce consulenza legale."]},
            {"titulo": "Uso consentito",
             "paragrafos": ["Il servizio è gratuito e per un uso ragionevole. Non può essere usato per produrre biglietti di frodi né per sovraccaricare il server: ci sono limiti alla dimensione "
                            "dei file, ai numeri per richiesta ({max_numeros}) e alle richieste al minuto, e una sola generazione alla volta."]},
            {"titulo": "I suoi file",
             "paragrafos": ["Il modello e le cifre servono solo a generare i suoi biglietti e vengono cancellati dal server dopo {validade} minuti di inattività, o quando preme «Cancella tutto». "
                            "Non li usiamo per altro. Restano suoi: basta avere il diritto di usare ciò che carica (immagini, caratteri, loghi)."]},
            {"titulo": "Nessuna garanzia",
             "paragrafos": ["Il servizio è fornito «così com'è», senza garanzia di essere sempre disponibile o privo di errori. Controlli sempre i PDF prima di stampare (il servizio verifica "
                            "i numeri generati, ma il controllo finale è suo). Nei limiti consentiti dalla legge, non rispondiamo di perdite legate all'uso del servizio."]},
            {"titulo": "Modifiche",
             "paragrafos": ["Questi termini possono cambiare; la data dell'ultimo aggiornamento è {atualizado}. Se un giorno il servizio diventerà a pagamento, verrà detto chiaramente prima di addebitare."]},
            {"titulo": "Contatti", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Informativa sulla privacy",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Riepilogo",
             "paragrafos": ["Non ci sono account, né pubblicità, né strumenti di tracciamento di terzi. I suoi file vengono cancellati dal server entro {validade} minuti. "
                            "Le statistiche d'uso sono solo numeri aggregati."]},
            {"titulo": "Quali dati trattiamo",
             "paragrafos": ["I file che carica (modello e cifre) sono trattati solo per generare i biglietti, restano in una cartella temporanea del server e vengono cancellati dopo {validade} minuti "
                            "di inattività o quando preme «Cancella tutto»."
                            " I testi che scrive per i biglietti, come quello del retro, servono solo a creare i PDF e vengono cancellati con essi; non entrano nelle statistiche né nei registri, e quello del retro non è incluso nemmeno nel codice per un altro dispositivo."
                            " Se mette un testo diverso su ogni biglietto (nomi di invitati, per esempio), la colonna scelta viene inviata al server solo per creare l'anteprima e il PDF. È trattata in memoria e non viene conservata dopo la risposta: né su disco, né nei registri, nelle statistiche o nei messaggi di errore.",
                            "Per sapere come viene usato il servizio registriamo conteggi: quante visite, generazioni e download, la lingua e il tema scelti e il tipo di schermo. "
                            "Registriamo anche il paese della visita (solo il codice, per esempio «PT»), che la rete dell'hosting ricava dall'indirizzo IP; l'IP in sé non lo conserviamo. Non registriamo mai indirizzi IP, nomi di file, contenuto dei file né l'identificazione completa del browser.",
                            "L'indirizzo IP è usato solo in memoria, per istanti, per limitare il numero di richieste al minuto, e non viene conservato da noi. Il fornitore di hosting "
                            "(Render, a Francoforte, nell'Unione europea) può registrare indirizzi IP nei suoi registri tecnici.",
                            "Per badge, attestati e segnaposto, l'elenco dei nomi e i testi vengono inviati al server solo per creare il PDF e non vengono conservati. Nei conteggi entrano solo il modello scelto e quanti nomi erano, per fasce."]},
            {"titulo": "Nel suo browser",
             "paragrafos": ["Conserviamo nel suo browser (archiviazione locale) le sue preferenze: la lingua, il tema visivo, la modalità chiara o scura e gli ultimi valori del modulo. "
                            "Per non ripetere il lavoro da un anno all'altro, anche il file delle cifre può restare nel suo browser (mai sul nostro server); «Cancella tutto» lo elimina. "
                            "Non usiamo cookie pubblicitari né di tracciamento.",
                            "Le estrazioni che fa nella pagina dell’estrazione (data, titolo, numeri estratti e link) restano in un elenco nel suo browser, solo su questo dispositivo e senza nomi degli acquirenti; può eliminarle una per una o tutte nella pagina stessa.",
                            "I video del blog sono su YouTube, di Google. Il lettore video si apre solo quando fa clic sul video; da quel momento YouTube riceve il suo indirizzo IP e applica le proprie regole sulla privacy."]},
            {"titulo": '«I miei salvataggi»',
             "paragrafos": ['Il pulsante «Salva per la prossima volta» salva il modello, le cifre e le opzioni, con il nome scelto, solo nel suo proprio browser; non arrivano mai al nostro server e può eliminarli in qualsiasi momento nella stessa finestra.',
                            'Se richiede un codice per usare lo stesso salvataggio su un altro dispositivo, solo le opzioni e il nome che gli ha dato (mai i file) restano sul server, per 90 giorni; trascorso tale termine il codice smette di funzionare da solo.']},
            {"titulo": "Base giuridica e conservazione",
             "paragrafos": ["Trattiamo questi dati per legittimo interesse a fornire il servizio e a mantenerlo sicuro (GDPR, articolo 6, paragrafo 1, lettera f). I file durano minuti; "
                            "i conteggi aggregati non identificano nessuno."]},
            {"titulo": "Tabellone dei numeri",
             "paragrafos": ["Nella pagina «Tabellone dei numeri», i numeri occupati, i nomi che scrive e il nome della lotteria restano salvati solo nel suo browser (archiviazione locale), finché non preme «Cancella tutto» o cancella i dati di questo sito; alcuni browser li cancellano da soli dopo un po' di tempo senza visite. Non li inviamo al nostro server e non entrano nelle statistiche.",
                            "I nomi escono dalla pagina solo quando li porta con sé: nel file o nell'elenco che salva, o nell'immagine, se sceglie di mostrarli. All'estrazione passano solo numeri. Sono dati di altre persone: spetta a chi organizza la lotteria conservarli solo finché servono e mostrarli solo a chi deve vederli."]},
            {"titulo": "Cartelle del bingo",
             "paragrafos": ["Nella pagina «Cartelle del bingo», le parole e il nome della festa vengono inviati al server solo per creare il PDF e non vi vengono conservati. Nei conteggi entrano solo il tipo di bingo e quante cartelle erano, per fasce. Le scelte, le parole e ciò che è già uscito restano nel tuo browser (archiviazione locale), per non perdere il gioco, finché non premi «Ricomincia» o cancelli i dati di questo sito."]},
            {"titulo": "Fogli di organizzazione",
             "paragrafos": ["Nei fogli di organizzazione (presenze, compiti e chi porta cosa), quello che scrivi viene inviato al server solo per creare il PDF e non viene salvato. Nei conteggi entrano solo il foglio scelto e se era in bianco."]},
            {"titulo": "Piano dei tavoli",
             "paragrafos": ["Nella pagina «Piano dei tavoli», i nomi che incolli, il nome della cena e i tavoli restano salvati solo nel tuo browser (archivio locale), finché non premi «Cancella tutto» o cancelli i dati di questo sito. Non li inviamo al nostro server e non entrano nelle statistiche. I nomi escono da lì solo se li stampi. Sono dati di altre persone: conservali solo per il tempo necessario."]},
            {"titulo": "I suoi diritti",
             "paragrafos": ["Ha diritto di accesso, rettifica, cancellazione e opposizione, e di presentare reclamo alla sua autorità per la protezione dei dati (in Portogallo la CNPD, cnpd.pt). "
                            "Poiché non conserviamo dati che la identifichino, in pratica c'è poco da consultare o cancellare; in caso di dubbi, ci contatti."]},
            {"titulo": "Chi risponde", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Aggiornamento", "paragrafos": ["Ultimo aggiornamento: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Contatti",
        "aviso": "",
        "seccoes": [
            {"titulo": "Ci scriva",
             "paragrafos": ["{contacto_pagina}",
                            "Se trova un errore, ci dica cosa ha fatto e cosa si aspettava; non invii il suo modello se contiene dati personali."]},
        ],
    },
}
