# Changelog (deutsche Zusammenfassung)

Übersetzte Zusammenfassung von `../CHANGELOG.md`: gleiche Versionen, Abschnitte und Punkte, kürzer. Der vollständige Text ist auf Portugiesisch.

## 4.0.0 — 2026-12-19

- Jetzt können Sie [die Ziehung durchführen](/sorteio), das Ergebnis teilen und die Gewinnerkarte herunterladen.
- Jetzt können Sie [das Festplakat gestalten](/cartaz), in A4, A3 oder A2.
- Jetzt können Sie [einen Aktivitätenkalender planen](/calendario-de-atividades), fertig zum Drucken.
- Jetzt können Sie [Vorlage und Einstellungen unter einem Namen speichern](/criar), unter „Meine Speicherstände“.
- Jetzt können Sie [das Losdesign in einer Galerie auswählen](/criar), ohne Canva zu öffnen.

### Neu
- **[Praxisbeispiel-Leitfaden](/exemplo-de-rifa-resolvido)**: neue Seite mit einem vollständigen, erfundenen Fall von Anfang bis Ende — die Weihnachtstombola einer Schule, mit Ziel, Preis, Auflage, Serie pro Klasse, drei Wochen Verkauf und der Ziehung, alles mit konkreten Zahlen.
- **[Leitfaden «Tombola oder andere Methode»](/rifa-ou-outra-forma-de-angariar-fundos)**: neue Seite, die eine Tombola mit Kuchenverkauf, Crowdfunding und Zusatzbeitrag vergleicht — Aufwand, Ertrag und Rechenschaft jeder Methode.
- **Werbelink auf der QR-Prüfseite**: Die Seite, die den Code eines Loses bestätigt, zeigt jetzt auch einen Link zur Website, der zum kostenlosen Erstellen einer eigenen Tombola einlädt.
- **Optionale Signatur auf dem Los**: neues Kästchen (standardmäßig deaktiviert), das die Adresse der Website in einer kleinen Zeile am unteren Rand jedes Loses anzeigt, damit auch wer das Los fotografiert oder aufbewahrt den Generator findet.
- **Neue Startseite**: `/` erklärt jetzt den Dienst; der Generator zieht nach `/criar` um, mit Weiterleitungen von alten Links.
- **Neu geordnetes oberes Menü** nach Kategorien (Erstellen, Lernen, Werkzeuge), jetzt über die gesamte Kopfzeilenbreite.
- **Cookie-Hinweis**: Sprache, Thema und Kontrast werden nun per Cookie gespeichert, mit einem dezenten Hinweis beim ersten Mal.
- **Aktivitätskalender**: neues Werkzeug, um mehrere Wochentage zu planen, jeder mit eigener Konfiguration.
- **Nummerierte Etiketten mit eigener Vorlage**: Größe und Format wählbar, automatische Nummerierung.
- **Blog**: Seite unter `/blog`, in 23 Sprachen, mit einem langen Artikel zu jedem der neun Videos des Kanals. Das Video wird erst mit YouTube verbunden, nachdem Sie darauf geklickt haben.
- **Festplakat**: neuer Generator in A4/A3/A2 mit dem Programm des Festes, eigenem Hintergrundbild und einem QR-Code (zum Beispiel für die Preisliste).
- **Die gezogene Zahl vorlesen lassen**: Schaltfläche auf der Verlosungsseite.
- **Gewinnerkarte**: PDF mit dem Preis, der gezogenen Zahl und dem Prüf-QR-Code.
- **Bestellzettel für die Druckerei**: einseitiges PDF mit den Angaben zum Los.
- **Fertige WhatsApp-Nachricht** an den Käufer, mit der Losnummer und der Uhrzeit der Verlosung.
- **Bargeldabgleich beim Verkauf** im Rentabilitätsrechner.
- **Verlosung mit mehreren Preisen**, jeder mit eigenem, überprüfbarem öffentlichem Code.
- **API: Self-Service-Beitritt** zu Schlüsseln mit kleinem Kontingent, ohne den Betreiber zu kontaktieren.
- **API: Callback am Ende des Stapels**, statt nur periodischer Abfragen.
- **API: Anfragefenster, Idempotenzschlüssel, kostenlose Validierung, Gutscheine und Etiketten pro Stapel**.
- **API-Vorstellungsseite** (`/api-publica`, im Footer verlinkt), die erklärt, wofür sie ist, und auf die Swagger-Dokumentation verweist, wo bereits ein Schlüssel angefragt werden kann.
- **Meine Speicherstände**: Eine neue Schaltfläche speichert Vorlage, Ziffern und alle Optionen unter einem Namen zur späteren Wiederverwendung — alles bleibt im Browser. Nur wenn Sie einen 90 Tage gültigen Code anfordern, um die Optionen (nicht die Dateien) auf ein anderes Gerät zu übertragen, speichert der Server diese Optionen und den Namen.
- **API-Schlüssel ohne Warten auf andere:** Wer einen Schlüssel beantragt, erhält einen Code und holt ihn nach der Freigabe selbst ab, nur einmal. Ohne Konto und E-Mail.
- **Anleitungen mit Autor und Datum:** Jede Anleitung nennt, wer sie geschrieben hat und wann sie aktualisiert wurde.
- **Betreiber-Panel:** erzeugte Tombolas nach Größe, Bots getrennt gezählt und eine Warnung bei fehlgeschlagenen Erzeugungen, auch wenn die Datenbank ausgefallen ist.
- **Ziehungsergebnis teilen:** Ein Knopf verschickt die Nummern und den Link, damit jeder sie nachprüfen kann.
- **Blatt für die Gemeindeverwaltung:** Der Leitfaden zur Ziehung beschreibt das Verfahren auf einem Blatt, zum Ausdrucken und Beilegen zum Genehmigungsantrag.
- **Wie viele Lose auf ein A4-Blatt passen:** Der Leitfaden zur Losanzahl enthält eine Tabelle mit mehreren Größen.
- **Canva und Word:** Die häufigen Fragen erklären, wie man mit diesen Programmen gestaltete Lose nummeriert.
- **Editor auf dem Handy:** Eine Liste wählt jedes Element des Loses aus, ohne es mit dem Finger auf der Zeichnung treffen zu müssen.
- **Kleinere Lose:** Wählen Sie in der Galerie 5, 8 oder 10 Lose pro A4-Blatt und sehen Sie sofort, wie viele Blätter Sie brauchen.
- **Preis und Genehmigung auf dem Los:** zwei optionale Felder bei den Galerie-Designs. Die Genehmigungsnummer wird klein gedruckt.
- **Wie viel zusammenkommt:** Geben Sie den Preis pro Los ein und sehen Sie die Summe, wenn Sie alle verkaufen.
- **Mit einem Design beginnen:** Tippen Sie auf der Startseite auf ein Design, um den Generator mit diesem Design zu öffnen.
- **Kennung der Tombola im QR-Code:** unterscheidet Ihre Tombola von anderen mit demselben Namen. Bewahren Sie sie auf, um dieselbe Tombola nachzudrucken.
- **Kommentar zitieren:** Beim Kommentieren können Sie uns erlauben, ihn zu zitieren. Das ist freiwillig und standardmäßig ausgeschaltet.
- **Losvorlagen zum Ausdrucken:** eine neue Seite mit den 25 Designs nach Anlass; jedes öffnet den Generator mit dem Design bereits ausgewählt.
- **Losblatt mit 100 Feldern:** ein A4-Blatt mit 100 Kästchen, von 00 bis 99 oder von 1 bis 100, um von Hand den Namen der Person einzutragen, die jede Nummer nimmt. Am Ende führt es zur Ziehung.
- **Leitfaden für Druckereien:** eine Seite für alle, die Verlosungen für ihre Kunden drucken, von der Bestellung bis zur Lieferung, verlinkt von der Startseite, der API und dem Bestellblatt.
- **Nach Stapel nummerieren:** Schneiden Sie die Bögen einer PDF zusammen, und jeder Stapel Lose liegt gleich in der richtigen Reihenfolge. Zu wählen unter „Reihenfolge der Nummern“.
- **Ausgabeliste für die Losblöcke:** Geben Sie an, wie viele Lose ein Block hat, und laden Sie ein PDF mit einer Zeile pro Block und Platz für Verkäufer, Datum, verkauft, zurück und Kürzel herunter.
- **Nur unter den verkauften Losen ziehen:** Öffnen Sie in der [Ziehung](/sorteio) die Losliste oder fügen Sie die Nummern ein, und nur diese nehmen teil. Die Namen verlassen Ihr Gerät nicht, und wer den Link bekommt, kann prüfen, welche Liste verwendet wurde.
- **Ziehung im Vollbild:** zum Projizieren auf dem Fest. Bei der [Ziehung](/sorteio) erscheinen Titel, kurzer Countdown und die Gewinnernummer riesig, ein Preis nach dem anderen.
- **In Zweierschritten nummerieren und Suffix:** Zählen Sie in Schritten von 2, 5 oder einer anderen Zahl und fügen Sie nach den Ziffern einen Text hinzu (0001-A). Zu finden unter „Schrittweite“ und „Suffix“.
- **[Namensschilder, Urkunden und Tischkärtchen](/crachas-e-certificados):** Namensliste einfügen und eine einzige A4-PDF laden; lange Namen werden kleiner und die Liste wird nicht gespeichert.
- **Tafel der freien und vergebenen Nummern:** Auf der [Tafel](/quadro-de-numeros) markieren Sie vergebene Nummern, teilen ein Bild nur mit Nummern und ziehen am Ende unter den vergebenen. Die Namen bleiben auf Ihrem Gerät.
- **Text auf der Rückseite des Loses:** Schreiben Sie Regeln, Gewinnabholung oder Kontaktdaten in „Text auf der Rückseite“, und die PDF enthält nach jedem Blatt die Rückseite, fertig für den beidseitigen Druck.
- **Bild der Ziehung:** Erstellen Sie bei der [Ziehung](/sorteio) ein quadratisches oder hochformatiges Bild des Ergebnisses für soziale Netzwerke. Ihre Ziehungen stehen in einer Liste nur auf diesem Gerät.
- **Losbestätigung als Bild:** Erstellen Sie in der Nachricht für den Käufer ein Bild mit dem Namen der Tombola, der Nummer und dem Verlosungstermin zum Teilen oder Herunterladen. Ohne Käufernamen und Preis, mit dem Hinweis, dass es das Los aus Papier nicht ersetzt.
- **Namen ziehen:** Fügen Sie bei der [Ziehung](/sorteio) eine Namensliste ein und drehen Sie das Glücksrad; bei langen Listen laufen die Namen durch. Gezogene Namen lassen sich herausnehmen, und ohne Ihren Wunsch verlassen die Namen Ihr Gerät nicht.
- **[Bingokarten und Ziehung](/cartoes-de-bingo):** Karten mit 75 oder 90 Zahlen oder mit Wörtern, alle verschieden und in einer PDF. Am Festtag im Vollbild mit Ansage ziehen und die Gewinnkarte prüfen. Ohne Geldbeträge.
- **Vorgestanzte Bögen:** Format nach Maßen wählen, Testseite drucken und den Versatz des Druckers ausgleichen: Jedes Los liegt auf seiner Karte.
- **Die Ziehung auf Ihrer Website:** Bei der [Ziehung](/sorteio) liefert „Auf meiner Website zeigen“ den HTML-Code, um das Ergebnis oder eine leere Ziehung auf der Seite Ihres Vereins zu zeigen. Ohne Cookies und ohne etwas zu speichern.
- **Strichcode auf dem Los:** die Nummer als Code 128, die ein Scanner für Sie eintippt, auf den Galerie-Vorlagen und den nummerierten Etiketten. Er ersetzt nicht den QR-Code zur Echtheitsprüfung.
- **Nummerierte Armbänder:** Die nummerierten Etiketten gibt es jetzt in der Größe „Papierarmband“ (19 × 256 mm, 10 pro A4-Blatt), mit freiem Klebeende und gut sichtbarer Nummer.
- **[Listen fürs Fest](/folhas-de-organizacao):** Listen für Anwesenheit, Aufgaben und „Wer bringt was“ am Bildschirm ausfüllen oder leer als A4-PDF drucken.
- **Tischplan:** Im [Tischplan](/mapa-de-mesas) Namen einfügen, auf Tische verteilen und Plan und Liste drucken. Er warnt, wenn Plätze fehlen, und die Namen bleiben auf Ihrem Gerät.
- **Teams, Paare und Wichteln:** Bei der [Ziehung](/sorteio) Namen einfügen und Teams oder Paare bilden oder wichteln, mit Regeln, wer wen nicht ziehen darf. Jede Person bekommt ihren Link, und die Namen gehen nicht an unseren Server.
- **Einladung fürs Handy und Kalender:** Beim [Festplakat](/cartaz) laden Sie ein quadratisches oder hochformatiges Bild und eine Datei für den Google-, Apple- oder Outlook-Kalender herunter.
- **Ein Name auf jedem Los:** Öffnen Sie eine Tabelle als CSV und wählen Sie Spalte und Position: Jede Zeile ergibt ein Los. Lange Namen werden kleiner, überzählige oder fehlende Zeilen werden gemeldet, und die Liste wird nicht gespeichert.
- Bei der Ziehung lässt sich jetzt genau die angekündigte drand-Uhrzeit oder -Runde abrufen, und das Ergebnis zeigt Runde und Zeit.

