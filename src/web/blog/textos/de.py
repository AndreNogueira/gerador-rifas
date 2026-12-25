ARTIGOS = {
    "passos": {
        "titulo": "Nummerierte Tombola-Lose in 4 Schritten erstellen",
        "resumo": "Kompletter Leitfaden zum Generator: Vorlage hochladen, Nummern wählen, PDF erstellen, Verkäufe verfolgen und den Gewinner ziehen, ganz ohne Konto.",
        "seccoes": [
            {"titulo": "Bevor Sie anfangen", "paragrafos": [
                "Eine Tombola besteht aus drei Aufgaben: die Lose herstellen, wissen, wer welche Nummer hat, und den Gewinner ohne Streit ziehen. Dieser Artikel folgt dieser Reihenfolge, mit einem Beispiel, das Sie übernehmen können: Ein Verein braucht 1000 Lose für das Sommerfest.",
                "Sie brauchen einen Computer oder ein Telefon mit Browser. Ein Konto ist nicht nötig. Die Genehmigung für eine Tombola erfragen Sie bei der örtlichen Behörde, denn die Regeln unterscheiden sich von Land zu Land. Prüfen Sie das, bevor Sie das erste Los verkaufen.",
                "Wenn Sie Ihren eigenen Entwurf verwenden, bereiten Sie zwei Dateien vor: die Vorlage des Loses als PDF und eine zweite Datei mit den Ziffern von 0 bis 9 in derselben Schrift. Wenn Sie keinen Entwurf haben, finden Sie auf der Website {desenhos} fertige Vorlagen.",
            ]},
            {"titulo": "Schritt 1: die Vorlage des Loses", "paragrafos": [
                "Öffnen Sie die Seite {criar:zum Erstellen der Tombolas}. Schreiben Sie in Canva oder einem anderen Programm die Beispielnummer 0001 auf den Abschnitt und auf den Hauptteil des Loses, und exportieren Sie das Ganze als PDF. Die Nummer muss Text sein, kein Bild. Verwendet wird nur die erste Seite.",
                "Sie können ein einzelnes Los oder einen bereits gesetzten Bogen mit 0001, 0002, 0003 und so weiter hochladen. Hat die Vorlage nur ein Los, füllt der Generator den Bogen mit so vielen Kopien, wie hineinpassen, und zeigt die Felder {t:lay_papel}, {t:lay_margem} und {t:lay_por_folha} an. Passen mehr als 24 Lose hinauf, warnt er, dass sie klein und schwer zu schneiden sind.",
                "Ohne eigenen Entwurf haben Sie in diesem Schritt zwei Möglichkeiten: die Galerie mit {modelos:fertigen Vorlagen} oder den {editor}. In beiden Fällen sind die Ziffern schon vorbereitet, und Schritt 2 entfällt.",
            ]},
            {"titulo": "Schritt 2: die Schrift der Nummern", "paragrafos": [
                "Der Generator schreibt die Nummern in derselben Schrift wie Ihr Entwurf, daher muss er alle zehn Ziffern sehen. Am besten ist ein PDF mit dem Text 0123456789 in derselben Schrift und Stärke, weil das Ergebnis bei jeder Größe scharf bleibt. Auch ein PNG oder JPG funktioniert, mit den Ziffern in einer Reihe und einem kleinen Abstand dazwischen. Jede Datei darf bis zu {upload_mb} MB groß sein.",
                "Sobald Sie beide Dateien hochgeladen haben, zeigt die Analyse, wie viele Lose sie pro Seite findet und welche Beispielnummern sie gelesen hat. Findet sie die 0001 nicht, prüfen Sie im Entwurf, ob die Nummer als Text vorliegt.",
            ]},
            {"titulo": "Schritt 3: die Nummern", "paragrafos": [
                "Im Beispiel des Vereins geben Sie 1 bei {t:de} und 1000 bei {t:ate} ein. Das Feld {t:algarismos} legt die Stellenzahl fest: Bei 4 lautet das erste Los 0001. Wenn Sie getrennte Blöcke verkaufen möchten, tragen Sie ein Präfix in {t:web_prefixos} ein: A- ergibt A-0001. Bei A- und B- wiederholt jede Serie den Bereich und erhält eigene PDFs. Unter {t:web_saltar} können Sie Nummern auslassen, zum Beispiel 13, 100-110.",
                "Wenn Sie die Bögen mit einer Schneidemaschine trennen, aktivieren Sie {t:web_marcas}. Tragen Sie den Preis bei {t:web_preco_cada} ein, zeigt die Website, was die Tombola einbringt, wenn alles verkauft wird. Bei 1000 Losen zu 2 Euro sind das 2000 Euro, bevor die Kosten abgezogen werden.",
                "Das Ergebnis können Sie auf zwei Arten erhalten. {t:modo_varios} teilt die Arbeit in Dateien mit einer höchstens zulässigen Anzahl an Nummern auf, die ein Vielfaches der Lose pro Bogen sein muss. {t:modo_unico} fasst alles in einer einzigen Datei zusammen.",
            ]},
            {"titulo": "Schritt 4: erstellen und drucken", "paragrafos": [
                "Geben Sie den {t:nome_ficheiros} ein, der Pflicht ist. Klicken Sie auf {t:previa}, um den ersten Bogen mit echten Nummern zu sehen und Schrift, Größe und Position zu prüfen. Klicken Sie danach auf {t:gerar}. Jedes PDF wird am Ende geprüft, Seiten und Nummern.",
                "Bei einer einzigen Datei wird ein PDF heruntergeladen. Bei mehreren Dateien wird ein ZIP mit allen geladen. Die Namen folgen Ihrer Eingabe, mit dem Bereich, etwa „Sommerfest - 0001 - 0300.pdf“. Wählen Sie beim Drucken „Tatsächliche Größe“ oder 100 %, niemals „An Seite anpassen“, sonst ändern die Lose ihre Größe.",
            ]},
            {"titulo": "Verkäufe im Blick behalten", "paragrafos": [
                "Das Nummerieren ist nur die halbe Arbeit. {t:web_exportar_csv} liefert eine Datei, die sich in Excel oder Calc öffnen lässt, mit einer Zeile pro Los und leeren Spalten für Name, Kontakt und Bezahlung. {t:web_folha_controlo} bietet dasselbe als PDF, zum Ausdrucken und Ausfüllen von Hand an einem Stand ohne Computer.",
                "Der Button {t:web_copiar_ligacao} kopiert eine Adresse mit den Nummern und Optionen, die Sie gewählt haben. Sie enthält weder Ihre Vorlage noch die Ziffern: Wer sie öffnet, muss die Dateien hochladen. Das ist praktisch, um Einstellungen an einen Kollegen weiterzugeben oder um sie nicht erneut eingeben zu müssen.",
            ]},
            {"titulo": "Die Ziehung und die anderen Hilfsmittel", "paragrafos": [
                "Nach dem Verkaufsende nutzen Sie die Seite der {sorteio:Ziehung}. Tragen Sie die erste und die letzte Nummer ein, entfernen Sie die nicht verkauften und verwenden Sie einen öffentlichen Code, den niemand kontrolliert. Jeder kann die Berechnung wiederholen und das Ergebnis bestätigen.",
                "Rund um die Tombola gibt es weitere Hilfsmittel: den {calculadora} zur Preisfestlegung, das {cartaz} zur Ankündigung, den {precario} für den Essensstand und den {calendario}. Die Website ist in {n_linguas} Sprachen verfügbar. Wenn Sie lieber mit Bildern lernen, folgen Sie der {tutorial:Schritt-für-Schritt-Anleitung}.",
            ]},
            {"titulo": "Checkliste für den Druckertag", "paragrafos": ["Bevor Sie alles an den Drucker schicken, nehmen Sie sich fünf Minuten für Folgendes Zeit:"], "lista": [
                "Genehmigung oder Anmeldung bestätigt, falls erforderlich.",
                "Ziehungsdatum, Preise und Kontakt auf dem Los sichtbar.",
                "Vorschau geprüft, mit den Ziffern in der richtigen Schrift.",
                "Ein Probebogen mit 100 % gedruckt und mit dem Lineal gemessen.",
                "CSV-Liste oder Kontrollblatt heruntergeladen.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Ein Tombola-Los ohne Software gestalten",
        "resumo": "Kein Canva? Gestalten Sie Ihr Los im Editor der Website: Texte, Formen, Abschnitt und Nummer. Starten Sie leer oder mit Beispiel und drucken Sie.",
        "seccoes": [
            {"titulo": "Wann der Editor die richtige Wahl ist", "paragrafos": [
                "Der {editor} ist für alle gedacht, die in wenigen Tagen ein Los brauchen und kein Grafikprogramm lernen möchten. Sie arbeiten im Browser, mit Maus oder Finger, und das Ergebnis wird direkt als Ihre Vorlage an den Generator übergeben.",
                "Wenn Sie schon einen Canva-Entwurf haben, der Ihnen gefällt, brauchen Sie den Editor nicht: Exportieren Sie ihn als PDF und laden Sie ihn hoch. Wenn Sie nur Titel und Preise in ein fertiges Layout eintragen möchten, ist die Galerie mit {modelos:fertigen Vorlagen} schneller. Der Editor liegt dazwischen: Sie setzen jedes Element, wohin Sie möchten, und müssen nichts installieren.",
            ]},
            {"titulo": "Leer starten oder mit einem Beispiel", "paragrafos": [
                "Der Button {t:web_editor_modelo} zeigt ein vollständiges Los auf dem Bildschirm: Name und Ort des Vereins, Titel, zwei Preise, das Ziehungsdatum, die Nummer an ihrem Platz und einen Abschnitt für den Verkäufer. Es sind Beispieltexte, die Sie ersetzen. Bei den meisten Tombolas ist es einfacher, dieses Beispiel zu ändern, als bei null anzufangen.",
                "Wenn Sie lieber leer anfangen, gibt es nur wenige Bausteine, und die reichen:",
            ], "lista": [
                "{t:web_editor_texto}, mit Größe, Farbe, Fettdruck und Ausrichtung.",
                "{t:web_editor_retangulo}, für Rahmen und farbige Streifen.",
                "{t:web_editor_linha}, zum Beispiel um die Stelle zu markieren, an der der Abschnitt abgerissen wird.",
                "{t:web_editor_numero}, die Beispielnummer, die der Generator ersetzen wird.",
                "{t:web_editor_imagem}, für ein Logo als PNG oder JPG bis 1 MB.",
            ]},
            {"titulo": "Die Nummer und der Abschnitt", "paragrafos": [
                "Eine Regel ist wichtig: Die Nummer 0001 erscheint einmal, oder zweimal, wenn das Los einen Abschnitt hat. Mit Abschnitt steht dieselbe Nummer auf beiden Seiten: Eine bleibt beim Verkäufer, die andere geht mit dem Käufer mit. Am Ziehungstag klärt genau das Zweifel.",
                "Andere Texte dürfen keine Folgen wie 0123 enthalten, sonst hält der Generator sie für die Losnummer. Datumsangaben sind kein Problem. Bei einer Telefonnummer wird eine einzelne Gruppe mit einer Null am Anfang, etwa die 000 in „0171 000 123“, abgelehnt: Schreiben Sie die Nummer ohne Leerzeichen.",
            ]},
            {"titulo": "Die Elemente anordnen", "paragrafos": [
                "Ziehen Sie jedes Element an seinen Platz. Liegt etwas hinter einem Rechteck, verwenden Sie {t:web_editor_frente}. Um eine Preiszeile zu wiederholen, nutzen Sie {t:web_editor_duplicar} und ändern nur den Text. Bei einem Fehler gibt es {t:web_editor_desfazer} und {t:web_editor_refazer}. Außerdem können Sie die Hintergrundfarbe wählen, einen Text um 90 Grad drehen (praktisch auf einem schmalen Abschnitt) und die Größe des Loses ändern.",
                "Ein praktischer Tipp: wenige Farben und große Schrift. Ein Tombola-Los wird in der Hand gelesen, oft in Eile. Machen Sie den Hauptpreis auffällig, sorgen Sie für ein gut sichtbares Datum und lassen Sie rund um die Nummer Platz.",
            ]},
            {"titulo": "Übergabe an den Generator", "paragrafos": [
                "Wenn Sie zufrieden sind, drücken Sie {t:web_galeria_usar}. Das Layout wird zu Ihrer Vorlage, die Ziffern sind vorbereitet, und es bleibt nur noch, {criar:die Nummern zu wählen}. Ab dann ist es wie bei jeder anderen Tombola: Bereich, optionales Präfix, Schnittmarken, Vorschau und PDF.",
                "Nehmen wir an, eine Klasse möchte 200 Lose. Sie gestalten das Los mit Abschnitt, wählen 1 bis 200, prüfen den Bogen in der Vorschau und erstellen. Passen 5 Lose auf einen Bogen, drucken Sie 40 Bögen. Passen 8, drucken Sie 25.",
                "Bevor Sie alles drucken, drucken Sie den ersten Bogen mit 100 %, schneiden ein Los aus und prüfen, ob die Größe stimmt und der kleine Text lesbar ist. Dann ist es Zeit, zum Editor zurückzukehren, nicht erst nachdem Sie alle 40 Bögen geschnitten haben.",
            ]},
            {"titulo": "Was auf ein Los gehört", "paragrafos": [
                "Der Editor schreibt Ihnen nichts vor. Es lohnt sich also, beim Gestalten eine Liste griffbereit zu haben. Auf dem Teil, den der Käufer mitnimmt, gehören der Veranstalter, der Titel der Tombola, der Preis, die Gewinne, Datum, Uhrzeit und Ort der Ziehung sowie die Nummer. Hat die Genehmigung eine Nummer, drucken Sie sie ebenfalls; fragen Sie bei der örtlichen Behörde nach, was das Los angeben muss.",
                "Auf dem Abschnitt sind die Nummer und ein freier Platz für Name und Kontakt des Käufers, den man von Hand einträgt, das Wichtigste. Zeichnen Sie dafür zwei lange Linien. Lassen Sie zwischen den Texten und dem Rand einen Abstand, damit ein etwas schiefer Schnitt keine Buchstaben abschneidet.",
            ]},
            {"titulo": "Den Entwurf für später aufbewahren", "paragrafos": [
                "Wo der Dienst es zulässt, kopiert der Button {t:web_editor_partilhar} einen Link zu Ihrem Entwurf. Er bleibt 90 Tage gespeichert, ohne die Bilder, und jeder mit dem Link kann ihn öffnen. Schreiben Sie darin also keine persönlichen Daten. Es ist eine gute Möglichkeit, einen Kollegen um eine Korrekturlesung zu bitten.",
                "Bei einer großen Auflage lesen Sie außerdem den {graficas:Leitfaden zum Druck in einer Druckerei}: Ein paar Prüfungen von Rändern und Schnitt können einen Nachdruck ersparen.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Fertige Tombola-Vorlagen, ganz ohne Canva",
        "resumo": "{desenhos} Losentwürfe mit Abschnitt warten im Generator. Wählen Sie einen, tragen Sie Titel, Preise und Datum ein und drucken Sie das nummerierte PDF.",
        "seccoes": [
            {"titulo": "Ein fertiger Entwurf, nichts zu exportieren", "paragrafos": [
                "Ein Los von null zu gestalten kostet Zeit, und einen passenden Abschnitt zu treffen, kostet noch mehr. Deshalb enthält der Generator {desenhos} Originalentwürfe, die schon Abschnitt und Nummer an der richtigen Stelle haben. Sie brauchen kein Canva, kein exportiertes PDF und keine Ziffern-Datei: Die Galerie erledigt das.",
                "Es gibt Entwürfe für Weihnachten, Ostern, Karneval, Sommerfeste und die Weinlese, andere für Schulen, Feuerwehr und Fußball und einige neutralere wie Gala oder Minimalista. Alle sehen Sie auf der Seite der {modelos:Tombola-Vorlagen}.",
            ]},
            {"titulo": "Die Galerie öffnen und auswählen", "paragrafos": [
                "Auf der Seite {criar:zum Erstellen der Tombolas} drücken Sie {t:web_galeria}. Sehen Sie sich die Entwürfe an und wählen Sie den, der zum Anlass passt. Denken Sie auch an Ihren Drucker: Helle Hintergründe verbrauchen weniger Tinte, und bei Schwarzweißdruck hält sich ein kontrastreicher Entwurf besser.",
            ]},
            {"titulo": "Ihre Angaben eintragen", "paragrafos": ["Jeder Entwurf verlangt nur wenige Angaben:"], "lista": [
                "{t:web_galeria_titulo}: zum Beispiel „Weihnachtstombola“.",
                "{t:web_galeria_organizacao}: der Verein, die Klasse oder die Gemeinde.",
                "{t:web_galeria_premios}: 3 bis 10 Felder, je nachdem, was Sie bei {t:web_galeria_n_premios} wählen.",
                "{t:web_galeria_data}: im Kalender gewählt oder von Hand eingetragen.",
                "Der Losspreis und die Nummer der Genehmigung, falls Sie sie gedruckt haben möchten.",
            ]},
            {"titulo": "Datum, Preise und Schrift", "paragrafos": [
                "Das Datum kann im Format Ihrer Sprache erscheinen, mit einem Text davor wie „Ziehung am“. Alle Preise haben dieselbe Schriftgröße, die kleiner wird, wenn es viele oder lange sind. Schreiben Sie deshalb kurz: „Weihnachtskorb“ liest sich besser als ein ganzer Satz. Die Texte dürfen in lateinischer, griechischer oder kyrillischer Schrift stehen, ebenso in Chinesisch, Japanisch oder Koreanisch. Bei Hindi, Arabisch oder Hebräisch erscheint eine Warnung, weil die Entwürfe diese Zeichen nicht enthalten.",
                "Die Nummer der Genehmigung ist optional und wird klein gedruckt. Die Website prüft sie nicht: Fragen Sie bei der örtlichen Behörde nach, was das Los angeben muss.",
            ]},
            {"titulo": "Wie viele Lose pro Bogen", "paragrafos": [
                "Bei {t:web_galeria_tamanho} stehen drei Möglichkeiten zur Wahl. Bei 5 pro DIN-A4-Bogen misst jedes Los etwa 189 × 54 mm, groß genug, um einen Namen auf den Abschnitt zu schreiben. Bei 8 sind es etwa 98 × 70 mm und bei 10 etwa 98 × 56 mm, was Papier spart.",
                "Für 500 Lose ergibt das: bei 5 pro Bogen 100 Bögen, bei 8 sind es 63 und bei 10 sind es 50. Bei einer kleinen Tombola macht der Unterschied wenig aus, bei einer großen lohnt es sich, darüber nachzudenken.",
                "Ein Detail, wenn Sie 8 pro Bogen wählen: Die höchstens zulässige Nummernanzahl pro Datei muss ein Vielfaches von 8 sein, und der übliche Wert 300 ist keines. Die Website warnt davor und schlägt 296 vor.",
            ]},
            {"titulo": "Vom Entwurf zum PDF", "paragrafos": [
                "Prüfen Sie die Vorschau und drücken Sie, wenn alles stimmt, auf {t:web_galeria_usar}. Der Entwurf wird zu Ihrem Los, genau so, als hätten Sie ein eigenes PDF hochgeladen. Danach wählen Sie {t:de} und {t:ate}, ein Präfix, wenn Sie in Blöcken verkaufen, {t:web_marcas}, wenn Sie von Hand schneiden, den Dateinamen und {t:gerar}.",
                "Wenn Sie die Textfelder leer lassen, fragt die Website, ob Sie den Beispieltext verwenden möchten. Lesen Sie diese Frage genau: Niemand möchte 500 Lose mit erfundenen Preisen drucken.",
                "Drucken Sie mit „Tatsächliche Größe“ oder 100 %. Für Lose, die in der Tasche getragen werden, hält Papier mit 160 g/m² besser als normales Papier; prüfen Sie, was Ihr Drucker verarbeitet.",
            ]},
            {"titulo": "Ein Beispiel von Anfang bis Ende", "paragrafos": [
                "Das Komitee eines Straßenfestes möchte 400 Lose zu 1 Euro verkaufen, mit einem Präsentkorb, einem Schinken und einer Flasche Wein als Preisen. Es öffnet die Galerie, wählt Arraial, trägt Titel und Name des Komitees, die drei Preise, das Datum des letzten Festtages und den Preis ein. Es entscheidet sich für 5 Lose pro Bogen.",
                "Nach der Übernahme des Entwurfs fordert es die Nummern 1 bis 400 an, aktiviert die Schnittmarken und benennt die Dateien „Arraial“. Heraus kommen 80 Bögen in zwei PDFs, das erste mit 300 Nummern, das zweite mit 100, in einem ZIP. Es druckt, schneidet jeweils einen Bogen und gibt jedem Verkäufer einen Block mit 20 Losen, wobei auf dem Kontrollblatt vermerkt wird, wer welchen Block hat.",
            ]},
            {"titulo": "Wenn die Galerie nicht reicht", "paragrafos": [
                "Die fertigen Entwürfe erlauben, den Text, die Farbe der Nummern und ein Logo zu ändern, aber die Elemente nicht zu verschieben. Wenn Sie das brauchen, nutzen Sie den {editor}, um Ihr eigenes Los zu gestalten, oder gestalten Sie es im Programm Ihrer Wahl und laden das PDF hoch.",
                "Sind die Lose fertig, hilft ein {cartaz} mit denselben Preisen und demselben Datum beim Verkauf.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Tausende Tombola-Lose nummerieren, ohne Seiten zu kopieren",
        "resumo": "So nummerieren Sie 5000 Lose oder mehr: getrennte Dateien, Bogenzahlen, Serien für Verkäufer, Schnitt, Verkaufskontrolle und Druckerei.",
        "seccoes": [
            {"titulo": "Das Problem großer Tombolas", "paragrafos": [
                "Bei fünfzig Losen kann man die Nummern noch von Hand schreiben. Bei 5000 kostet es Stunden, Seiten in einem Grafikprogramm zu duplizieren und Nummer für Nummer zu ändern, und eine einzige Unachtsamkeit reicht für zwei identische Lose. Am Ziehungstag sind zwei Besitzer für dieselbe Nummer das Schlimmste, was passieren kann.",
                "Der Generator macht es umgekehrt: Er zeichnet das Los einmal und schreibt jede Nummer an ihren Platz. Er verarbeitet bis zu {max_numeros} Nummern pro Anfrage.",
            ]},
            {"titulo": "Den Auftrag vorbereiten", "paragrafos": [
                "Auf der Seite {criar:zum Erstellen der Tombolas} laden Sie die Vorlage als PDF und die Ziffern-Datei hoch oder wählen einen Entwurf aus der Galerie. Tragen Sie danach 1 bei {t:de} und 5000 bei {t:ate} ein. Prüfen Sie {t:algarismos}: Bei 4 beginnt das erste Los mit 0001 und das letzte endet mit 5000. Wenn Sie auf jedem Los fünf Stellen möchten, tragen Sie 5 ein.",
                "Vor dem Erstellen nennt die Zusammenfassung unter den Feldern, wie viele Nummern, PDFs und Bögen entstehen. Das ist der richtige Ort, um eine zusätzliche Null zu entdecken.",
            ]},
            {"titulo": "Wie viele Bögen und Dateien", "paragrafos": [
                "Die Anzahl der Bögen hängt davon ab, wie viele Lose auf jeden passen. Für 5000 Lose:",
            ], "lista": [
                "5 pro Bogen: 1000 Bögen.",
                "8 pro Bogen: 625 Bögen.",
                "10 pro Bogen: 500 Bögen.",
            ]},
            {"titulo": "Warum mehrere PDFs entstehen", "paragrafos": [
                "Standardmäßig ist {t:modo_varios} gewählt, mit höchstens 300 Nummern pro Datei. Bei 5000 Losen und 5 pro Bogen entstehen 17 Dateien: sechzehn mit 300 Nummern und eine letzte mit den letzten 200, von 4801 bis 5000. Die Nummerierung läuft von einer Datei zur nächsten weiter, und alles wird in einem ZIP geladen.",
                "Kleine Dateien sind praktisch: Geben Sie jedem Helfer eine, drucken Sie nur die erneut, bei der die Maschine gestreikt hat, und öffnen Sie jede ohne Wartezeit. Wenn die Druckerei ein einziges Dokument bevorzugt, wählen Sie {t:modo_unico}. Die Höchstzahl pro Datei muss ein Vielfaches der Lose pro Bogen sein; wenn nicht, sagt die Website es Ihnen und schlägt einen Wert vor.",
                "Zur Dauer: In unseren Messungen mit dem aktuellen Hosting waren 5000 Nummern in etwa zehn Sekunden fertig. Es kann länger dauern, weil der Server jeweils nur eine Erstellung bearbeitet und vielleicht jemand vor Ihnen dran ist.",
            ]},
            {"titulo": "Serien für mehrere Verkäufer", "paragrafos": [
                "Schreiben Sie bei {t:web_prefixos} zum Beispiel A-, B-, C-. Jede Serie wiederholt den Bereich und hat eigene PDFs: A-0001, B-0001, C-0001. Achten Sie auf die Rechnung: Drei Serien von 1 bis 1000 ergeben 3000 Lose. Das Präfix erlaubt Buchstaben, Leerzeichen, Punkt, Bindestrich und Schrägstrich, bis zu 6 Zeichen, ohne Ziffern.",
                "Wenn Sie eine durchgehende Nummerierung bevorzugen, lassen Sie das Präfix weg und verteilen Bereiche: 1 bis 100 an eine Person, 101 bis 200 an die nächste. Die Ziehung wird danach einfacher.",
            ]},
            {"titulo": "Schneiden, ohne zu vermischen", "paragrafos": [
                "Aktivieren Sie {t:web_marcas}, wenn Ihre Vorlage nur ein Los umfasst: Der Generator rückt die Lose auseinander und zeichnet kurze Striche an den Rändern für die Schneidemaschine. Es braucht mindestens 3 mm Rand.",
                "Die Nummern folgen der Leserichtung jedes Bogens: Der erste enthält 0001 bis 0005, der zweite 0006 bis 0010. Schneiden Sie einen ganzen Stapel auf einmal, hat jeder Haufen Nummern im Fünferabstand. Für aufeinanderfolgende Blöcke schneiden Sie einen Bogen nach dem anderen oder planen Zeit ein, um die Stapel wieder in die richtige Reihenfolge zu bringen.",
            ]},
            {"titulo": "Ein Probebogen spart ein ganzes Ries", "paragrafos": [
                "Bevor Sie hunderte Bögen drucken, drucken Sie den ersten und den letzten. Messen Sie ein Los, schneiden Sie es aus, lesen Sie die Nummer auf dem Abschnitt und auf dem Hauptteil und prüfen Sie, ob der Drucker am Rand etwas abgeschnitten hat. Bestätigen Sie außerdem, dass die letzte Datei bei der gewünschten Nummer endet.",
                "Bewahren Sie das ZIP bis zur Ziehung auf. Wird ein Stapel nass oder geht er verloren, drucken Sie nur die Datei dieses Bereichs neu, ohne alles erneut zu erstellen und ohne doppelte Nummern zu erzeugen.",
            ]},
            {"titulo": "Kontrollieren und an die Druckerei geben", "paragrafos": [
                "Laden Sie die Liste mit {t:web_exportar_csv} und das {t:web_folha_controlo} herunter, das 36 Lose pro Seite enthält. Bei Serien und übersprungenen Nummern folgen beide derselben Anfrage.",
                "Für eine Druckerei erstellt der Button {t:web_ficha_descarregar} eine Auftragszusammenfassung zum Ausfüllen und Mitsenden mit den PDFs. Die Nummerierung ist bereits enthalten: Teilen Sie mit, dass nicht erneut nummeriert werden soll. Bitten Sie um einen Probedruck und prüfen Sie, ob mit 100 % gedruckt wird.",
                "Wer viele Sätze aus einem eigenen Programm erzeugt, kann die {api:öffentliche API} nutzen.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Tombolas mit dem Logo und den Farben Ihres Vereins",
        "resumo": "Logo auf jedem Los, andere Farbe für die Nummern und Serien in eigener Farbe. Funktioniert mit Vorlagen aus Canva, der Galerie oder dem Editor.",
        "seccoes": [
            {"titulo": "Warum sich das lohnt", "paragrafos": [
                "In einer kleinen Stadt können in derselben Woche drei Tombolas laufen. Ein Los mit dem Wappen des Vereins und den Hausfarben erkennt man, bevor man die Nummer liest, und es schafft mehr Vertrauen bei Käufern.",
                "Dafür müssen Sie den Entwurf nicht neu machen. Der Generator legt Farbe und Logo über die Vorlage, die Sie schon haben, ohne die Position der Nummern zu verschieben. Die Vorlage kann aus Canva, aus der Galerie oder aus dem {editor} stammen.",
            ]},
            {"titulo": "Die Farbe der Nummern", "paragrafos": [
                "Beim Schritt der Nummern gibt es das Feld {t:web_cor_numeros}. Wählen Sie eine Farbe, und alle Nummern erscheinen in dieser Farbe statt in der ursprünglichen. Das funktioniert mit jeder Vorlage, auch mit bereits gesetzten Bögen.",
                "Wählen Sie einen dunklen Farbton. Gelb oder helles Orange auf weißem Grund sind schlecht lesbar, besonders abends bei einer Feier. Ist die Vereinsfarbe hell, verwenden Sie sie im Entwurf und lassen Sie die Nummern dunkel.",
            ]},
            {"titulo": "Das Logo", "paragrafos": [
                "Das Feld {t:web_logotipo} erscheint, wenn die Vorlage nur ein Los umfasst, das auf dem Bogen wiederholt wird. Das trifft auf die Entwürfe der Galerie, auf den Editor und auf viele Canva-Vorlagen zu. Es akzeptiert PNG oder JPG bis 2 MB, und das PNG behält die Transparenz, sodass ein Wappen ohne Hintergrund besser aussieht.",
                "Unter {t:web_logo_posicao} sucht die Option {t:web_precario_auto} eine Stelle, an der das Wappen die Nummer nicht verdeckt; alternativ wählen Sie eine Ecke. Stellen Sie die Größe unter {t:web_logo_tamanho} ein, zwischen 10 % und 40 % der Losehöhe. Das Logo erscheint auf allen Losen, nicht nur auf dem ersten.",
                "Wenn Ihr PDF bereits mehrere Lose pro Seite enthält, erscheint das Feld nicht. Setzen Sie in diesem Fall das Wappen vor dem Export in den Entwurf oder exportieren Sie ein einzelnes Los und lassen den Generator den Bogen zusammenstellen.",
            ]},
            {"titulo": "Eine Farbe pro Serie", "paragrafos": [
                "Wenn Sie verschiedene Blöcke verkaufen, tragen Sie die Präfixe bei {t:web_prefixos} ein, zum Beispiel A- und B-, und aktivieren Sie {t:web_cor_serie}. Jede Serie erhält ihre Farbe im Präfix und in den Ziffern. In diesem Fall setzt sich die Farbe der Serie gegenüber der Farbe der Nummern durch.",
                "Das ist nützlich, um Lose für Erwachsene und Kinder, zwei Abteilungen des Vereins oder zwei Ziehungen am selben Tag zu unterscheiden. Wer am Stand sitzt, sieht sofort, zu welcher Serie der Abschnitt in der Hand gehört.",
            ]},
            {"titulo": "Vor dem Drucken ansehen", "paragrafos": [
                "Drücken Sie nach jeder Änderung auf {t:previa}. Prüfen Sie, dass das Wappen weder die Nummer noch den Preis oder das Datum verdeckt. Verdeckt es eine Nummer, warnt die Website; wechseln Sie die Ecke oder verkleinern Sie es. Ein kleines Bild, das vergrößert wird, wird auf Papier unscharf. Verwenden Sie deshalb die Originaldatei und keinen Screenshot aus einem sozialen Netzwerk.",
                "Wenn Sie in Schwarzweiß drucken, bedenken Sie das Ergebnis: Zwei verschiedene Farben können denselben Grauton ergeben. Verlassen Sie sich in diesem Fall für die Unterscheidung der Serien auf das Präfix, nicht auf die Farbe.",
            ]},
            {"titulo": "Drei Beispiele", "paragrafos": [
                "Ein Fußballverein mit blauen Trikots wählt einen hellen Entwurf aus der Galerie, dunkelblaue Nummern und das Wappen in der oberen rechten Ecke. Das sind 800 Lose, 160 Bögen zu 5 pro Bogen, alle im gleichen Look.",
                "Eine Schule verkauft Lose für ihr Fest und für die Abschlussfahrt. Sie verwendet dieselbe Vorlage, die Präfixe F- und P-, eine Farbe pro Serie und das Logo des Elternvereins. Am Stand verwechselt niemand die Blöcke, und das Geld jeder Aktion wird getrennt gezählt.",
                "Eine Gemeinde hat den Entwurf bereits in Canva fertig, mit dem Kirchenfenster. Sie möchte am Entwurf nichts ändern und wählt nur ein dunkles Rot für die Nummern, passend zum Titel, und erstellt.",
            ]},
            {"titulo": "Was gespeichert bleibt", "paragrafos": [
                "Das Logo dient dem Erstellen und folgt den Regeln der übrigen Dateien der Sitzung: Es verlässt den Server mit {t:limpar} oder nach {min} Minuten ohne Aktivität. Der kopierte Link enthält die gewählte Farbe, aber niemals das Logo.",
                "Außerdem gibt es ein optionales Kästchen, {t:web_assinatura}, das standardmäßig deaktiviert ist. Wenn Sie ein Los nur mit dem Namen des Vereins möchten, lassen Sie es so.",
                "Um die Tombola mit demselben Bild anzukündigen, erstellen Sie ein {cartaz} und verwenden dort ebenfalls das Wappen, damit die Leute es sofort wiedererkennen. Danach {criar:erstellen Sie die Lose}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Welchen Preis für die Tombola? Rechnen Sie vorher nach",
        "resumo": "Berechnen Sie Einnahmen, Gewinn und die nötigen Verkäufe, um die Kosten zu decken, bevor Sie drucken. Mit Beispielen und Puffer für nicht verkaufte Lose.",
        "seccoes": [
            {"titulo": "Die Frage, die man überspringt", "paragrafos": [
                "Man wählt einen Preis aus, sagt „Wir verkaufen zu 2 Euro“, und druckt die Lose. Erst am Ende stellt sich heraus, dass fast alle verkauft werden mussten, um den Preis zu bezahlen. Der {calculadora} antwortet vorher: Wie viele Lose müssen Sie verkaufen, um keinen Verlust zu machen, und was bleibt, wenn alles gut läuft?",
                "Alles wird in Ihrem Browser berechnet. Keiner dieser Werte wird an den Server gesendet, und Sie können die Währung wählen.",
            ]},
            {"titulo": "Was Sie eintragen", "paragrafos": [
                "Es gibt fünf Felder:",
            ], "lista": [
                "{t:web_calc_custo_premios}: was Sie für die Preise bezahlen. Gespendete Preise zählen als null.",
                "{t:web_calc_outros_custos}: Druck, Papier, Genehmigung, Standmiete.",
                "{t:web_calc_preco_bilhete}: der Preis, den Sie verlangen möchten.",
                "{t:web_calc_n_bilhetes}: wie viele Sie zum Verkauf anbieten.",
                "{t:web_calc_percentagem}: welchen Anteil Sie voraussichtlich verkaufen.",
            ]},
            {"titulo": "Ein Beispiel mit Zahlen", "paragrafos": [
                "Ein Verein gibt 250 Euro für Preise und 50 Euro für Druck und Genehmigung aus. Er plant 500 Lose zu 2 Euro. Die Kosten betragen 300 Euro. Werden alle verkauft, sind die Einnahmen 1000 Euro und der Gewinn 700 Euro. Schon 150 Lose decken die Kosten.",
                "Nun die vorsichtige Variante. Bei 70 % verkauften Losen sind es 350 Lose, 700 Euro Einnahmen und 400 Euro Gewinn. Mit dieser Zahl sollten Sie rechnen, wenn Sie etwas versprechen, etwa neue Trikots oder eine Fahrt. Alles darüber ist ein Bonus.",
            ]},
            {"titulo": "Wenn die Rechnung nicht aufgeht", "paragrafos": [
                "Ein anderes Beispiel: 600 Euro Preise, 50 Euro sonstige Kosten und 500 Lose zu 1 Euro. Verkauft man alle, kommen 500 Euro herein und 650 Euro gehen hinaus. Der Rechner warnt vor dem Verlust, statt eine negative Zahl unbemerkt durchgehen zu lassen. Um die Kosten zu decken, bräuchte man 650 Lose, mehr als vorhanden sind.",
                "Es gibt drei Auswege: den Preis auf 2 Euro erhöhen (325 Lose reichen), die Preiskosten senken oder die Geschäfte der Umgebung um Spenden bitten. Probieren Sie jede Möglichkeit aus; die Ergebnisse ändern sich, während Sie tippen.",
            ]},
            {"titulo": "Den Preis wählen", "paragrafos": [
                "Der richtige Preis ist der, den die Leute dort ohne langes Nachdenken bezahlen. Ein Euro verkauft sich schnell, braucht aber viele Käufer. Fünf Euro verlangen einen Preis, der etwas hermacht. Denken Sie auch ans Wechselgeld: Runde Preise vermeiden Durcheinander am Stand.",
                "Bei der Anzahl der Lose zählen Sie Verkäufer und Zeit. Zehn Personen, die je 40 Lose verkaufen, ergeben 400, nicht 2000. Zu viel zu drucken kostet Papier und lässt mehr Nummern ohne Besitzer bei der Ziehung.",
            ]},
            {"titulo": "Die Kosten, die man vergisst", "paragrafos": [
                "Rechnungen gehen fast immer zu knapp aus. Denken Sie neben den Preisen an Papier und Tinte oder die Rechnung der Druckerei, an die Genehmigung oder Anmeldung, wenn sie erforderlich ist, und an eventuelle Zahlungsgebühren. Tragen Sie alles unter {t:web_calc_outros_custos} ein.",
                "Ein gespendeter Preis kostet nichts, aber vereinbaren Sie, wer ihn übergibt und bis wann. Platzt die Spende, muss der Verein ihn kaufen; rechnen Sie deshalb eine zweite Variante mit diesem Betrag durch.",
                "Vergleichen Sie vor der Entscheidung auch mehrere Szenarien. Mit den 300 Euro Kosten aus dem Beispiel bleiben bei 500 Losen zu 1 Euro und 70 % Verkauf 50 Euro übrig. Bei 2 Euro und demselben Anteil bleiben 400 Euro. Wenn Sie glauben, zu 2 Euro nur die Hälfte zu verkaufen, bleiben immerhin 200 Euro, also noch viermal so viel.",
            ]},
            {"titulo": "Nach dem Verkauf: das Geld prüfen", "paragrafos": [
                "Auf derselben Seite vergleicht der Abschnitt {t:web_reconciliar_titulo} das abgegebene Geld mit dem erwarteten. Tragen Sie den Preis, die Anzahl der von der Person verkauften Lose und den abgegebenen Betrag ein. Hat sie 40 Lose zu 2 Euro verkauft, erwarten Sie 80 Euro; hat sie 76 Euro abgegeben, fehlen 4 Euro.",
                "Wenn Sie das Verkäufer für Verkäufer bei der Abgabe machen, müssen Sie den Unterschied nicht am Ende suchen, wenn sich niemand mehr erinnert.",
            ]},
            {"titulo": "Vom Rechner zu den Losen", "paragrafos": [
                "Wenn die Zahlen stimmen, bringt Sie der Button zum Erstellen der Lose zum {criar:Generator} mit dem bereits eingetragenen Bereich. Dort sehen Sie, wenn Sie {t:web_preco_cada} ausfüllen, noch einmal, was die Tombola einbringt.",
                "Der Rechner berücksichtigt keine Steuern und kennt die Regeln Ihrer Gemeinde nicht. Bei einer großen Tombola sprechen Sie mit der Person, die die Vereinsbuchhaltung führt, und klären die Genehmigung.",
                "Bewahren Sie die verwendeten Zahlen zusammen mit dem Protokoll oder der Buchhaltung auf. Im nächsten Jahr wissen Sie, was Sie ausgegeben haben, wie viele Lose Sie angeboten und wie viele Sie tatsächlich verkauft haben, und der Prozentsatz ist keine Schätzung mehr. Wenn Sie im ersten Jahr 310 von 500 verkauft haben, beginnen Sie das zweite mit 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "QR-Prüfcode auf jedem Tombola-Los",
        "resumo": "Was der QR-Code des Generators beim Scannen bestätigt, was nicht, wie Sie ihn aktivieren und wie Sie Streit an der Tür und bei der Ziehung vermeiden.",
        "seccoes": [
            {"titulo": "Was es ist", "paragrafos": [
                "Der Generator kann in eine Ecke jedes Loses einen QR-Code setzen. Jeder Code ist verschieden und signiert: Er verbindet Tombola, Serie und Nummer. Wer ihn mit der Handykamera liest, öffnet eine einfache Seite, die zeigt, zu welcher Tombola und zu welcher Nummer er gehört und ob der Code gültig ist.",
                "Wenn jemand eine Nummer erfindet oder den Inhalt des Codes verändert, passt die Signatur nicht mehr, und die Seite meldet, dass der Code ungültig oder verändert ist. Man braucht dafür keine App und kein Spezialgerät.",
            ]},
            {"titulo": "Was er nicht bestätigt", "paragrafos": [
                "Seien Sie allen gegenüber deutlich. Die Seite sagt nicht, dass das Los bezahlt wurde oder dass es gewonnen hat: Das bleibt Sache des Veranstalters. Ein kopiertes oder von jemand anderem nachgemachtes Los zeigt denselben Code, daher entscheidet der QR-Code allein nicht, wer recht hat.",
                "Im Zweifelsfall entscheiden der Abschnitt und die Verkaufsliste: wer diese Nummer hatte, wann bezahlt wurde und an wen. Der QR-Code hilft, die Angaben des Loses zu bestätigen, ersetzt diese Aufzeichnung aber nicht.",
            ]},
            {"titulo": "So aktivieren Sie ihn", "paragrafos": [
                "Wählen Sie im {criar:Tombola-Generator} wie gewohnt Vorlage und Nummern. Wenn die Vorlage nur ein Los umfasst, das auf dem Bogen wiederholt wird, erscheint unter den Optionen das Kästchen {t:web_qr}. Setzen Sie den Haken. Unter {t:web_qr_posicao} hält sich die Option {t:web_precario_auto} von den Nummern fern; Sie können auch eine Ecke wählen und {t:web_qr_tamanho} ändern. Prüfen Sie immer die Vorschau, damit der Code nichts Wichtiges verdeckt.",
                "Er hat eine eigene Grenze: bis zu {max_qr} Nummern pro Anfrage mit QR, weniger als die {max_numeros} ohne. Erscheint das Kästchen nicht, enthält die Vorlage bereits mehrere Lose pro Seite, oder die Option ist auf dem Dienst nicht aktiviert.",
            ]},
            {"titulo": "Die Kennung der Tombola", "paragrafos": [
                "Beim Aktivieren des QR wird das Feld {t:web_qr_id} mit acht Zeichen gefüllt. Sie erscheint auf der Seite, die der Code öffnet, und unterscheidet Ihre Tombola von anderen mit demselben Namen: Es gibt viele „Weihnachtstombolas“.",
                "Veröffentlichen Sie die Kennung auf dem Plakat oder in den Netzwerken des Vereins, damit Käufer vergleichen können. Eine Übereinstimmung zeigt nur, dass es dieselbe Tombola ist, nicht dass das Los echt ist. Behalten Sie die Kennung auch für sich: Um dieselbe Tombola erneut zu drucken, verwenden Sie dieselbe Kennung.",
            ]},
            {"titulo": "Vor dem Druck alles testen", "paragrafos": [
                "Drucken Sie einen Bogen mit 100 % und lesen Sie zwei oder drei Codes mit verschiedenen Handys. Wenn sie schwer zu lesen sind, vergrößern Sie den QR-Code oder verschieben ihn auf eine helle Fläche. Glänzendes Papier und schlechtes Licht erschweren das Lesen.",
                "Prüfen Sie, dass die Nummer auf der Seite dieselbe ist wie auf dem Los. Das dauert eine Minute und fängt zum Beispiel einen alten Bogen ab, der sich unter die neuen gemischt hat.",
            ]},
            {"titulo": "Der Einsatz am Veranstaltungstag", "paragrafos": [
                "Scannen Sie an einer stark besuchten Tür nur die Lose, bei denen Zweifel bestehen, nicht alle. Vergleichen Sie drei Dinge: den Namen der Tombola, die Kennung und die Nummer. Suchen Sie danach die Nummer auf Ihrem Kontrollblatt.",
                "Wenn Sie einen Preis übergeben, verlangen Sie das Los, prüfen den passenden Abschnitt und erst danach den QR-Code. Für die Ziehung selbst gibt es die Seite der {sorteio:Ziehung}. Tauchen zwei Lose mit derselben Nummer auf, entscheiden Sie nach dem Verkaufsregister, nicht danach, wer seinen Code zuerst zeigt.",
            ]},
            {"titulo": "Ohne Verwechslung nachdrucken", "paragrafos": [
                "Manchmal fehlt ein Block, oder der Drucker verdirbt einen Bogen. Erstellen Sie dann nur den fehlenden Bereich neu, mit demselben Dateinamen, denselben Präfixen und derselben Kennung. So sagt die Seite, auf die der Code verweist, dasselbe wie bei den bereits verteilten Losen.",
                "Vernichten Sie die verdorbenen Bögen. Zwei gleiche Lose im Umlauf sind genau der Streit, den man vermeiden wollte, mit oder ohne QR-Code.",
            ]},
            {"titulo": "Brauchen Sie den QR-Code wirklich?", "paragrafos": [
                "Für eine Klassentombola mit 100 Losen, die an Mitschüler und Familie verkauft werden, reicht der Abschnitt völlig. Der QR-Code ist sinnvoller, wenn Lose durch viele Hände gehen, an Unbekannte verkauft werden oder einen wertvollen Preis haben und wenn jemand sie an der Tür kontrolliert.",
                "Wenn Sie ihn verwenden, erklären Sie Ihren Verkäufern, was er tut und was nicht. Ein Satz genügt: Er bestätigt die Angaben des Loses, nicht die Zahlung. So verspricht niemand dem Käufer mehr als das.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Eine Tombola-Ziehung, die jeder nachprüfen kann",
        "resumo": "Wie Sie Losnummern wiederholbar ziehen: öffentlicher Code von drand, nicht verkaufte Nummern, mehrere Preise und ein Link zur Nachprüfung.",
        "seccoes": [
            {"titulo": "Warum Misstrauen entsteht", "paragrafos": [
                "Jemand zieht einen Zettel aus einem Beutel, der Cousin des Kassierers gewinnt, und manche glauben es nicht. Selbst wenn alles ehrlich war, hat niemand, der nicht dabei war, eine Möglichkeit, das zu prüfen. Die Lösung ist nicht, Vertrauen zu verlangen, sondern eine Ziehung durchzuführen, die sich wiederholen lässt.",
                "Die Seite der {sorteio:Ziehung} funktioniert so. Das Ergebnis hängt nur von vier Dingen ab: dem Nummernbereich, den ausgelassenen Nummern, der Anzahl der gezogenen Nummern und einem öffentlichen Code der Ziehung. Mit denselben Angaben kommen immer dieselben Nummern heraus, auf jedem Handy. Die Berechnung läuft im Browser.",
            ]},
            {"titulo": "Der öffentliche Code der Ziehung", "paragrafos": [
                "Wer den Code nach Belieben wählen könnte, könnte mehrere ausprobieren, bis der gewünschte erscheint. Der Code darf deshalb erst nach dem Verkaufsende bekannt werden, und niemand darf ihn kontrollieren können.",
                "Unser Vorschlag ist drand, eine öffentliche Quelle für Zufallszahlen, die in regelmäßigen Abständen einen neuen Wert veröffentlicht. Der Button {t:web_sorteio_drand} schreibt etwas, das mit „drand:“ beginnt, gefolgt von der Rundennummer und ihrem Wert. Der Button verbindet Ihren Browser mit einem externen Dienst, der Ihre IP-Adresse erhält.",
                "Wichtig ist, es vorher anzukündigen: „Die Ziehung verwendet drand am Samstag um 21 Uhr, nach dem Verkaufsende.“ Wenn Sie einen Code von Hand eintragen, muss er etwas sein, das niemand kontrolliert.",
            ]},
            {"titulo": "Schritt für Schritt", "paragrafos": ["Im Beispiel wurden die Nummern 1 bis 500 verkauft, bis auf einige, und es gibt drei Preise."], "lista": [
                "Tragen Sie 1 bei {t:de} und 500 bei {t:ate} ein.",
                "Tragen Sie bei {t:web_sorteio_quantos} 3 ein.",
                "Tragen Sie bei {t:web_saltar} die nicht verkauften Nummern ein, zum Beispiel 13, 100-110.",
                "Zeigen Sie diese Liste den Teilnehmern, bevor Sie den Code abrufen.",
                "Drücken Sie zur angekündigten Uhrzeit auf {t:web_sorteio_drand}.",
                "Drücken Sie auf {t:web_sorteio_sortear} und lesen Sie die Nummern in der Reihenfolge vor, in der sie erscheinen.",
            ]},
            {"titulo": "Ein Preis nach dem anderen", "paragrafos": [
                "Wenn Sie für Spannung sorgen und jeden Preis zu einem anderen Zeitpunkt ziehen möchten, aktivieren Sie {t:web_sorteio_premios}. Jeder Preis erhält dann seinen eigenen Code und wird separat geprüft. Der Button {t:web_sorteio_ler_voz} liest die Nummer vor, was in einem lauten Saal hilft.",
                "Hat die Tombola Serien wie A- und B-, vereinbaren Sie vorher, ob es für jede Serie eine eigene Ziehung gibt. Die Seite zieht Nummern, keine Buchstaben.",
            ]},
            {"titulo": "Ein Beispiel für die Ankündigung", "paragrafos": [
                "Setzen Sie auf das Plakat und in die Netzwerke einen Satz wie diesen: „Verkauf bis Samstag um 20 Uhr. Ziehung um 21 Uhr im Vereinsheim mit dem drand-Code, der in diesem Moment abgerufen wird. Nicht verkaufte Nummern bleiben außen vor, und die Liste wird vorher veröffentlicht.“ Alles ist vereinbart, bevor es einen Gewinner gibt, und genau das gibt dem Ergebnis seine Glaubwürdigkeit.",
            ]},
            {"titulo": "Was diese Ziehung nicht leistet", "paragrafos": [
                "Eine Seite, die Nummern zieht, verleiht einer Tombola keine rechtliche Gültigkeit und ersetzt keine Genehmigung. Die Genehmigung erteilt die örtliche Behörde, die eine andere Ziehungsmethode oder die Anwesenheit von Zeugen verlangen kann. Stimmen Sie die Methode vor dem Verkauf mit ihr ab.",
                "Sie weiß auch nicht, wer was gekauft hat. Nummern gehen hinein, Nummern kommen heraus. Die Liste derer, die bezahlt haben, bleibt Ihre, auf dem Kontrollblatt oder in der CSV-Datei. Bevor Sie einen Preis übergeben, gleichen Sie den Abschnitt mit der Nummer ab.",
            ]},
            {"titulo": "Teilen und nachprüfen", "paragrafos": [
                "Teilen Sie nach der Ziehung den Link mit {t:web_sorteio_partilhar}. Wer ihn öffnet, sieht dieselben Angaben und dasselbe Ergebnis, auch wenn er nicht im Saal war. Veröffentlichen Sie außerdem den Bereich, die Liste der ausgelassenen Nummern und den Code.",
                "Wer weitergehen möchte, kann den Wert dieser Runde bei drand prüfen und die Berechnung mit der Methode wiederholen, die auf der Seite selbst beschrieben ist, ohne auf diese Website angewiesen zu sein.",
                "Für die Feier können Sie außerdem eine {t:web_cartao_titulo} herunterladen, mit dem Preis und der gezogenen Nummer, die Sie auf der Bühne zeigen.",
            ]},
            {"titulo": "Was Sie im Saal sagen", "paragrafos": [
                "Erklären Sie die Ziehung in drei Sätzen, bevor Sie den Button drücken: Das sind die verkauften Nummern, der Code stammt von einer Quelle, die niemand aus dem Veranstalterteam kontrolliert, und jeder kann die Ziehung mit dem Link zu Hause wiederholen. Danach zeigen Sie den Bildschirm oder Ihr Handy den Leuten in der Nähe.",
                "Wiederholen Sie die Ziehung nicht, weil der Gewinner nicht anwesend ist. Was herauskam, gilt. Schreiben Sie vor dem Verkauf in die Teilnahmebedingungen, was mit einem nicht abgeholten Preis geschieht und bis wann er abgeholt werden kann. Noch keine Lose? {criar:Erstellen Sie sie hier}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Tombola-Generator ohne Konto: was gespeichert bleibt",
        "resumo": "Keine Anmeldung und kein Passwort. Erfahren Sie, was mit Ihrer Vorlage, den PDFs und den Daten im Browser passiert und wie Sie am Ende alles löschen.",
        "seccoes": [
            {"titulo": "Ohne Anmeldung", "paragrafos": [
                "Für Tombolas sollte man keine E-Mail-Adresse hinterlassen müssen. Der Generator hat weder Konten noch Passwörter: Sie öffnen die Seite, laden Dateien hoch, wählen die Nummern und laden herunter. Eine Schule, ein Verein oder eine Druckerei nutzen ihn auf dieselbe Weise.",
                "Ohne Konto gibt es eine Folge, die man kennen sollte: Die Website hat kein Archiv von Ihnen. Das PDF, das Sie heruntergeladen haben, ist Ihre Kopie. Bewahren Sie es auf.",
            ]},
            {"titulo": "Was mit Ihren Dateien passiert", "paragrafos": [
                "Vorlage und Ziffern landen in einer temporären Sitzung auf dem Server, denn dort entstehen die PDFs. Sie werden nach {min} Minuten ohne Aktivität gelöscht oder sobald Sie {t:limpar} drücken. Die Website warnt, wenn die Sitzung bald abläuft, und lässt Sie weitermachen.",
                "Wenn Sie die Seite versehentlich schließen und kurz danach im selben Browser zurückkehren, lässt sich die Sitzung möglicherweise wiederherstellen. Nach Ablauf der Frist laden Sie die Dateien erneut hoch.",
            ]},
            {"titulo": "Alles löschen", "paragrafos": [
                "Der Button {t:limpar} löscht Vorlage, Ziffern und erzeugte Dateien und setzt die Felder zurück. Er entfernt auch die im Browser gespeicherte Kopie der Ziffern. Verwenden Sie ihn an einem gemeinsam genutzten Computer, etwa im Gemeindebüro, in der Bibliothek oder in der Schule.",
                "Laden Sie vorher die PDFs herunter. Nach dem Löschen lassen sie sich nicht wiederherstellen.",
            ]},
            {"titulo": "Was in Ihrem Browser bleibt", "paragrafos": [
                "Damit Sie die Arbeit nicht wiederholen müssen, merkt sich der Browser Sprache, Design, die letzten Formularwerte und kann die Ziffern-Datei behalten. Nichts davon wird einem Konto zugeordnet.",
                "Wenn Sie {t:web_guardados_guardar} drücken, werden Vorlage, Ziffern und Optionen unter einem Namen im Bereich {t:web_guardados_titulo} gespeichert, nur in diesem Browser. Um sie auf ein anderes Gerät zu übertragen, können Sie einen Code anfordern: Es werden nur der Name und die Optionen übertragen, niemals die Dateien, und der Code gilt 90 Tage.",
                "Zwei Arten von Links speichern ebenfalls etwas. {t:web_copiar_ligacao} legt die Nummern und Optionen in die Adresse selbst. Das Teilen eines Entwurfs aus dem {editor} bewahrt ihn, sofern verfügbar, 90 Tage lang ohne die Bilder auf.",
            ]},
            {"titulo": "Was die Website zählt", "paragrafos": [
                "Um zu erfahren, ob der Dienst genutzt wird, werden Zähler erfasst: Besuche, Erstellungen, Downloads, Sprache, Design, Bildschirmtyp und Ländercode. Die Datenschutzerklärung besagt, dass keine IP-Adressen, Dateinamen oder deren Inhalte gespeichert werden. Die IP-Adresse wird nur kurz im Arbeitsspeicher verwendet, um Anfragen zu begrenzen und Missbrauch zu bremsen. Der Hosting-Anbieter kann sie in seinen technischen Protokollen festhalten.",
                "Die {privacidade:Datenschutzerklärung} ist der maßgebliche Text. Lesen Sie sie, besonders wenn Sie eine Schule oder eine Einrichtung mit eigenen Datenschutzregeln vertreten.",
                "In den Blogartikeln stammt das Vorschaubild des Videos von dieser Website. Der YouTube-Player öffnet sich erst nach einem Klick, und ab da kommuniziert Ihr Browser mit YouTube.",
            ]},
            {"titulo": "Zu mehreren arbeiten", "paragrafos": [
                "Ohne Konten geschieht die Zusammenarbeit über Dateien. Wer die Tombola vorbereitet, schickt das PDF an die Druckerei und die CSV-Liste an die Person, die die Verkäufe erfasst. Damit eine andere Person die Arbeit wiederholen kann, geben Sie Vorlage, Ziffern-Datei und den kopierten Link weiter, der die Nummern und Optionen enthält.",
                "Jeder Browser-Tab hat eine eigene Sitzung. Sie können also zwei verschiedene Tombolas nebeneinander vorbereiten, ohne dass eine die andere ersetzt.",
            ]},
            {"titulo": "Die Grenzen", "paragrafos": [
                "Kostenlos und ohne Konto bedeutet nicht grenzenlos. Jede Datei darf bis zu {upload_mb} MB groß sein, jede Anfrage bis zu {max_numeros} Nummern umfassen, es gibt eine Obergrenze für Anfragen pro Minute, und der Server bearbeitet jeweils nur eine Erstellung. Bei normaler Nutzung für eine Tombola werden Sie davon kaum etwas merken.",
                "Wenn Ihnen die Daten der Käufer Sorgen machen: Der Generator fragt sie nicht ab. Die Liste mit Namen und Kontakten gehört Ihnen und liegt in der CSV-Datei oder auf Papier. Behandeln Sie sie sorgfältig, sammeln Sie nur, was Sie brauchen, und vernichten Sie sie, wenn Sie sie nicht mehr benötigen.",
                "Wenn Sie so weit sind, {criar:fangen Sie hier an}. Bei Fragen finden Sie die {faq:häufigen Fragen}.",
            ]},
            {"titulo": "Eine Routine für einen Computer für alle", "paragrafos": [
                "Im Vereinsheim dient derselbe Computer mehreren Personen. Eine kurze Routine verhindert, dass die Arbeit einer Person bei der nächsten auftaucht:",
            ], "lista": [
                "Erstellen Sie die PDFs und laden Sie das ZIP herunter.",
                "Kopieren Sie die Dateien auf einen USB-Stick oder schicken Sie sie an die Person, die drucken soll.",
                "Drücken Sie {t:limpar}.",
                "Löschen Sie das ZIP aus dem Download-Ordner; er gehört zum Computer, nicht zur Website.",
            ]},
        ],
    },
}
