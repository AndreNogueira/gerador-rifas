"""Nutzungsbedingungen, Datenschutz und Kontakt auf Deutsch: Übersetzung von `pt.py` (gleiche Seiten, Abschnitte, Absätze und {Platzhalter}). Ohne muttersprachliche Prüfung; das Portugiesische gilt."""
FRASES = {
    "responsavel_com": "Der Dienst wird von {nome} betrieben.",
    "responsavel_sem": "Der Dienst wird von seinem Autor betrieben, der Person, die ihn online anbietet.",
    "contacto_com": "Sie erreichen uns unter {email}.",
    "contacto_sem": "Derzeit gibt es keinen öffentlichen Kontakt.",
    "contacto_pagina_com": "Bei Fragen, Fehlern oder Vorschlägen schreiben Sie an {email}. Vertreten Sie einen Verein, eine Gemeinde oder eine Druckerei? Schreiben Sie uns ebenfalls.",
    "contacto_pagina_sem": "Derzeit gibt es keinen öffentlichen Kontakt. Sie können auf der Website einen Kommentar hinterlassen; Kommentare sind öffentlich, schreiben Sie dort also keine Kontaktdaten hinein.",
    "atualizado": "1. Januar 2027",
}

AVISO = ("Vorläufige Fassung, noch mit juristischer Unterstützung zu prüfen. Weicht etwas hier von dem ab, was der Dienst tut, bitten Sie uns, es zu berichtigen. "
         "Dies ist eine Übersetzung ohne muttersprachliche Prüfung: Bei Abweichungen gilt die portugiesische Fassung.")