### Verbessert
- **Tutorial und Hilfe vereinheitlicht** zu einem einzigen Bereich.
- **Admin-Panel**: Tabelle der täglichen Einträge jetzt paginiert.
- **Berichts-E-Mails vereinheitlicht**; mehr Länder und Bots erscheinen namentlich in den Statistiken.
- **Schätzung der Papierbögen** in der Zusammenfassung, vor dem Erzeugen.
- **Lizenzhinweis** im ersten Schritt des Generators.
- **API: Anfragelimit-Header** in allen Antworten.
- **Hinweis vor Sitzungsablauf**: im Schritt „Erstellen“ warnt ein dezenter Hinweis, wenn nur noch wenige Minuten bis zum Ablauf wegen Inaktivität bleiben, mit einer Schaltfläche, um fortzufahren, ohne die Arbeit zu verlieren.
- **Umfangreichere Startseite**: Ablauf in drei Schritten, Anwendungsfälle mit Links zu den Leitfäden und eine Kurzfassung der FAQ.
- **Startseite mit Bildern**: der nummerierte Bogen, ein Ausschnitt jedes Schritts und Entwürfe aus der Galerie, in der gewählten Sprache. Die Texte sind kürzer.
- **Kein Microsoft Clarity mehr**: Die Website nutzt dieses Besuchsanalyse-Tool, das Drittanbieter-Cookies setzte, nicht mehr.
- **Öffentlicher Ziehungscode**: Anleitungen, Hilfe und FAQ empfehlen jetzt die öffentliche Zufälligkeit von drand statt der Lotterie.
- **Seiten erscheinen schneller:** Die Kopfzeile ist in unter einer Sekunde sichtbar, auch bei langsamem Netz, und die Seiten springen beim Laden nicht mehr.
- **Installierte App:** öffnet direkt den Generator in der gewählten Sprache und funktioniert schon nach dem ersten Besuch offline.
- **Menü „Erstellen“ auf Laptops sichtbar:** In der Kopfzeile wird die Sprache zu einem Globus mit Kürzel.
- **Rechner:** Ergebnisse werden hervorgehoben, Werte wie „1.500“ oder „2 €“ werden verstanden, und bei Unverständlichem gibt es einen Hinweis.
- **Plakat:** A3 und A2 haben denselben Aufbau wie A4, mit großer Schrift, und ein langer Titel umbricht auf zwei Zeilen.
- **Hinweis vor Nutzung des Beispiels:** Galerie und Plakat fragen nach, bevor es mit den Beispieltexten weitergeht, wenn noch nichts eingegeben wurde.
- **Öffentliche API:** Das Tageskontingent kommt zurück, wenn ein Stapel scheitert, und in der Dokumentation lassen sich Dateien hochladen; die Fehler werden erklärt.
- **Anleitungen für Schulen und Vereine:** Sie nennen die Grenze von 30.000 Nummern, und die für Schulen beginnt mit einer Übersicht der Schritte.
- **Leichter verständliche Ziehung:** Der „Startwert“ heißt jetzt „öffentlicher Ziehungscode“, und ihn bei drand zu holen ist der erste Schritt.
- **Rückfrage vor dem Löschen:** „Neu beginnen“ und „Alles zurücksetzen“ fragen nach, wenn Arbeit verloren gehen könnte.
- **Herunterladen:** Die Knöpfe zeigen, dass die Datei vorbereitet wird, und laden sie nicht doppelt herunter.
- **Teilen:** Der Knopf in der Kopfzeile verschickt die Seite, auf der Sie sind, und die Links öffnen sich in Ihrer Sprache.
- **Leitfäden mit den Werkzeugen verknüpft:** Die Schritte führen zur Ziehung, zum Editor, zum Rechner und zu den anderen Seiten.
- **Genehmigung in Portugal:** Die häufigen Fragen sagen, dass sie bei der Gemeindeverwaltung (câmara municipal) beantragt wird, mit Link zur Rechtsvorschrift.
- **Fehler direkt beim Feld:** Unter „Erstellen“ erscheint die Erklärung unter dem, was zu korrigieren ist, und „PDFs erzeugen“ ohne Namen führt direkt zum Feld.
- **Ergebnis im Blick:** Der Fortschritt und die fertigen Dateien stehen direkt unter „PDFs erzeugen“, und der Bildschirm bringt Sie dorthin.
- **In der richtigen Größe drucken:** Beim Herunterladen erinnern wir Sie daran, „Tatsächliche Größe“ oder 100 % zu wählen.
- **Bestellzettel für die Druckerei:** Er sagt, dass die Nummerierung schon im PDF ist, und hat Platz für die Perforation und die Blöcke.
- **Datenschutzerklärung:** Sie sagt, wie lange was gespeichert wird, was in den Sicherungskopien bleibt und wann die Ziehung einen externen Dienst anspricht.
- **Fehler in Ihrem Browser:** Die Website erfährt nur durch drei Codes, dass eine Seite fehlgeschlagen ist, ohne etwas, das Sie identifiziert.
- **Die Ziehung erklärt:** Die Seite sagt, wie man zieht, warum sich das Ergebnis nachprüfen lässt und wie man unverkaufte Lose auslässt.
- **Verbundene Werkzeuge:** Von Preisliste, Plakat, Kalender und Rechner gelangt man zum Generator, und der Rechner nimmt die Anzahl der Lose mit.
- **Browserleiste:** Auf dem Handy übernimmt sie die Farbe des gewählten Designs.
- **„Modelo“ statt „template“:** in der portugiesischen Fassung heißt die Canva-Datei jetzt auf allen Seiten gleich.
- **Fehlermeldungen:** sie sagen, was als Nächstes zu tun ist, mit den Namen der Canva-Schaltflächen in Ihrer Sprache.
- **Startseite, „Über“ und häufige Fragen:** alle nennen 23 Sprachen und erklären besser, was mit Ihrer Vorlage geschieht.
- **Kontrollblatt für den Verkauf:** der Name der Tombola und die Überschriften sind auf Russisch, Griechisch, Polnisch, Tschechisch, Chinesisch, Japanisch und Koreanisch lesbar.
- **Rechner:** oberhalb der Höchstzahl an Nummern pro Auftrag sagt er, auf wie viele Aufträge aufzuteilen ist, und bereitet den ersten vor.
- **Suchergebnisse:** die Seitenbeschreibungen sind in mehreren Sprachen vollständiger.
- **Logo und QR an der richtigen Stelle:** mit der Position „Automatisch“ liegen sie in einem freien Bereich des Loses. Verdecken sie eine Nummer, warnt die Vorschau.
- **Preise, wie man sie schreibt:** Der Lospreis und der Rechner erkennen mehr Währungen, etwa „kr. 5“ oder „50.000đ“. Ein falsch geschriebener Preis wird abgelehnt statt geraten.
- **Gutscheine nach Größe:** Bei einer Preisliste mit zwei Größen wird für jede ein Gutschein ausgegeben, mit dem jeweiligen Preis.
- **Ziehung und Genehmigung:** Anleitung und FAQ erklären drand und weisen darauf hin, dass in Portugal die Methode vor dem Verkauf mit der Gemeinde (câmara municipal) abzustimmen ist.
- **Gewinnerkarte:** Sie akzeptiert die Kennung der Verlosung, und die Bildunterschriften sind in allen Sprachen gut lesbar.
- **Besitzerbereich:** Die Ziele, die gerade eingetragen werden, gehen nicht mehr verloren, und ein kurzer Datenbankausfall hinterlässt keine Lücken mehr in der Statistik.
- **Lose einfacher erstellen:** Sichtbar ist das Wesentliche; der Rest steckt unter „Weitere Optionen“ und „Listen und Teilen“ und öffnet sich bei Bedarf selbst. Erledigte Schritte bekommen ein Häkchen, es wird angezeigt, was zum Erzeugen fehlt, und nach dem Herunterladen werden Kontrollblatt und Ziehung vorgeschlagen.
- **Weniger Unruhe oben:** Kommentare und Fehlermeldung sind im Menü, und die Fußzeile verlinkt die Lizenzen.
- Die Startseite zeigt in vier Karten, was man tun kann, die Vorteile getrennt und eine Beschreibung zu jedem Werkzeug.
- Titel und Beschreibungen in Suchmaschinen stellen jetzt den Losgenerator in den Vordergrund und weniger Canva.

### Behoben
- **Lose der Galerie in der gewählten Sprache**: „Nr.“, „Name:“, „Tel.:“ und der Beispieltext erschienen immer auf Portugiesisch. Die Buchstaben „Đ“, „Ď“ und „ď“ werden nicht mehr als Kästchen gedruckt. Auch die Miniaturbilder der Designauswahl folgen der Sprache.
- **Eine sicherere Website**: neue Grenzen für riesige Dateien und Bilder, fehlerhafte PDFs und zu viele Anfragen. IP-Adressen erscheinen nicht mehr in den Serverprotokollen, und die QR-Seite weist darauf hin, dass ein kopiertes Los denselben Code zeigt.
- **Zwei Tombolas gleichzeitig:** Jeder Tab hat seinen eigenen Auftrag, und die Designs vermischen sich nicht mehr.
- **Seite neu laden:** Präfix, auszulassende Nummern, Name und alle anderen Optionen bleiben erhalten.
- **Netzausfall unterwegs:** Die Erzeugung meldet sich und läuft selbst weiter, und ein Ausfall leert weder die Seite noch löscht er Eingaben.
- **Meldungen ohne Netz:** Die Werkzeuge sagen, was fehlschlug, und die Vorschauen kehren mit der Verbindung zurück.
- **Hinweis auf abgelaufene Sitzung:** nur noch für die, die Dateien verloren haben, und nie auf Seiten, die nichts erzeugen.
- **Lose der Galerie:** Ein langer Titel liegt nicht mehr unter der Nummer, und alle Preise haben dieselbe Schrift, lesbar auch bei 10.
- **Besser lesbares Plakat:** Vereinsname und freie Zeilen sind in allen Designs gut lesbar, und ohne Titel wird gesagt, was fehlt.
- **Aktivitätenkalender:** Jeder Tag belegt eine ausgerichtete Zeile, und die Auswahl nutzt die Themenfarbe.
- **Große Schrift und Handy:** Tippen in ein Feld am iPhone vergrößert die Seite nicht mehr, und bei doppelter Schrift muss man nicht mehr seitwärts wischen.
- **Bedienung per Tastatur:** Der Fokusrahmen ist in der Kopfzeile in allen Designs gut sichtbar, und sie bricht nicht mehr auf zwei Zeilen um.
- **Sicherung:** enthält die Codes von „Meine Speicherstände“ und die per Link geteilten Designs.
- **Ziehungslink:** Er führt immer zu dem Ergebnis, das auf dem Bildschirm stand, auch wenn danach die Felder geändert werden.
- **Dateien der Sitzung:** Sie verschwinden nicht mehr nach 30 Minuten, solange die Seite genutzt wird.
- **Vorlagenwechsel bei ausgelastetem Server:** Entweder wird alles ausgetauscht oder alles bleibt wie zuvor; beide vermischen sich nicht mehr.
- **„Meine Speicherstände“:** speichert immer, was auf dem Bildschirm steht, und stellt alle Einstellungen wieder her, auch QR-Code, Signatur und Schnittmarken.
- **Preisliste:** warnt direkt am Feld, wenn ein Preis ungültig ist, und ein Wechsel des Anlasses löscht Artikel mit Preis oder Foto nicht mehr.
- **Geteilte Preisliste oder geteiltes Design:** Das Öffnen des Links löscht nicht mehr, was Sie gerade vorbereitet haben; Sie können zu Ihrem zurückkehren.
- **Gewinnerkarte:** Lange Preise und Nummern werden nicht mehr abgeschnitten.
- **Screenreader und Tastatur:** Die gezogenen Nummern werden angesagt, und das Foto eines Preislisten-Artikels lässt sich ohne Maus hinzufügen.
- **Editor in anderen Sprachen:** Die Anfangsvorlage erscheint in der Sprache der Website.
- **Praxisbeispiel:** Der Leitfaden sagt, dass der Fall erfunden ist, und die Rechnung stimmt.
- **Hilfeseiten:** Das Änderungsprotokoll klappt ältere Versionen ein, „Kontakt“ nennt immer einen funktionierenden Weg, und „Seite nicht gefunden“ führt zur Startseite und zu den Leitfäden.
- **Nummer zwischen anderen Wörtern:** Steht die Beispielnummer im selben Textfeld wie andere Wörter, bleiben diese an ihrem Platz, und die Nummer wird nicht mehr darübergedruckt.
- **Ziffern bei einem fertigen Design:** Wer die Galerie nutzt, sieht sie nicht mehr als Pflichtfeld.
- **Texte mit „0001“:** Die Galerie erklärt, was zu ändern ist, wenn sich ein Text mit der Losnummer verwechseln lässt.
- **Bestellzettel für die Druckerei:** Er sagt bei farbigen Losen nicht mehr „nur Schwarz“ und ist auf Russisch, Griechisch, Chinesisch, Japanisch und Koreanisch lesbar.
- **Sicherungskopien:** Auch über den Jahreswechsel werden sie nach 8 Wochen ersetzt.
- **Tutorial:** Alle Themen bleiben auf der Seite, daher findet sie die Suche des Browsers.
- **Videos:** Die vor dem Abspielen weiß erschienen, haben jetzt ein Titelbild.
- **Einzahl und Mehrzahl:** bei nur einem Los steht jetzt „1 Nummer“ und „1 Seite“, und die Dateigröße verwendet das Komma oder den Punkt Ihrer Sprache.
- **Geldbeträge im Rechner:** in Portugal schreibt man „1500,00 €“, und beim Gewinn steht der Prozentsatz, mit dem gerechnet wurde.
- **Aktivitätenkalender:** er beginnt mit dem heutigen Tag an Ihrem Ort, und „Tag hinzufügen“ wiederholt keine Tage mehr.
- **Titel des Plakats:** er ist mit jeder gewählten Farbe lesbar.
- **Links und Codes:** wenn Speichern oder Öffnen nicht möglich ist, sagt die Meldung genau das, und ein Link, der zu keinem Entwurf gehört, löst im Editor keinen unerwarteten Fehler mehr aus.
- **Ohne JavaScript:** der Hinweis erscheint in der Sprache der Seite, und die Links zu Nutzungsbedingungen, Datenschutz und Änderungsprotokoll sind ebenfalls da.
- **Datenschutzerklärung:** sie sagt, dass auch der Name eines Speicherstands auf dem Server bleibt, wenn Sie einen Code anfordern.
- **Genehmigung in Brasilien:** In brasilianischem Portugiesisch verweisen die Leitfäden, die FAQ und der Hinweis des Generators auf das Ministério da Fazenda, nicht auf die Stadtverwaltung.
- **Sitzung abgelaufen:** Die Seite warnt und entfernt den Download, der nicht mehr funktionierte.
- **Vorschau:** Der Titel zeigt die Nummern auf dem Bogen, auch bei Sprüngen und Serien, und wenn der Server ausgelastet ist, versucht es die Seite selbst erneut.
- **Viele Lose pro Bogen:** Bei mehr als 24 fragt „PDFs erzeugen“ immer nach einer Bestätigung.
- **Gedrehte oder beschnittene Vorlagen:** Die Nummern erscheinen gerade, oder die Seite sagt, warum die PDF nicht passt.
- **Ähnliche Serien:** „a-“ und „A-“ löschen einander nicht mehr die Dateien, und ein Präfix mit Schrägstrich funktioniert jetzt.
- **Name der Verlosung im QR:** Buchstaben mit Akzent bleiben erhalten, ohne Akzent, statt zu verschwinden.
- **Ungültige Werte:** Einige führten zu einem unerwarteten Fehler; jetzt sagt die Meldung, was zu korrigieren ist.
- **Verlosungseditor:** Die Umrandung folgt gedrehten Texten, und „Duplizieren“ hält das Bildlimit ein.
- **Beispielplakat:** Es übernimmt Format, Farben, Logo und Hintergrund, die Sie gewählt haben.
- **Preisliste ohne Verluste:** Was Sie schreiben, während ein Foto vorbereitet wird, bleibt erhalten, und Titel und Kombis folgen der Sprache.
- **Verlosung mit mehreren Preisen:** Der drand-Code geht an den richtigen Preis, und ein leeres Feld zählt nicht mehr als null.
- **Ein einziges Los:** Im Betrag zum Sammeln steht „1 Los“, und die Hinweise enthalten keine Wörter mehr mit „(s)“.
- **Windows-App (nächste Version):** Ein Wechsel von Design oder Sprache schließt die Preisliste, das Plakat, den Kalender oder den Editor nicht mehr, und beim Beenden mit ungespeicherten Änderungen wird zuerst nachgefragt. Gespeicherte Dateien öffnen sich wie zuvor.
- **Datenschutzerklärung:** Sie erklärt, was passiert, wenn Sie im Blog ein YouTube-Video ansehen.
- **Serien bei fertigen Designs:** Das Präfix („A-“) passt in das Nummernfeld und auf den Abschnitt, ohne das „Nr.“ zu verdecken.
- **Sitzungshinweis:** „läuft bald ab“ erscheint nicht mehr, während Sie im Generator schreiben.
- **Bilder im Plakat und im Editor:** Die Meldung zu einem abgelehnten Bild nennt die richtige Grenze, und der Editor überschreitet nie 5 Bilder.
- **Preisliste in der Windows-App (nächste Version):** Eine Datei öffnen oder einen anderen Anlass wählen löscht Ihre Arbeit nicht mehr ohne Nachfrage.
- **Texte:** Korrigiert wurden das brasilianische Portugiesisch, die Abholetiketten auf Russisch, Polnisch und Ukrainisch und die Aussage der Anleitung zum Beschnitt.
- **Barrierefreiheit und Aussehen:** besserer Kontrast in einigen Themen, auf dem Handy leichter antippbare Optionen, bessere Unterstützung für Screenreader und Tastatur, und die Seite verschiebt sich nicht mehr seitlich bei langen Namen in den Kommentaren oder in Safari.
- **Generator und QR:** Fehlermeldungen nennen die richtige Grenze, eine Warnung erscheint, wenn dem Namen der Tombola auf der QR-Seite Buchstaben fehlen, ein veränderter Code wirkt nicht mehr bestätigt, die Galerie sagt, wie viele PDFs entstehen, und die Vorschau wird beim erneuten Laden einer Vorlage neu erstellt.
- **Heruntergeladene Dateien:** Der Name ist in der Sprache der Website.
- **Preisliste, Kalender und Editor:** Bei zwei Größen überlappt nichts mehr, Uhrzeiten und Beschriftungen sind besser lesbar, auf Hindi öffnen sich die Seiten ohne Fehler, eine neue Aktivität beginnt an einem Tag, der zählt, jeder Tab behält seine Preisliste, der alte Link verschwindet nach Änderungen und im Editor lassen sich Breite, Höhe und Schriftgröße eintippen.
- **Texte:** Schaltflächennamen auf Ukrainisch, Deutsch und Schwedisch korrigiert, brasilianisches Portugiesisch ohne Reste aus Portugal, chinesische Nachrichten ohne „Lotterie“, „1 Artikel“ im Singular und Anleitungen mit Präfixen, die der Generator annimmt.
- Windows-App: Im Editor wird ein unmögliches Maß sofort korrigiert, statt den Entwurf einzufrieren; im Kalender beginnt eine neue Aktivität am ersten zählenden Tag, und die Beschriftung „Zählt nicht“ ist vollständig lesbar.
- Auf Niederländisch, Italienisch, Rumänisch und Katalanisch wird man jetzt überall gleich angesprochen: in der Oberfläche, den Anleitungen und den Hilfeseiten.