TEXTOS = {
    "termos": {
        "titulo": "Nutzungsbedingungen",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Was dieser Dienst ist",
             "paragrafos": ["Der Los-Generator erstellt nummerierte Lose und andere Materialien für Feste und Spendenaktionen, etwa Preislisten, Wertmarken, Etiketten, Plakate und Kalender. Außerdem gibt es eine Seite, um Zahlen zu ziehen. Er verkauft keine Lose, nimmt das Geld der Tombola nicht an und speichert keine Teilnehmerlisten. Die Ziehung hat für sich allein keinen rechtlichen Wert.",
                            "{responsavel}"]},
            {"titulo": "Wer die Tombola veranstaltet, ist dafür verantwortlich",
             "paragrafos": ["Tombolas, Verlosungen und Ziehungen unterliegen gesetzlichen Regeln (zum Beispiel Genehmigungen der Gemeinde und Vorschriften für Vereine), die je nach Fall verschieden sind. "
                            "Wer die Tombola veranstaltet, ist allein dafür verantwortlich, das Gesetz einzuhalten, zu kassieren und die Preise auszuhändigen. Dieser Dienst bietet keine Rechtsberatung."]},
            {"titulo": "Erlaubte Nutzung",
             "paragrafos": ["Der Dienst ist kostenlos und für vernünftige Nutzung gedacht. Er darf weder für betrügerische Lose noch zur Überlastung des Servers verwendet werden: Es gibt Grenzen für die "
                            "Dateigröße, die Nummern pro Auftrag ({max_numeros}) und die Aufträge pro Minute, und es läuft jeweils nur eine Erzeugung."]},
            {"titulo": "Ihre Dateien",
             "paragrafos": ["Vorlage und Ziffern dienen nur dazu, Ihre Lose zu erzeugen, und werden nach {validade} Minuten ohne Aktivität oder bei „Alles löschen“ vom Server entfernt. "
                            "Wir verwenden sie für nichts anderes. Sie bleiben Ihre: Sie müssen nur das Recht haben, zu nutzen, was Sie hochladen (Bilder, Schriften, Logos)."]},
            {"titulo": "Keine Gewähr",
             "paragrafos": ["Der Dienst wird „wie besehen“ bereitgestellt, ohne Gewähr für ständige Verfügbarkeit oder Fehlerfreiheit. Prüfen Sie die PDFs vor dem Druck immer (der Dienst überprüft "
                            "die erzeugten Nummern, die Endkontrolle liegt aber bei Ihnen). Soweit gesetzlich zulässig, haften wir nicht für Verluste im Zusammenhang mit der Nutzung."]},
            {"titulo": "Änderungen",
             "paragrafos": ["Diese Bedingungen können sich ändern; das Datum der letzten Aktualisierung ist der {atualizado}. Sollte der Dienst einmal kostenpflichtig werden, wird das vor dem Abrechnen klar gesagt."]},
            {"titulo": "Kontakt", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Datenschutzerklärung",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Zusammenfassung",
             "paragrafos": ["Es gibt keine Konten, keine Werbung und keine Tracking-Werkzeuge Dritter. Ihre Dateien werden binnen {validade} Minuten vom Server gelöscht. "
                            "Die Nutzungsstatistiken sind nur zusammengefasste Zahlen."]},
            {"titulo": "Welche Daten wir verarbeiten",
             "paragrafos": ["Die Dateien, die Sie hochladen (Vorlage und Ziffern), werden nur zum Erzeugen der Lose verarbeitet, liegen in einem temporären Ordner auf dem Server und werden nach "
                            "{validade} Minuten ohne Aktivität oder bei „Alles löschen“ gelöscht."
                            " Die Texte, die Sie für die Lose schreiben, etwa der auf der Rückseite, dienen nur zum Erstellen der PDFs und werden mit ihnen gelöscht; sie gelangen weder in Statistiken noch in Protokolle, und der Text der Rückseite ist auch nicht im Code für ein anderes Gerät enthalten."
                            " Wenn Sie auf jedes Los einen anderen Text setzen (zum Beispiel Namen von Gästen), wird die gewählte Spalte nur zum Erstellen der Vorschau und der PDF an den Server gesendet. Sie wird im Arbeitsspeicher verarbeitet und nach der Antwort nicht aufbewahrt: weder auf der Festplatte noch in Protokollen, Statistiken oder Fehlermeldungen.",
                            "Um zu wissen, wie der Dienst genutzt wird, zählen wir: wie viele Besuche, Erzeugungen und Downloads, die gewählte Sprache und das Design sowie den Bildschirmtyp. "
                            "Wir erfassen außerdem das Land des Besuchs (nur den Code, z. B. „PT“), das das Hosting-Netzwerk aus der IP-Adresse ableitet; die IP selbst speichern wir nicht. Wir erfassen nie IP-Adressen, Dateinamen, Dateiinhalte oder die vollständige Browserkennung.",
                            "Die IP-Adresse wird nur kurz im Arbeitsspeicher verwendet, um die Zahl der Aufträge pro Minute zu begrenzen, und von uns nicht gespeichert. Der Hosting-Anbieter "
                            "(Render, in Frankfurt, Europäische Union) kann IP-Adressen in seinen technischen Protokollen erfassen.",
                            "Bei Namensschildern, Urkunden und Tischkärtchen werden die Namensliste und die Texte nur zum Erstellen der PDF an den Server gesendet und nicht gespeichert. Gezählt werden nur die gewählte Vorlage und ungefähr die Anzahl der Namen (in Stufen)."]},
            {"titulo": "In Ihrem Browser",
             "paragrafos": ["Wir speichern in Ihrem Browser (lokaler Speicher) Ihre Einstellungen: Sprache, Design, hellen oder dunklen Modus und die letzten Formularwerte. "
                            "Damit Sie die Arbeit von Jahr zu Jahr nicht wiederholen, kann auch die Ziffern-Datei in Ihrem Browser bleiben (nie auf unserem Server); „Alles löschen“ entfernt sie. "
                            "Wir verwenden keine Werbe- oder Tracking-Cookies.",
                            "Ziehungen, die Sie auf der Ziehungsseite machen (Datum, Titel, gezogene Nummern und Link), stehen in einer Liste in Ihrem Browser, nur auf diesem Gerät und ohne Namen von Käufern; Sie können jede einzeln oder alle auf der Seite löschen.",
                            "Die Videos im Blog sind auf YouTube, einem Dienst von Google. Der Player öffnet sich erst, wenn Sie auf das Video klicken; ab diesem Moment erhält YouTube Ihre IP-Adresse und wendet seine eigenen Datenschutzregeln an."]},
            {"titulo": '„Meine Speicherstände“',
             "paragrafos": ['Die Schaltfläche „Für nächstes Mal speichern“ speichert Vorlage, Ziffern und Optionen unter dem gewählten Namen nur in Ihrem eigenen Browser; sie erreichen nie unseren Server, und Sie können sie jederzeit im selben Fenster löschen.',
                            'Fordern Sie einen Code an, um denselben Speicherstand auf einem anderen Gerät zu nutzen, bleiben nur die Optionen und der von Ihnen vergebene Name (nie Dateien) 90 Tage lang auf dem Server; danach funktioniert der Code von selbst nicht mehr.']},
            {"titulo": "Rechtsgrundlage und Speicherdauer",
             "paragrafos": ["Wir verarbeiten diese Daten aufgrund unseres berechtigten Interesses, den Dienst zu erbringen und sicher zu halten (DSGVO, Art. 6 Abs. 1 Buchst. f). Dateien bestehen Minuten; "
                            "die zusammengefassten Zahlen identifizieren niemanden."]},
            {"titulo": "Nummerntafel",
             "paragrafos": ["Auf der Seite „Nummerntafel“ werden die vergebenen Nummern, die Namen, die Sie eintragen, und der Name der Tombola nur in Ihrem Browser gespeichert (lokaler Speicher), bis Sie auf „Alles löschen“ klicken oder die Daten dieser Website löschen; manche Browser löschen sie nach einiger Zeit ohne Besuch von selbst. Wir senden sie nicht an unseren Server, und sie fließen nicht in die Statistik ein.",
                            "Die Namen verlassen die Seite nur, wenn Sie sie mitnehmen: in der Datei oder Liste, die Sie speichern, oder im Bild, wenn Sie sie anzeigen lassen. In die Ziehung gehen nur Nummern. Es sind Daten anderer Personen: Wer die Tombola veranstaltet, muss dafür sorgen, dass sie nur so lange wie nötig aufbewahrt und nur den richtigen Personen gezeigt werden."]},
            {"titulo": "Bingokarten",
             "paragrafos": ["Auf der Seite „Bingokarten“ werden die Wörter und der Name des Festes nur zum Erstellen der PDF an den Server gesendet und dort nicht gespeichert. In die Zählungen gehen nur die Bingo-Art und die ungefähre Anzahl der Karten (ein Bereich) ein. Ihre Auswahl, die Wörter und das bereits Gezogene bleiben in Ihrem Browser (lokaler Speicher), damit das Spiel nicht verloren geht, bis Sie „Neu beginnen“ drücken oder die Daten dieser Website löschen."]},
            {"titulo": "Listen fürs Fest",
             "paragrafos": ["Bei den Festlisten (Anwesenheit, Aufgaben und wer was bringt) werden Ihre Eingaben nur zum Erstellen der PDF an den Server gesendet und nicht gespeichert. In die Zählungen gehen nur die gewählte Liste und ob sie leer war ein."]},
            {"titulo": "Tischplan",
             "paragrafos": ["Auf der Seite „Tischplan“ werden die eingefügten Namen, der Name des Essens und die Tische nur in Ihrem Browser gespeichert (lokaler Speicher), bis Sie „Alles löschen“ wählen oder die Daten dieser Website löschen. Wir senden sie nicht an unseren Server, und sie fließen nicht in die Statistik ein. Die Namen verlassen den Browser nur, wenn Sie sie drucken. Es sind Daten anderer Personen: Bewahren Sie sie nur so lange wie nötig auf."]},
            {"titulo": "Ihre Rechte",
             "paragrafos": ["Sie haben das Recht auf Auskunft, Berichtigung, Löschung und Widerspruch sowie auf Beschwerde bei Ihrer Datenschutzbehörde (in Portugal die CNPD, cnpd.pt). "
                            "Da wir keine Daten speichern, die Sie identifizieren, gibt es praktisch wenig einzusehen oder zu löschen; bei Fragen sprechen Sie uns an."]},
            {"titulo": "Wer verantwortlich ist", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Aktualisierung", "paragrafos": ["Zuletzt aktualisiert: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Kontakt",
        "aviso": "",
        "seccoes": [
            {"titulo": "Schreiben Sie uns",
             "paragrafos": ["{contacto_pagina}",
                            "Wenn Sie einen Fehler finden, sagen Sie uns, was Sie getan und was Sie erwartet haben; senden Sie Ihre Vorlage nicht, wenn sie personenbezogene Daten enthält."]},
        ],
    },
}