## 3.104.0 — 2026-12-04

### Neu
- **Fehler-Glossar im Admin-Panel** (Reiter „Erros“): Jede Signatur im Fehlerbuch erhält nun eine Erklärung in einfacher Sprache, was sie normalerweise bedeutet und ob der Betreiber sie ignorieren kann oder den Code prüfen muss, neben Typ, Route, Klasse und Stelle, die schon angezeigt wurden. Keine neuen Daten: es wird nur interpretiert, was das Panel schon hatte.

## 3.103.0 — 2026-12-03

### Verbessert
- **Mehr Länder und benannte Bots in der Statistik:** Der Tagesbericht und das Admin-Panel zeigen jetzt den Namen jedes Landes (vorher hatten nur rund 20 einen) und bei Bot-Besuchen den Namen bekannter Bots (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot oder „Anderer Bot"). Der rohe User-Agent wird nie gespeichert: nur dieser Name aus einer geschlossenen Liste erreicht die Statistik.

## 3.102.0 — 2026-12-03

### Neu
- **Neue Seite „Häufige Fragen“** (`/perguntas-frequentes`, im Menü „Hilfe“): 12 echte Fragen und Antworten zum Dienst — kostenlos oder nicht, Konten, was mit hochgeladenen Dateien passiert, Nummern- und Größenlimits, was der QR-Code des Loses beweist, wie die Ziehung nachprüfbar ist, Mobilgerät und App-Installation, Sprachen, die Windows-App und die Genehmigung für eine Tombola. In allen 23 Sprachen, mit `FAQPage`-strukturierten Daten.

## 3.101.0 — 2026-12-03

### Neu
- **Rentabilitätsrechner für die Tombola** (`/calculadora-de-rifa`): ein reines Browser-Planungswerkzeug, um den Gewinn vor der Festlegung des Lospreises zu berechnen — geben Sie die Kosten der Preise, weitere Kosten, den Lospreis und die erwartete Verkaufsmenge ein und sehen Sie die Einnahmen, den Gewinn und wie viele Lose Sie allein zur Kostendeckung verkaufen müssen.

## 3.100.0 — 2026-12-03

### Neu
- **Neues Glossar der Tombola-Begriffe** (`/glossario-de-rifas`): eine Referenzseite, die die Begriffe der Website und des Generators einfach erklärt — Serie und Präfix, Abschnitt, Anschnitt, Kontrollblatt, überprüfbare Ziehung und ihr Startwert, Design-Galerie, Vorlage, Schnittmarken, Prüf-QR-Code, zu überspringende Nummer, Bogen und Los, API-Stapel, Preisliste, Marken-Gutschein, die Ziffern-Datei, Abholmarken und der Vorlagen-Editor. Verlinkt aus dem Menü «Hilfe» und dem Index «Anleitungen».

## 3.98.0 — 2026-11-28

### Verbessert
- **Leitfaden „Eine Tombola für den Verein organisieren“ neu geschrieben**: nennt in der eigenen Einleitung nicht mehr andere Zielgruppen (Sportvereine, Feuerwehren); handelt jetzt vom Vorstand, der der Mitgliederversammlung Rechenschaft ablegt, von der Satzung, den Mitgliedsbeiträgen und dem Kassierer, der die Abrechnung vor der Versammlung prüft.

## 3.97.0 — 2026-11-27

### Verbessert
- **Ratgeber „Eine Tombola für die Schule organisieren" und „…für die Feuerwehr" neu geschrieben**: Sie teilen sich nicht mehr Aufbau und Sätze mit den anderen Zielgruppen-Ratgebern. Der für die Schule beschreibt jetzt, wer entscheidet (der Elternverein oder das Schulgremium), den Schulkalender (Elternabend, Halbjahresende), und betont im Fließtext – nicht nur in einem Tipp –, nie den Namen eines Kindes oder andere persönliche Daten auf das Los zu schreiben. Der für die Feuerwehr beschreibt den eigenen Vorstand oder die Einsatzleitung, einen konkreten Anlass (ein Fahrzeug, Schläuche, Schutzausrüstung), den Verkauf von Haus zu Haus in Uniform und den Prüf-QR-Code, der das Vertrauen jener stärkt, die Jahr für Jahr wieder kaufen.

## 3.96.0 — 2026-11-27

### Verbessert
- **Die Vereins- und Straßenfest-Anleitungen haben jetzt eigenen Inhalt**: `/rifas-para-clubes` und `/rifas-para-festas` wiederholen nicht mehr fast denselben Text wie die anderen zielgruppenspezifischen Anleitungen; sie behandeln jetzt, was für jede Gruppe wirklich zählt – Vorstand und Vereinsfarben, Sponsoren; das Nachbarschaftskomitee (oder einfach eine Gruppe von Nachbarn, ohne formellen Verein) und wer bis zur Ziehung für das Geld verantwortlich ist.

## 3.95.0 — 2026-11-27

### Behoben
- **Titel der Startseite nach dem Laden**: zeigte nur „Gerador de Rifas“ statt des vollständigen Titels, den der Server schon ohne JavaScript sendet; React setzt jetzt den richtigen Titel wieder.
- **Sichtbarer Sprung in der Kopfzeile**: das Messen, was neben dem App-Namen Platz hat, konnte die Kopfzeile kurz auf zwei Zeilen umbrechen lassen und den Rest der Seite nach unten schieben; die wirkliche Ursache wurde gefunden (nicht die Werbung) und behoben.

### Verbessert
- **Startseite verliert Erklärung und Anleitungen nach dem Laden nicht mehr**: „So funktioniert es“, das Tutorial, das Video, „Über uns“ und die „So geht's“-Anleitungen stehen jetzt auch im Seiteninhalt, nicht nur im Menü „Hilfe“.
- **Sprachen laden parallel**: das Abrufen der Oberflächentexte wartet nicht mehr auf die Sprachliste, nur um die Seitensprache festzulegen – das beschleunigt den ersten Inhalt auf Handys und bei langsamer Verbindung.
- **Anleitung „Eine Tombola für die Pfarrgemeinde“ mit eigenerer Stimme**: Entscheidung mit dem Pfarrgemeinderat, die überprüfbare Ziehung als Antwort auf das Vertrauen der Käufer, und keine bestimmte örtliche Behörde mehr genannt (das ist je nach Region anders).

## 3.94.0 — 2026-11-26

### Korrigiert
- **Kleine Schrift in der Vorlagengalerie, auf dem Handy**: Im Bereich „Keine Vorlage? Wählen Sie eine aus der Galerie“ erschienen die Liste „Wie viele Preise“, das Datumsformat und das Feld „Text vor dem Datum“ mit 14 px, wie die drei Felder, die in der vorherigen Version bereits korrigiert wurden. Jetzt sind es mindestens 16 px.
- **Schritt 2 zeigt „(erforderlich)“ nur, wenn es wirklich fehlt**: Wird eine Vorlage aus der Galerie gewählt (die die Ziffern schon mitbringt), zeigt der Titel von Schritt 2 „(erforderlich)“ nicht mehr an, solange das Feld ausgefüllt ist.

### Verbessert
- **Beschreibung der Startseite verlangt nicht mehr Canva**: Die in Suchmaschinen angezeigte Beschreibung erwähnte nur die Canva-Vorlage; jetzt steht auch dort, dass man stattdessen eine vorgefertigte Vorlage aus der Galerie wählen kann.

## 3.93.0 — 2026-11-26

### Behoben
- **Kleine Schrift in drei Feldern auf dem Handy**: Die Felder für die Höchstzahl pro Datei, die Zahlenfarbe und den Dateinamen zeigten Text unter 16 px, was in iOS Safari beim Fokussieren einen automatischen Zoom auslöst. Jetzt haben sie dieselbe Größe wie die Felder daneben.

### Verbessert
- **„Über uns“ sagt jetzt, wer den Lose-Generator macht**: Wenn sich der Betreiber des Dienstes zu erkennen gibt (dieselbe Einstellung wie bei Nutzungsbedingungen und Datenschutz), nennt die Seite „Über uns“ nun, wer sie erstellt hat und betreut, und dass die Windows-App zuerst da war.

## 3.92.0 — 2026-11-26

### Behoben
- **Text von Schritt 4 („Ziel“) auf der Website**: Tutorial und Startseite sagten „Wählen Sie den Ordner, in dem die PDFs gespeichert werden“, was nur für die Windows-App stimmt — auf der Website werden die Dateien automatisch über den Browser heruntergeladen. Der Text der Website spricht nun von keinem Ordner mehr.

## 3.91.0 — 2026-11-26

### Verbessert
- **Die Vorlagengalerie hat jetzt das gleiche visuelle Gewicht wie der Vorlagen-Upload**: Auf der Startseite ist die Wahl eines fertigen Designs (ohne Canva) nicht mehr ein unauffälliger Link unter dem PDF-Upload — sie hat jetzt eine gleichwertig hervorgehobene Box.
- **Mehr Verlinkungen zwischen den Seiten**: Die Anleitungen zur Ziehung und zur Preisliste verlinken jetzt auf ihr eigenes Werkzeug (`/sorteio`, `/precario`) statt auf den Tombola-Generator, und die Startseite verlinkt jetzt auch auf das Anleitungsverzeichnis „Anleitungen“ (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Behoben
- **Die portugiesische Seite wechselt nicht mehr von selbst die Sprache**: Beim Aufruf einer Adresse ohne Präfix (`/`, `/tutorial`, …), ohne dass der Browser Portugiesisch als Sprache meldet — der Fall bei vielen Suchmaschinen-Crawlern und manchen Browsern — schrieb die Seite URL und Inhalt heimlich auf Englisch um. Ohne Präfix bedeutet jetzt immer Portugiesisch, wie vorgesehen; die 21 Sprachen mit Präfix funktionieren weiter wie bisher. Die `robots.txt` blockiert außerdem `/api/linguas`, `/api/textos`, `/api/guia(s)` und die Dokumentation der öffentlichen API (`/api/v1/docs`) nicht mehr vollständig, damit Suchmaschinen die Seite richtig rendern und indexieren können.

### Verbessert
- **Schnellerer Sprachwähler**: Die einheimischen Sprachnamen im Wähler (wie „Tiếng Việt“ oder „Čeština“) nutzen jetzt die Systemschrift statt der Markenschrift, sodass die Seite keine zusätzlichen Glyphen mehr laden muss — das verzögerte bisher den Haupttext und verschob ihn manchmal.

## 3.89.0 — 2026-11-26

### Verbessert
- **Drei weitere Konturbild-Bibliotheken in der Preisliste: Tabler Icons, Lucide und Material Symbols** (ohne Namensnennung): über 100 Artikel erhielten Alternativen aus diesen Bibliotheken, einzeln ausgewählt, um den Artikel wirklich darzustellen (anders als bei den vorherigen gibt es keine automatische Methode, sie zu finden). Anders als die Farbbilder werden diese in der aktuellen Textfarbe gezeichnet — der Seite, der Windows-App oder des gewählten PDF-Papiers — damit sie in einem dunklen Thema oder auf dunklem Papier nie unsichtbar werden.

## 3.88.0 — 2026-11-21

### Verbessert
- **Zwei weitere Bildbibliotheken in der Preisliste: Twemoji und OpenMoji**: Sie kommen zu Noto Emoji und Fluent Emoji 3D hinzu, ohne ein vorhandenes Bild zu ersetzen — die Auswahl gruppiert die Bilder jetzt nach Bibliothek, mit dem Namen jeder einzelnen. Twemoji (CC BY 4.0) und OpenMoji (CC BY-SA 4.0) verlangen eine Namensnennung der Urheber, die in der Datenschutzerklärung erscheint und, nur wenn eines dieser Bilder tatsächlich verwendet wird, in der Fußzeile des erzeugten PDFs und der Abholetiketten.

## 3.87.0 — 2026-11-21

### Verbessert
- **Mehr Bildauswahl in der Preisliste, vom Fluent Emoji 3D von Microsoft (MIT-Lizenz, keine Namensnennung nötig)**: alle 93 Katalogartikel haben zusätzlich zu den bisherigen Noto-Emoji-Bildern eine Alternative im 3D-Stil erhalten, wo immer es sie für diesen Code gibt — keines der bisherigen Bilder wurde ersetzt.

## 3.86.0 — 2026-11-21

### Verbessert
- **Abstand zwischen den Losen und Schnittmarken zwischen jedem Los**: beim Aktivieren der Schnittmarken wird der Spielraum, der vorher nur den Rand vergrößerte, jetzt zum Abstand zwischen den Losen, und die Marken (vorher nur an den Blatträndern) erscheinen jetzt auch zwischen jedem Los.

## 3.85.0 — 2026-11-21

### Behoben
- **Echte 404-Seite**: ein falscher Link zeigte den Generator versteckt unter dem 404-Status. Jetzt erscheint eine echte, übersetzte „Seite nicht gefunden“ mit Link zurück.
- **Reserve-Icon (favicon.ico)**: für alte Tools, die nur diesen Pfad prüfen.

## 3.84.0 — 2026-11-21

### Neu
- **Design „Geburtstag” in der Galerie und in der Preisliste**: Luftballons, Wimpelketten und Konfetti in Pink, Türkis und Gelb — das 25. Design kommt zu den bestehenden dazu, damit eine Geburtstagsfeier auf den Losen, der Preisliste und den Gutscheinen ihren eigenen Stil bekommt.

## 3.83.0 — 2026-11-21

### Verbessert
- **Mehr Bildauswahl je Artikel der Preisliste**: jeder Katalogartikel kann jetzt bis zu 8 Bilder zur Auswahl haben (vorher 5) — alle 93 bekamen mindestens eine neue, passende Alternative (Wasser eine Welle, Kaffee einen Mate, Kuchen Konfetti…).

## 3.82.0 — 2026-11-20

### Behoben
- **Ungleiche Ränder beim Füllen des Bogens mit weniger Losen als möglich**: Wurden weniger Lose pro Bogen als das Maximum angefordert, saßen sie oben links und der gesamte Spielraum lag unten rechts — der gerade Schnitt passte nicht mehr. Jetzt sind sie immer zentriert, mit gleichem Rand auf allen vier Seiten.

## 3.81.0 — 2026-11-20

### Neu
- **Abholetiketten**: Man zahlt an einer Stelle und holt woanders ab? Auf der Preislistenseite wird jeder Artikel zu einer Etikette mit Bild, Name, Preis (wenn Sie möchten) und der Abholzone (Bar, Küche …), in der gewünschten Stückzahl, 24 pro A4-Blatt mit Schnittlinien und einer Farbe pro Zone. Eine Kombi ergibt eine Etikette pro Artikel, jede in der Zone ihres Bereichs (Website und Windows-App; mit Anleitung und Videos).

## 3.80.0 — 2026-11-20

### Neu
- **Kombis über Bereiche hinweg in der Preisliste**: Fassen Sie 2 bis 4 Katalogartikel, auch aus verschiedenen Bereichen (zum Beispiel ein Brötchen und ein Getränk), zu einem Preis zusammen. Die Kombi erscheint in einem neuen Bereich, «Kombis und Menüs», mit den Bildern der Artikel nebeneinander und kann einen eigenen Namen haben (Website und Windows-App).

## 3.79.0 — 2026-11-20

### Neu
- **Farben und Logo in der Preisliste**: Sie können Haupt-, Akzent- und Papierfarbe des Motivs ändern (die Preise passen sich selbst an, damit sie lesbar bleiben) und das Logo Ihres Vereins (PNG oder JPG) in der Kopfzeile links oder rechts oder in der Fußzeile platzieren (Website und Windows-App). Farben und Position bleiben in der Preislisten-Datei und im geteilten Link erhalten; das Logo dient nur zum Zeichnen der Vorschau und des PDFs und wird nie gespeichert.

## 3.78.0 — 2026-11-20

### Neu
- **Bis zu 5 Bilder zur Wahl pro Artikel**: Klicken Sie in der Preisliste auf das Bild eines Katalogartikels und wählen Sie unter bis zu 5 das, das Ihnen am besten gefällt (Wasser kann ein Tropfen, ein Wasserhahn, Eis oder ein Glas sein …). Die Wahl erscheint im PDF und bleibt in der Preislisten-Datei und im geteilten Link erhalten (Website und Windows-App).

## 3.77.0 — 2026-11-20

### Verbessert
- **Aufgeräumtere Listen und Zeilen der Preisliste**: Alle Auswahllisten der Website sehen jetzt wie die übrigen Felder aus, mit einem Pfeil, der dem Motiv folgt (hell und dunkel). In der Preisliste brauchen das × zum Entfernen eines Artikels und die Foto-Schaltfläche viel weniger Platz, die Preise springen nicht mehr in eine zweite Zeile und auf dem Handy steht der Name oben und die Felder darunter.

## 3.76.0 — 2026-11-20

### Neu
- **Eigene Fotos in der Preisliste**: Bei jedem Artikel können Sie auf «Foto» klicken und ein eigenes Bild (PNG oder JPG) anstelle des Symbols einsetzen (bis zu 20 pro Preisliste; Website und Windows-App). Das Foto wird auf Ihrem Computer verkleinert und dient nur zum Zeichnen der Vorschau und des PDFs: Es wird weder auf dem Server noch in der Preislisten-Datei oder im geteilten Link gespeichert.

## 3.75.0 — 2026-11-20

### Neu
- **Preisliste per Link teilen** (auf der Website, wenn der Dienst eine Datenbank hat): «Per Link teilen» auf der Preislistenseite erzeugt einen Link, den jeder öffnen kann, um Ihre Preisliste (Texte, Artikel, Preise und Motiv) zu sehen und weiterzuführen. Sie wird 90 Tage nach dem letzten Zugriff gespeichert, ohne etwas über die teilende Person; die Datenschutzerklärung wurde aktualisiert.

## 3.74.0 — 2026-11-20

### Neu
- **Zwei Größen in der Preisliste**: Schalten Sie «Zwei Größen (zwei Preise pro Artikel)» ein (Website und Windows-App), um pro Artikel zwei Preise einzutragen (etwa klein und groß, oder Artikel und Menü). Die beiden Spalten stehen untereinander ausgerichtet, mit den Namen Ihrer Wahl darüber («Klein» und «Groß» als Vorgabe), und werden in der Preislisten-Datei gespeichert.

## 3.73.0 — 2026-11-20

### Neu
- **Tischkarten**: Wählen Sie beim Format der Preisliste «Tischkarten (4 pro A4-Blatt)» (Website und Windows-App): Die Preisliste kommt als A6-Karten, vier auf einem A4-Blatt mit gestrichelten Schnittlinien, zum Drucken und Ausschneiden für die Tische (bis zu 12 Artikel).

## 3.72.0 — 2026-11-20

### Neu
- **Preisliste als «Schiefertafel»**: ein neues Motiv in der Liste «Anlass und Motiv» (und in der Windows-App): dunkelgrüner Schultafel-Hintergrund, Holzrahmen und Kreideschrift (weiß und gelb), ideal für den Imbiss, die Terrasse oder das Klassenzimmer.

## 3.71.0 — 2026-11-20

### Neu
- **Nummerierte Chip-Gutscheine** (in der Preisliste, mit eigener Währung; und «Extras → Preisliste… → Nummerierte Gutscheine…» in der Windows-App): Wert in Chips, Titel und Hinweis wählen, den Gutschein im Motiv der Preisliste ansehen und erstellen. Es geht im Tombola-Generator weiter, der die Gutscheine mit Serien, Prüf-QR-Codes und druckfertigen Bögen nummeriert.

## 3.70.0 — 2026-11-20

### Neu
- **Preislisten-Generator für Feste** (`/precario`, und «Extras → Preisliste…» in der Windows-App): Anlass wählen (der aktuelle wird vorgeschlagen), Artikel aus einem Katalog mit Bildern auswählen, Preise in der Währung Ihres Landes oder einer eigenen (Chips…) eintragen und das druckfertige PDF (oder ein Bild) herunterladen, in A5, A4 oder A3 und mit den 24 Motiven der Galerie. Dazu eine neue Anleitung: «So erstellen Sie die Preisliste für ein Fest».

## 3.69.0 — 2026-11-19

### Neu
- **Brasilianisches Portugiesisch** (`/pt-br`): Die Website, die Anleitungen und die Rechtsseiten gibt es jetzt auch auf brasilianischem Portugiesisch, mit eigenem Wortschatz, einer an die brasilianische LGPD angepassten Datenschutzerklärung und automatischer Sprachwahl, wenn der Browser auf pt-BR steht. Das europäische Portugiesisch bleibt unverändert, ohne Präfix in der Adresse.

## 3.68.0 — 2026-11-19

### Neu
- **Drei neue Anleitungen, nach Thema** (nicht nach Zielgruppe): Lose nummerieren, eine nachprüfbare Ziehung durchführen (verweist auf die Seite «Ziehung») und wie viele Lose zu welchem Preis. Zu finden unter «Alle Anleitungen» (`/como-fazer`), in 22 Sprachen.

## 3.67.0 — 2026-11-19

### Neu
- **Übersicht der «So geht's»-Anleitungen** (`/como-fazer`): eine Seite mit allen Anleitungen samt Kurzbeschreibung; jede Anleitung endet mit Links zu den anderen. Auch im Menü «Hilfe» («Alle Anleitungen»).
- Die Anleitungen und die Übersicht teilen Google ihren Pfad mit (Start › So geht's › Anleitung), damit er in den Suchergebnissen erscheinen kann.

## 3.66.0 — 2026-11-19

### Neu
- **Einladung zu einem Kommentar:** nach dem Herunterladen Ihrer Lose erscheint (einmal pro Gerät) ein dezenter Hinweis, der zu einem Kommentar einlädt, auf Wunsch anonym. Mit „Jetzt nicht“ lässt er sich schließen.

## 3.65.0 — 2026-11-19

### Verbessert
- **Eine schlankere und sicherere Website:** wer nur Lose erzeugt, lädt 24 % weniger Code (Admin-Panel, Vorlageneditor und Ziehung werden erst beim Öffnen der Seite geladen). Die Website sendet jetzt außerdem Sicherheits-Header und antwortet Link-Prüfern und Vorschauen beim Teilen.

## 3.64.0 — 2026-11-19

### Neu
- **Wöchentliche Sicherung der Admin-Panel-Daten:** jeden Montag speichert der Dienst im Speicher desselben Anbieters wie die Datenbank eine Kopie von Verlauf, Zielen, Aktionsprotokoll, Kommentaren und SEO-Texten (letzte 8 Wochen), mit einem Skript zur Wiederherstellung.

## 3.63.0 — 2026-11-19

### Neu
- **Echte Website-Leistung in den Statistiken:** das Admin-Panel zeigt pro Tag, wie lange die Seite bis zur Anzeige braucht, wie stark sich der Inhalt bewegt und wie lange die Reaktion auf einen Klick dauert, gemessen in den Browsern der Besucher (Handy und Computer). Nur drei anonyme Zahlen pro Besuch; die Datenschutzerklärung wurde aktualisiert.

## 3.62.0 — 2026-11-19

### Neu
- **Herkunft der Besuche in den Statistiken:** das Admin-Panel zeigt jetzt, woher die Besuche kommen, in allgemeinen Kategorien (Suche, soziale Netzwerke, E-Mail, andere Websites oder direkt) und nach Kampagne (utm_source), um eine Verbreitung zu messen. Die Adresse der Herkunftsseite und die IP werden nie gespeichert; die Datenschutzerklärung wurde aktualisiert.

## 3.61.0 — 2026-11-19

### Neu
- **Aktionsprotokoll im Admin-Panel:** wer was wann im Panel getan hat, wird 400 Tage gespeichert (Anmeldungen, gelöschte oder ausgeblendete Kommentare, API-Schlüssel, SEO-Texte, Ziele), ohne Besucherdaten oder Passwörter.

## 3.60.0 — 2026-11-19

### Neu
- **Tagesziele im Admin-Panel:** der Betreiber legt ein Ziel pro Tag fest (Sitzungen, Erzeugungen, erzeugte Nummern, Downloads…) und sieht, ob der letzte Tag es erreicht hat, den 7-Tage-Durchschnitt und an wie vielen dieser Tage es erreicht wurde; der tägliche E-Mail-Bericht enthält denselben Abschnitt.

## 3.59.0 — 2026-11-19

### Neu
- **Kommentarstatus im Admin-Panel:** der Betreiber kann jeden Kommentar als gelesen, Favorit oder ausgeblendet markieren (ein ausgeblendeter Kommentar verschwindet von der öffentlichen Seite, geht aber nicht verloren), nach Status filtern und sehen, wie viele ungelesen sind.

## 3.58.0 — 2026-11-19

### Neu
- **Kontingente des Gratis-Hostings im Admin-Panel:** zu sehen ist, wie viele der 750 monatlichen Render-Stunden der Dienst verbraucht hat (mit Hochrechnung bis Monatsende) und wie viel Platz die Datenbank im Gratisplan von Neon belegt, mit Warnung im täglichen E-Mail-Bericht, bevor die Kontingente ausgehen.

## 3.57.0 — 2026-11-19

### Neu
- **Versionsmarken in den Diagrammen des Admin-Panels:** jedes Tagesdiagramm markiert den Tag, an dem eine neue App-Version kam (und der Tagesbericht nennt sie), damit ein Anstieg von Fehlern oder Antwortzeit dem verursachenden Update zugeordnet werden kann.

## 3.56.0 — 2026-11-19

### Neu
- **Wöchentliche und monatliche E-Mail-Zusammenfassung für den Betreiber:** montags kommt die Wochenzusammenfassung und am 1. die des Monats, mit den Summen im Vergleich zum Vorzeitraum und einer Miniatur jedes Tages. Sie lesen aus dem dauerhaften Verlauf. Nur Zählwerte.

## 3.55.0 — 2026-11-19

### Neu
- **Sofortige E-Mail-Warnungen für den Betreiber:** bei einer Serie von Serverfehlern, Neustarts der Engine, Speicher nahe am Limit oder nicht antwortender Datenbank kommt sofort eine Warnung (ohne auf den Tagesbericht zu warten und ohne Wiederholung für 6 Stunden). Nur Zählwerte.

## 3.54.0 — 2026-11-19

### Neu
- **Dauerhafter Verlauf im Admin-Panel:** nach Mitternacht wird eine Zusammenfassung jedes Tages gespeichert, daher zeigt die Tagesentwicklung jetzt Monate und bis zu 2 Jahre (vorher nur 90 Tage). Nur Zählwerte, wie im Rest des Panels.

## 3.53.0 — 2026-11-19

### Neu
- **Täglicher E-Mail-Bericht für den Betreiber:** jeden Tag kurz nach Mitternacht kommt eine E-Mail mit allem, was am gerade zu Ende gegangenen Tag aufgezeichnet wurde (Nutzung, Publikum, Fehler und Serverressourcen), verglichen mit dem Durchschnitt der 7 Vortage, damit sich die App verfolgen lässt, ohne das Panel zu öffnen. Nur Zählwerte: nie Besucherdaten.

## 3.52.0 — 2026-11-19

### Verbessert
- **Kommentare ohne IP-Adresse:** statt der IP wird nur das Land gespeichert, aus dem der Kommentar gesendet wurde (nur der Betreiber sieht es). Die IP-Adresse wird nicht mehr gespeichert: die früherer Kommentare wurden gelöscht, und die Datenschutzerklärung wurde aktualisiert.

## 3.51.0 — 2026-11-19

### Neu
- **Kommentare:** eine Seite «Kommentare», auf der alle sehen, was andere vom Generator halten, und eine Seite für den eigenen Kommentar: anonym bleiben oder einen Namen zeigen (ohne Namen erscheint «Besucher Nr. …»). Die IP-Adresse wird nur für den Betreiber gespeichert, gegen Missbrauch, nie angezeigt und nach 90 Tagen gelöscht.
- **Problem melden:** neue Seite, auf der Sie einen Fehler beschreiben; mit «Öffnen» wird er direkt im GitHub des Projekts angelegt, ohne Konto (Ihre IP wird nicht gesendet, technische Browserdaten nur, wenn Sie sie beifügen).
- Beide Seiten und die Knöpfe «Kommentare» und «Problem melden» sind gut sichtbar in Kopfzeile, Menü und Fußzeile; die Datenschutzerklärung (22 Sprachen) erklärt, was gespeichert wird.

## 3.50.0 — 2026-11-18

### Verbessert
- **Eine Kopfzeile, die sich dem Bildschirm anpasst:** alle Optionen stehen rechts in einer einzigen Zeile ohne Lücken, und wenn der Bildschirm schrumpft, wandern sie nacheinander in ein «Hamburger»-Menü (zuerst der Hell/Dunkel-Modus und das Design, zuletzt die Spende). Auf dem Handy bleiben nur der Name der Anwendung und die Menütaste, die Seiten, Hilfe, Teilen und Einstellungen öffnet.

## 3.49.0 — 2026-11-18

### Neu
- **Dashboard mit der Entwicklung Tag für Tag:** eine neue Ansicht «Tägliche Entwicklung» zeigt über bis zu 90 Tage alles, was der Server in der Datenbank speichert (Sitzungen, Erzeugungen, erzeugte Nummern, Sprachen, Länder, Designs, Galerie, Editor, API, Anfragen, Antwortzeiten, CPU und Speicher …), mit dem Trend jeder Kennzahl und einem CSV-Download von allem. Es ist eine Funktion des Betreiber-Dashboards: Besucher bemerken keinen Unterschied.

## 3.48.0 — 2026-11-18

### Verbessert
- **Menü «Hilfe» in der Kopfzeile:** Anleitung, Video und die «So geht's»-Ratgeber stehen jetzt in einem einzigen Reiter, «Hilfe». Die Kopfzeile ist kürzer und der Name der Anwendung erscheint in jeder Sprache und Bildschirmgröße immer vollständig in einer Zeile.

## 3.47.0 — 2026-11-15

### Verbessert
- **Vorlagen-Galerie:** die Liste der Designs wird in manchen Themes nicht mehr abgeschnitten oder falsch platziert; jeder Preis hat seine Nummer; jedes Textfeld zeigt sein Zeichenlimit (zum Beispiel 12/50); und die Schaltfläche «Diese Vorlage verwenden» klebt nicht mehr am letzten Feld.
- **Ziehungsdatum in einem eigenen Kalender:** statt des Browser-Felds (das «TT.MM.JJJJ» und eine Auswahl in einer anderen Sprache als die der Seite zeigte) gibt es einen Kalender in allen 22 Sprachen, mit Monaten und Wochentagen in der gewählten Sprache, dem Datum so geschrieben, wie diese Sprache es schreibt, dem richtigen ersten Wochentag und den Schaltflächen «Heute» und «Löschen». Er funktioniert mit der Tastatur (Pfeile, Bild auf/ab, Pos1/Ende, Eingabe und Esc).
- **Ein ausführlicheres «Info»:** der Text wurde in allen 22 Sprachen neu geschrieben und erklärt, für wen der Generator ist, was er tut, was nach dem Drucken zu tun ist, wie er die Privatsphäre schützt und wo man ihn nutzen kann.

## 3.46.0 — 2026-11-15

### Verbessert
- **Spendenknopf besser sichtbar:** hat der Dienst einen Spendenlink, erscheint der Knopf jetzt in der Kopfzeile (neben «Teilen») und nach dem Erzeugen der Dateien mit einer kurzen Einladung. Er bleibt auch in der Fußzeile.

## 3.45.0 — 2026-11-14

### Verbessert
- **Vorlagen-Galerie in einer Zeile:** die 24 Designs wählt man jetzt in einem einzeiligen Feld, in dem jede Option eine Miniatur der Vorlage zeigt, statt in einer langen Liste von Schaltflächen. Es funktioniert mit Maus, Touch und Tastatur (Pfeile, Pos1/Ende, ein Buchstabe, Eingabe und Esc).

## 3.44.0 — 2026-11-14

### Verbessert
- **Datenschutz:** die Nutzungszahlen enthalten jetzt das Land des Besuchs (nur den Code, vom Hosting-Netzwerk abgeleitet; die IP-Adresse wird weiterhin nicht gespeichert). Die Datenschutzerklärung erklärt das in allen 22 Sprachen.

## 3.43.1 — 2026-11-14

### Verbessert
- **Aufgeräumtere Fußzeile:** die Anleitungen erscheinen nur noch in der Gruppe der Kopfzeile; unten auf der Seite wiederholen sie sich nicht mehr.

## 3.43.0 — 2026-11-14

### Verbessert
- **Ziehungsdatum im Kalender:** in der Vorlagen-Galerie wählen Sie das Datum im Kalender und dann, wie es auf dem Los erscheint (31.12.2026, 31. Dez. 2026, 31. Dezember 2026 oder mit Wochentag), in der Sprache der Seite. Man kann es weiterhin selbst eintippen, jetzt bis zu 60 Zeichen.
- **Breitere Texte:** Textseiten (Ratgeber, Tutorial, Bedingungen…) nutzen jetzt die volle Seitenbreite, mit weniger Zeilen und Absätzen.

## 3.42.0 — 2026-11-14

### Verbessert
- **Kopfzeile:** die neue Gruppe „Anleitungen“ neben dem Tutorial vereint die Ratgeber (Schulen, Vereine, Clubs, Feuerwehren, Nachbarschaftsfeste und Pfarreien). Die Schaltfläche „Teilen“ ist vom Seitenende in die Kopfzeile gewandert, hervorgehoben, und ihre Liste zeigt die Symbole von WhatsApp, Telegram, Facebook, E-Mail und „Link kopieren“.

## 3.41.0 — 2026-11-14

### Verbessert
- **Automatische Vorschau:** wenn Sie die Vorlage, die Ziffern, das Logo oder ein Feld ändern, das die fertige Seite beeinflusst (Nummern, Ziffern, Bogen, Serien, Farben, QR…), aktualisiert sich die Vorschau mit echten Nummern von selbst, ohne auf „Vorschau“ zu klicken. Bei einem Fehler steht der Grund neben dem Viewer, ohne Pop-ups.

## 3.40.0 — 2026-11-14

### Neu
- **3 bis 10 Preise in der Galerie:** in allen 24 Galerie-Designs wählen Sie, wie viele Preise das Los hat (3 bis 10; bisher höchstens 3). Ab 6 stehen sie in zwei Spalten. Auch in der Windows-App.

## 3.39.0 — 2026-11-13

### Neu
- **Windows-App 2.7:** Galerie und Vorlageneditor akzeptieren jetzt erweitertes Latein, Vietnamesisch, Griechisch, Kyrillisch, Chinesisch, Japanisch und Koreanisch, wie die Website seit 3.37 (Hindi, Arabisch und Hebräisch fehlen noch). Der Download steht auf der Changelog-Seite.

## 3.38.0 — 2026-11-13

### Neu
- **Schaltfläche „Teilen“:** in der Fußzeile und, nach dem Erzeugen der Dateien, auf der Ausgabekarte. Sie öffnet eine kurze Liste (Teilen-Menü des Telefons oder Computers, WhatsApp, Telegram, Facebook, E-Mail und „Link kopieren“), damit andere Vereine, Schulen und Festkomitees den Generator kennenlernen. Die Links enthalten nur die Adresse der Seite in der verwendeten Sprache: kein Tracking, nichts wird gespeichert. Mit Anleitungsthema und Video.

## 3.37.0 — 2026-11-13

### Neu
- **Mehr Schriften in der Galerie und im Vorlageneditor:** Texte dürfen jetzt erweitertes Latein (Polnisch, Tschechisch, Rumänisch, Türkisch …), **Vietnamesisch, Griechisch, Kyrillisch (Russisch, Ukrainisch)**, **Chinesisch, Japanisch und Koreanisch** enthalten. Hindi, Arabisch und Hebräisch fehlen noch (sie brauchen eine Schreibtechnik, die der PDF-Erzeuger nicht hat) und zeigen eine Warnung statt eines kaputten Bildes. In den PDFs ändert sich nur der eingegebene Text; was schon gleich aussah, bleibt gleich.

## 3.36.0 — 2026-11-13

### Neu
- **„So geht’s“-Anleitung für Pfarreien:** „Für Pfarreien“ (Link in der Fußzeile), mit der Schritt-für-Schritt-Anleitung für eine Pfarrtombola: Patronatsfeste, Pfarrfeste, Reparaturen, Weihnachtskörbe und Katechese. Sie gibt es in allen 22 Sprachen; sie erinnert daran, beim Ordnungsamt zu klären, ob die Tombola genehmigungspflichtig ist.

## 3.35.0 — 2026-11-13

### Neu
- **Windows-App 2.6:** Das Menü „Extras“ bekommt „Auftrag speichern…“ und „Auftrag öffnen…“ (eine .rifas-Datei mit Nummern, Name, Serien, Farben und Schnittmarken, ohne Vorlage und Pfade), der Vorlageneditor kann Bilder (PNG oder JPG) einfügen und „Ansicht → Visuell“ wächst von 2 auf die 14 Themen der Website (nur die Farben). Dazu kommt, was seit 2.4 hinzukam: der Editor, die 24 Designs der Galerie und die 22 Sprachen.

## 3.34.0 — 2026-11-13

### Neu
- **Drei neue „So geht’s“-Anleitungen:** „Für Clubs“, „Für die Feuerwehr“ und „Für Straßenfeste“ (Links in der Fußzeile), jeweils mit der Schritt-für-Schritt-Anleitung für eine Tombola. Sie gibt es in allen 22 Sprachen; sie erinnern daran, beim Ordnungsamt zu klären, ob die Tombola genehmigungspflichtig ist.

## 3.33.0 — 2026-11-13

### Neu
- **Öffentliche API für Stapel** (`/api/v1`, mit Swagger unter `/api/v1/docs`): Andere Programme können damit mehrere Los-Aufträge aus einer einzigen Vorlage erzeugen, mit Schlüssel, Tageskontingenten und Limits. Wer die Website nutzt, kommt immer zuerst dran.
- **Vier neue Sprachen:** Katalanisch, Ukrainisch, Indonesisch und Vietnamesisch. Die Website und die Windows-App sprechen jetzt 22 Sprachen, mit Anleitung, Bedingungen, Datenschutz, Ratgebern und Screenshots.
- **Texte für Suchmaschinen pro Sprache bearbeitbar:** Der Betreiber bearbeitet im Admin-Bereich Titel, Beschreibungen und Ratgeber jeder Sprache, in der Datenbank gespeichert und ohne neues Deployment.

## 3.32.0 — 2026-11-13

### Neu
- **20 neue Vorlagen in der Galerie (24 insgesamt):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Alle für dieses Projekt neu gezeichnet, mit Abschnitt, auf der Website und in der Windows-App (wo die Galerie zur Auswahlliste wird).

## 3.31.0 — 2026-11-13

### Neu
- **Vorlageneditor v2:** rückgängig und wiederholen (Strg+Z, Strg+Y), duplizieren (Strg+D), Reihenfolge ändern, Logo (PNG oder JPG) einfügen und den **Entwurf per Link teilen**: Er wird 90 Tage nach dem letzten Zugriff gespeichert, ohne Bilder und ohne Daten über den Teilenden (erscheint nur, wenn der Dienst eine Datenbank hat). Die Datenschutzerklärung nennt das.
- **Windows-App 2.5:** bekommt den Vorlageneditor (Menü Extras) und läuft mit Python 3.15.

### Verbessert
- Der Changelog hat einen Link zum Herunterladen der Windows-App.

## 3.30.0 — 2026-11-12

### Neu
- **„So geht’s“-Seiten:** zwei geschriebene Anleitungen, „Für Schulen“ und „Für Vereine“ (Links in der Fußzeile), mit der Schritt-für-Schritt-Anleitung für eine Tombola: Los gestalten, eine Serie pro Klasse oder Verkäufer, mit Schnittmarken drucken, Verkäufe kontrollieren und eine nachprüfbare Ziehung durchführen. Sie gibt es in allen 18 Sprachen, mit dem Hinweis, bei der Gemeinde zu klären, ob eine Genehmigung nötig ist.

## 3.29.0 — 2026-11-12

### Verbessert
- **Anzeigen an den Seiten:** Wenn Anzeigen aktiv sind (derzeit nicht), erscheinen sie auf breiten Bildschirmen links und rechts neben dem Inhalt, je eine pro Seite, fest und ohne die Seite zu verschieben; auf anderen Bildschirmen gibt es einen einzigen Block am Seitenende. Sie erscheinen weiterhin nie im Editor, in den erzeugten Dateien oder in der Windows-App.

## 3.28.0 — 2026-11-12

### Neu
- **Google-Anzeigen (vorbereitet, ausgeschaltet):** Die Website kann am Ende der Startseite, des Tutorials, von „Über“, der Ziehung und des Changelogs einen Block mit Google-Anzeigen (AdSense) zeigen. Sie erscheinen nie im Editor, in den erzeugten Dateien, bei der Losprüfung, im Dashboard oder in der Windows-App, und im Europäischen Wirtschaftsraum und im Vereinigten Königreich erst nach Ihrer Wahl in der Einwilligungsmeldung von Google. Die Datenschutzerklärung sagt das in allen 18 Sprachen, wenn Anzeigen aktiv sind; derzeit sind sie aus, bis der Betreiber sie einrichtet.

## 3.27.0 — 2026-11-12

### Neu
- **Vorlageneditor:** Statt einer Canva-Vorlage gestalten Sie das Los auf der Website (Seite „Vorlageneditor“, verlinkt ab Schritt 1): Fügen Sie Texte, Rechtecke, Linien und die Nummer 0001 hinzu (einmal, mit Abschnitt zweimal), ziehen Sie jedes Element mit Maus oder Pfeiltasten an seinen Platz, ändern Sie Farben, Größen und Hintergrund und klicken Sie auf „Diese Vorlage verwenden“. Der Bildschirm nutzt die Schrift Vera wie das PDF: Was Sie sehen, bekommen Sie; der Entwurf bleibt nur im Browser. Texte dürfen keine Folgen wie 0123 enthalten, die das Programm mit der Losnummer verwechseln würde (Bildschirm und Server warnen).

## 3.26.0 — 2026-11-12

### Neu
- **Fünf neue Designs:** Halloween, Strand, Alte Zeitung, Grünes Terminal und Zirkusplakat, jeweils hell und dunkel. Die Website hat jetzt 14 Designs; der Aufbau ist überall gleich (nur Farben und Aussehen ändern sich).

## 3.25.0 — 2026-11-08

### Neu
- **Eine Adresse pro Sprache für Suchmaschinen:** Jede Sprache hat eine eigene Adresse (/en, /ja/tutorial…) mit Titel, Beschreibung und Text in dieser Sprache, und die Seite sagt Google, welche Versionen gleichwertig sind (hreflang). Portugiesisch bleibt unter /. Die gewählte Sprache steht jetzt in der Adressleiste.

## 3.24.1 — 2026-11-08

### Verbessert
- **Kontrollkästchen ausgerichtet:** „Eine Farbe pro Serie“ und die anderen Kästchen stehen jetzt neben ihrem Text statt am anderen Ende der Karte.

## 3.24.0 — 2026-11-08

### Verbessert
- **Tutorial mit Screenshots der Website:** Die Grundthemen des Tutorials zeigen jetzt die Website selbst, in allen 18 Sprachen, statt der Windows-App.

## 3.23.0 — 2026-11-08

### Neu
- **Anleitung und Video zu jeder Funktion:** Die Anleitung hat je Funktion ein Thema (Serien, Liste und Kontrollblatt, Schnittmarken, Galerie, eigene Marke, QR, Ziehung, Speichern und Teilen, als App installieren, Designs), jeweils mit einem kurzen, in der Oberfläche selbst aufgenommenen Video auf Portugiesisch und Englisch.
- **Changelog, Nutzungsbedingungen, Datenschutz und Kontakt in 18 Sprachen:** Der Text erscheint in der gewählten Sprache. Der Changelog hat eine übersetzte Zusammenfassung jeder Version (die vollständige ist portugiesisch); die Rechtstexte sind Übersetzungen ohne muttersprachliche Prüfung, bei Abweichungen gilt die portugiesische Fassung.
- **Windows-App 2.4** mit dem, was die Website seit 3.10 bekam: Menü „Extras“ mit Serien, Präfixen und Farbe je Serie, übersprungenen Nummern, Nummernfarbe, Logo, Schnittmarken, Vorlagengalerie, überprüfbarer Ziehung und Export von Liste (CSV) und Kontrollblatt; dazu das automatische Weihnachtsdesign im Dezember. QR-Prüfung und App-Installation gibt es nur auf der Website.

## 3.22.0 — 2026-11-08

### Verbessert
- **Kontrast der 9 Designs wirklich gemessen:** Ein Browsertest misst den Text gegen die echten Hintergrundpixel, hell und dunkel (WCAG AA); was durchfiel, wurde behoben.
- Die großen dekorativen Schrittnummern werden von Screenreadern nicht mehr vorgelesen.

## 3.21.0 — 2026-11-08

### Neu
- **Überprüfbare Ziehung** (Seite „Ziehung“): zieht Nummern aus einem Bereich (mit auszulassenden Nummern), sodass jeder sie wiederholen und dasselbe Ergebnis erhalten kann, mit einem öffentlichen Startwert. Alles läuft im Browser; „Link kopieren“ teilt dieselbe Ziehung.
- Das Verfahren ist Schritt für Schritt beschrieben, mit einer Referenzimplementierung, die dieselben Nummern wie die Website liefert.

## 3.20.0 — 2026-11-08

### Neu
- **QR auf jedem Los:** ein Prüf-QR-Code in einer Ecke jedes Loses (Vorlagen mit einem Los), mit Wahl von Ecke und Größe. Beim Scannen öffnet sich eine Seite, die bestätigt, dass dieser Dienst den Code für dieses Los ausgestellt hat. Signiert mit einem Schlüssel, den nur der Server kennt; keine Datenbank. Er beweist weder Zahlung noch Gewinn.
- Er erscheint nur, wenn der Betreiber den Schlüssel einrichtet. Aufträge mit QR sind auf 10 000 Nummern begrenzt.

## 3.19.0 — 2026-11-08

### Neu
- **Eigene Marke:** die Farbe der Nummern (jede Vorlage; die Serienfarbe hat Vorrang) und das **Logo** des Vereins auf jedem Los (PNG oder JPG bis 2 MB, Vorlagen mit einem Los), mit Ecke und Größe (10 bis 40 %). PNG behält die Transparenz.
- Das Logo bleibt nur in der Sitzung (wird mit ihr und mit „Alles löschen“ entfernt) und erscheint in der Vorschau.

## 3.18.0 — 2026-11-08

### Neu
- **Vorlagengalerie:** eines von vier Designs wählen (Bosque, Quermesse, Natal und Gala), Titel, Organisation, bis zu drei Preise und Datum schreiben, Vorschau prüfen und „Diese Vorlage verwenden“ klicken: Vorlage und Ziffern sind fertig. Jedes Design ist ein Los mit Abschnitt.
- Die Designs sind Originale dieses Projekts, in der freien Schrift Vera. Die Schrift kennt nur das lateinische Alphabet: bei anderen Buchstaben erscheint ein Hinweis.

## 3.17.0 — 2026-11-08

### Neu
- **Schnittmarken:** ein Kästchen im Blattbereich (Vorlagen mit einem Los) zeichnet kurze Striche in die Ränder, die jede Schnittlinie verlängern. Es braucht mindestens 3 mm Rand.
- Der **Abschnitt** (die Nummer doppelt pro Los) funktionierte schon: jetzt ist er getestet und dokumentiert.
- Der **Beschnitt** wird schon beachtet: Hat das Canva-PDF eine kleinere TrimBox als die Seite, ist das Los nur das, was darin liegt.

## 3.16.0 — 2026-11-08

### Neu
- **Losliste exportieren (CSV):** eine Datei für Excel oder Calc, ein Los pro Zeile (Serie, Nummer und leere Spalten Name, Kontakt, Bezahlt), mit Präfixen, Serien und übersprungenen Nummern.
- **Kontrollblatt für Verkäufe (PDF):** eine A4-Tabelle zum Ausdrucken und Ausfüllen (36 Lose pro Seite, mit „bezahlt“-Kästchen). In Sprachen, deren Buchstaben das PDF nicht schreiben kann, erscheinen die Überschriften auf Englisch.
- Nichts wird auf dem Server gespeichert: Die Liste entsteht nur aus dem Formular.

## 3.15.0 — 2026-11-08

### Neu
- **Serien und Präfixe:** ein Text vor den Ziffern (A- ergibt A-0001). Bei mehreren, durch Kommas getrennten Serien wiederholt jede den Bereich und hat eigene PDFs. Das Präfix erlaubt Buchstaben, Leerzeichen, Punkt, Bindestrich und Schrägstrich (bis 6 Zeichen, keine Ziffern).
- **Nummern überspringen:** 13, 100-110 streicht diese Nummern aus der Folge (Zusammenfassung, Dateien und Prüfung zählen nur das Gedruckte).
- **Eine Farbe für jede Serie.**
- All das steckt auch in „Link kopieren“ und in der Vorschau.

## 3.14.0 — 2026-11-08

### Neu
- **Als App installieren (PWA):** Die Website lässt sich auf Handy oder Computer installieren; die App-Hülle öffnet sich auch offline (das Erzeugen braucht weiter den Server). Ein einfacher Service Worker speichert nur die Seite, die App-Dateien und die Oberflächentexte und berührt nie Ihre Dateien oder Erzeugungsanfragen.

## 3.13.0 — 2026-11-08

### Neu
- **Ziffern-Datei merken:** Wer im nächsten Jahr wiederkommt, muss sie nicht wiederholen. Sie bleibt nur in Ihrem Browser (nie auf dem Server) und wird mit einer neuen Vorlage wiederverwendet; eine andere Datei ersetzt sie, „Alles löschen“ entfernt sie.
- **Link kopieren:** Ein Knopf kopiert einen Link mit den Formularwerten (von, bis, Modus, Maximum pro Datei, Papier, Rand und Name). Wer ihn öffnet, sieht dieselben Werte; Dateien stecken nie im Link.

## 3.12.0 — 2026-11-08

### Neu
- Seiten **Nutzungsbedingungen**, **Datenschutzerklärung** und **Kontakt**, im Fuß verlinkt. Es sind vorläufige Fassungen, die vor einer Bezahlung des Dienstes juristisch zu prüfen sind.
- **Spenden-Knopf** im Fuß: Er erscheint nur, wenn der Betreiber den Link einrichtet. Kontakt-E-Mail und Name des Verantwortlichen stammen ebenfalls aus der Serverkonfiguration, nie aus dem Code.

## 3.11.0 — 2026-11-08

### Neu
- **Nutzungstrichter** im Admin-Bereich: wie viele Ereignisse es je Stufe gibt (Sitzung, Vorlage, Ziffern, Vorschau, Erzeugung, Download) und welcher Anteil der vorigen Stufe die nächste erreichte. Er zeigt, wo Leute abbrechen. Gezählt werden Ereignisse, nicht Personen.

## 3.10.0 — 2026-11-08

### Neu
- Diese Seite: der **Changelog** mit allem, was sich ändert, Version für Version.
- Im **Dezember** ist das automatische Design **Weihnachten** (für alle, die nie eines gewählt haben). Ein anderes Design bleibt weiter gespeichert.

### Verbessert
- Eine Abhängigkeit weniger auf dem Server (`python-multipart` wurde nicht mehr gebraucht: Dateien kommen als roher Body).

## 3.9.0 — 2026-11-08

### Neu
- Layout für **große Bildschirme** (4K, Ultrabreit) und **aktuelle Handys**: kompakte Kopfzeile und 44-px-Schaltflächen.
- Die Vorschau zeigt ein Bild, wenn der Browser PDFs nicht in der Seite anzeigen kann (Chrome auf Android).
- Der Admin-Bereich erfasst den **Bildschirmtyp** (Klasse, Größe, Familie), ohne Persönliches zu speichern.
- Der Dienst ruft sich alle 10 Minuten selbst auf, um nicht einzuschlafen.

## 3.8.0 — 2026-11-08

### Neu
- **Admin-Bereich** (nur für den Betreiber, mit Passwort) mit Diagrammen und Erklärungen zu System und Nutzung: nur Summen, nie personenbezogene Daten.

## 3.7.0 — 2026-11-08

### Neu
- **SEO**: Titel, Beschreibung und Text je Seite, `robots.txt`, `sitemap.xml` und ein echtes 404 für nicht vorhandene Seiten.

## 3.6.0 — 2026-11-08

### Verbessert
- Die Website liefert **eine einzige JavaScript-Datei**, verschleiert und vorkomprimiert: Das Übertragene ist deutlich kleiner als zuvor.

## 3.5.0 — 2026-11-08

### Neu
- Design **Matrix Gamer**: Regen grüner Zeichen und Neonglühen.

## 3.4.0 — 2026-11-08

### Verbessert
- Die Stile wechseln zu **Sass** und erscheinen als **ein einziges CSS**. Der Seitenaufbau ist in jedem Design gleich: Ein Design ändert nur Farben und Formatierung.

## 3.3.0 — 2026-11-07

### Neu
- **Designs**: Premiado (das neue Standardaussehen) und sieben weitere (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala und Natal), jeweils hell und dunkel.
- Neues App-Symbol.
