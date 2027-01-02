"""O que a Política de privacidade diz sobre os comentários dos visitantes e os problemas reportados (`opiniao.py`, `github_issues.py`).

`textos_legais` acrescenta, no fim da página, uma secção «Comentários e problemas reportados»: o que fica guardado (texto, data, nome a mostrar e
o país (nunca o endereço IP), que só o dono vê), o que se vê em público (nunca o IP), a autorização para citar o comentário e como a retirar, e o que vai para o GitHub (nunca o IP).
Um texto por língua (provisório como os restantes: sem revisão nativa nem jurídica; em caso de divergência vale o português).
"""
from __future__ import annotations

TEXTOS: dict[str, dict] = {
    "pt": {"titulo": "Comentários e problemas reportados", "paragrafos": [
        "Se deixar um comentário na página «Comentários», guardamos o texto, a data, o país de onde o envia (por exemplo PT, indicado pela rede do alojamento; não guardamos o endereço IP) e o nome que escolher mostrar (nenhum, se preferir ficar anónimo(a); se pedir para mostrar um nome e não o escrever, aparece «Visitante n.º …»). O texto e o nome ficam visíveis para todos; o país só o responsável do site o vê. Para travar abusos o servidor conta em memória, durante uma hora, quantos comentários chegam de cada endereço, sem os guardar. Não escreva dados pessoais no comentário; se quiser que um comentário seja apagado, escreva-nos (ver Contacto).",
        "Se reportar um problema, o texto que escrever (e, se marcar essa opção, a versão da aplicação, a língua, o navegador e o ecrã) é enviado para o GitHub do projeto, onde fica registado e público na Internet, visível para qualquer pessoa. O seu endereço IP não é enviado. Não escreva dados pessoais nem palavras-passe.",
    ]},
    "en": {"titulo": "Comments and reported problems", "paragrafos": [
        "If you leave a comment on the “Comments” page, we store the text, the date, the country it is sent from (for example PT, given by the hosting network; we do not store the IP address) and the name you choose to show (none, if you prefer to stay anonymous; if you ask to show a name but leave it blank, “Visitor no. …” appears). The text and name are visible to everyone; only the site owner sees the country. To stop abuse the server counts in memory, for one hour, how many comments come from each address, without storing them. Do not write personal data in the comment; if you want a comment deleted, write to us (see Contact).",
        "If you report a problem, the text you write (and, if you tick that option, the app version, language, browser and screen) is sent to the project's GitHub, where it is recorded and public on the Internet, visible to anyone. Your IP address is not sent. Do not write personal data or passwords.",
    ]},
    "es": {"titulo": "Comentarios y problemas informados", "paragrafos": [
        "Si deja un comentario en la página «Comentarios», guardamos el texto, la fecha, el país desde el que se envía (por ejemplo PT, indicado por la red del alojamiento; no guardamos la dirección IP) y el nombre que elija mostrar (ninguno, si prefiere permanecer anónimo/a; si pide mostrar un nombre y no lo escribe, aparece «Visitante n.º …»). El texto y el nombre son visibles para todos; el país solo lo ve el responsable del sitio. Para frenar abusos el servidor cuenta en memoria, durante una hora, cuántos comentarios llegan de cada dirección, sin guardarlos. No escriba datos personales en el comentario; si quiere que se borre, escríbanos (vea Contacto).",
        "Si informa de un problema, el texto que escriba (y, si marca esa opción, la versión de la aplicación, el idioma, el navegador y la pantalla) se envía al GitHub del proyecto, donde queda registrado y público en Internet, visible para cualquiera. Su dirección IP no se envía. No escriba datos personales ni contraseñas.",
    ]},
    "fr": {"titulo": "Commentaires et problèmes signalés", "paragrafos": [
        "Si vous laissez un commentaire sur la page « Commentaires », nous conservons le texte, la date, le pays d'où il est envoyé (par exemple PT, indiqué par le réseau d'hébergement ; nous ne conservons pas l'adresse IP) et le nom que vous choisissez d'afficher (aucun, si vous préférez rester anonyme ; si vous demandez d'afficher un nom sans l'écrire, « Visiteur n° … » apparaît). Le texte et le nom sont visibles par tous ; seul le responsable du site voit le pays. Pour limiter les abus, le serveur compte en mémoire, pendant une heure, combien de commentaires arrivent de chaque adresse, sans les conserver. N'écrivez pas de données personnelles dans le commentaire ; pour le faire supprimer, écrivez-nous (voir Contact).",
        "Si vous signalez un problème, le texte que vous écrivez (et, si vous cochez cette option, la version de l'application, la langue, le navigateur et l'écran) est envoyé au GitHub du projet, où il est enregistré et public sur Internet, visible par tous. Votre adresse IP n'est pas envoyée. N'écrivez ni données personnelles ni mots de passe.",
    ]},
    "de": {"titulo": "Kommentare und gemeldete Probleme", "paragrafos": [
        "Wenn Sie auf der Seite „Kommentare“ einen Kommentar hinterlassen, speichern wir den Text, das Datum, das Land, aus dem er gesendet wird (zum Beispiel PT, vom Hosting-Netz mitgeteilt; die IP-Adresse speichern wir nicht) und den Namen, den Sie anzeigen möchten (keinen, wenn Sie anonym bleiben wollen; wählen Sie einen Namen, lassen ihn aber leer, erscheint „Besucher Nr. …“). Text und Name sind für alle sichtbar; das Land sieht nur der Betreiber. Zur Missbrauchsabwehr zählt der Server eine Stunde lang im Speicher, wie viele Kommentare von jeder Adresse kommen, ohne sie zu speichern. Schreiben Sie keine persönlichen Daten in den Kommentar; zum Löschen schreiben Sie uns (siehe Kontakt).",
        "Wenn Sie ein Problem melden, wird der von Ihnen geschriebene Text (und, wenn Sie die Option anhaken, Version der Anwendung, Sprache, Browser und Bildschirm) an das GitHub des Projekts gesendet, wo er erfasst und öffentlich im Internet für alle sichtbar ist. Ihre IP-Adresse wird nicht gesendet. Schreiben Sie keine persönlichen Daten oder Passwörter.",
    ]},
    "it": {"titulo": "Commenti e problemi segnalati", "paragrafos": [
        "Se lasci un commento nella pagina «Commenti», conserviamo il testo, la data, il paese da cui viene inviato (per esempio PT, indicato dalla rete di hosting; non conserviamo l'indirizzo IP) e il nome che sceglie di mostrare (nessuno, se preferisci restare anonimo/a; se chiedi di mostrare un nome e non lo scrive, compare «Visitatore n. …»). Il testo e il nome sono visibili a tutti; il paese lo vede solo il responsabile del sito. Per limitare gli abusi il server conta in memoria, per un'ora, quanti commenti arrivano da ogni indirizzo, senza conservarli. Non scrivere dati personali nel commento; per farlo eliminare scrivici (vedi Contatti).",
        "Se segnali un problema, il testo che scrivi (e, se selezioni l'opzione, versione dell'app, lingua, browser e schermo) viene inviato al GitHub del progetto, dove è registrato e pubblico su Internet, visibile a chiunque. Il tuo indirizzo IP non viene inviato. Non scrivere dati personali né password.",
    ]},
    "nl": {"titulo": "Reacties en gemelde problemen", "paragrafos": [
        "Als u een reactie achterlaat op de pagina ‘Reacties’, bewaren we de tekst, de datum, het land waaruit ze wordt verstuurd (bijvoorbeeld PT, doorgegeven door het hostingnetwerk; we bewaren het IP-adres niet) en de naam die u wilt tonen (geen, als u anoniem wilt blijven; vraagt u om een naam te tonen maar laat u hem leeg, dan staat er ‘Bezoeker nr. …’). Tekst en naam zijn voor iedereen zichtbaar; het land ziet alleen de beheerder. Tegen misbruik telt de server een uur lang in het geheugen hoeveel reacties van elk adres komen, zonder ze te bewaren. Schrijf geen persoonsgegevens in de reactie; wilt u haar laten verwijderen, schrijf ons (zie Contact).",
        "Als u een probleem meldt, wordt de tekst die u schrijft (en, als u die optie aanvinkt, de appversie, taal, browser en scherm) naar de GitHub van het project gestuurd, waar hij wordt vastgelegd en openbaar op internet staat, zichtbaar voor iedereen. Uw IP-adres wordt niet verstuurd. Schrijf geen persoonsgegevens of wachtwoorden.",
    ]},
    "pl": {"titulo": "Komentarze i zgłoszone problemy", "paragrafos": [
        "Jeśli zostawisz komentarz na stronie „Komentarze”, przechowujemy tekst, datę, kraj, z którego go wysłano (np. PT, podany przez sieć hostingową; nie przechowujemy adresu IP) i imię, które wybierzesz do wyświetlenia (żadne, jeśli wolisz pozostać anonimowy; jeśli poprosisz o pokazanie imienia, ale go nie wpiszesz, pojawi się „Gość nr …”). Tekst i imię są widoczne dla wszystkich; kraj widzi tylko administrator serwisu. Aby ograniczać nadużycia, serwer przez godzinę liczy w pamięci, ile komentarzy przychodzi z każdego adresu, bez ich zapisywania. Nie wpisuj w komentarzu danych osobowych; aby usunąć komentarz, napisz do nas (zob. Kontakt).",
        "Jeśli zgłosisz problem, wpisany tekst (oraz, jeśli zaznaczysz tę opcję, wersja aplikacji, język, przeglądarka i ekran) jest wysyłany do GitHuba projektu, gdzie zostaje zapisany i publiczny w internecie, widoczny dla każdego. Twój adres IP nie jest wysyłany. Nie wpisuj danych osobowych ani haseł.",
    ]},
    "sv": {"titulo": "Kommentarer och rapporterade problem", "paragrafos": [
        "Om du lämnar en kommentar på sidan ”Kommentarer” sparar vi texten, datumet, landet den skickas från (till exempel PT, angivet av värdnätverket; vi sparar inte IP-adressen) och det namn du väljer att visa (inget, om du vill vara anonym; ber du om att visa ett namn men lämnar det tomt visas ”Besökare nr …”). Texten och namnet är synliga för alla; landet ser bara webbplatsens ansvarige. För att stoppa missbruk räknar servern i minnet, under en timme, hur många kommentarer som kommer från varje adress, utan att spara dem. Skriv inga personuppgifter i kommentaren; vill du att den raderas, skriv till oss (se Kontakt).",
        "Om du rapporterar ett problem skickas texten du skriver (och, om du kryssar i alternativet, appens version, språk, webbläsare och skärm) till projektets GitHub, där den registreras och blir offentlig på internet, synlig för alla. Din IP-adress skickas inte. Skriv inga personuppgifter eller lösenord.",
    ]},
    "cs": {"titulo": "Komentáře a nahlášené problémy", "paragrafos": [
        "Pokud zanecháte komentář na stránce „Komentáře“, uložíme text, datum, zemi, ze které je odeslán (např. PT, uvedenou hostingovou sítí; IP adresu neukládáme) a jméno, které se rozhodnete zobrazit (žádné, chcete-li zůstat anonymní; požádáte-li o zobrazení jména a nevyplníte ho, zobrazí se „Návštěvník č. …“). Text a jméno jsou viditelné všem; zemi vidí jen provozovatel webu. Proti zneužití server po dobu jedné hodiny počítá v paměti, kolik komentářů přichází z každé adresy, aniž by je ukládal. Nepište do komentáře osobní údaje; chcete-li jej smazat, napište nám (viz Kontakt).",
        "Nahlásíte-li problém, text, který napíšete (a, zaškrtnete-li tuto volbu, verze aplikace, jazyk, prohlížeč a obrazovka), se odešle na GitHub projektu, kde je zaznamenán a veřejný na internetu, viditelný pro kohokoli. Vaše IP adresa se neodesílá. Nepište osobní údaje ani hesla.",
    ]},
    "ro": {"titulo": "Comentarii și probleme raportate", "paragrafos": [
        "Dacă lăsați un comentariu pe pagina „Comentarii”, păstrăm textul, data, țara din care este trimis (de exemplu PT, indicată de rețeaua de găzduire; nu păstrăm adresa IP) și numele pe care alegeți să-l afișați (niciunul, dacă preferați să rămâneți anonim; dacă cereți să apară un nume și nu-l scrieți, apare „Vizitator nr. …”). Textul și numele sunt vizibile pentru toți; țara o vede doar responsabilul site-ului. Pentru a opri abuzurile, serverul numără în memorie, timp de o oră, câte comentarii vin de la fiecare adresă, fără a le păstra. Nu scrieți date personale în comentariu; dacă doriți să fie șters, scrieți-ne (vedeți Contact).",
        "Dacă raportați o problemă, textul scris (și, dacă bifați opțiunea, versiunea aplicației, limba, browserul și ecranul) este trimis către GitHub-ul proiectului, unde este înregistrat și public pe internet, vizibil pentru oricine. Adresa dumneavoastră IP nu este trimisă. Nu scrieți date personale sau parole.",
    ]},
    "el": {"titulo": "Σχόλια και αναφορές προβλημάτων", "paragrafos": [
        "Αν αφήσετε ένα σχόλιο στη σελίδα «Σχόλια», φυλάσσουμε το κείμενο, την ημερομηνία, τη χώρα από την οποία στέλνεται (π.χ. PT, όπως τη δίνει το δίκτυο φιλοξενίας· δεν φυλάσσουμε τη διεύθυνση IP) και το όνομα που επιλέγετε να εμφανίζεται (κανένα, αν προτιμάτε να μείνετε ανώνυμοι· αν ζητήσετε να εμφανιστεί όνομα και δεν το γράψετε, εμφανίζεται «Επισκέπτης αρ. …»). Το κείμενο και το όνομα είναι ορατά σε όλους· τη χώρα τη βλέπει μόνο ο υπεύθυνος του ιστότοπου. Για την αποτροπή κατάχρησης ο διακομιστής μετρά στη μνήμη, για μία ώρα, πόσα σχόλια έρχονται από κάθε διεύθυνση, χωρίς να τα φυλάσσει. Μη γράφετε προσωπικά δεδομένα στο σχόλιο· για διαγραφή, γράψτε μας (βλ. Επικοινωνία).",
        "Αν αναφέρετε ένα πρόβλημα, το κείμενο που γράφετε (και, αν επιλέξετε αυτή τη δυνατότητα, η έκδοση της εφαρμογής, η γλώσσα, το πρόγραμμα περιήγησης και η οθόνη) αποστέλλεται στο GitHub του έργου, όπου καταγράφεται και είναι δημόσιο στο διαδίκτυο, ορατό σε όλους. Η διεύθυνση IP σας δεν αποστέλλεται. Μη γράφετε προσωπικά δεδομένα ή κωδικούς.",
    ]},
    "ru": {"titulo": "Отзывы и сообщения о проблемах", "paragrafos": [
        "Если вы оставите отзыв на странице «Отзывы», мы сохраним текст, дату, страну, из которой он отправлен (например, PT, её сообщает сеть хостинга; IP-адрес мы не храним), и имя, которое вы решите показать (никакого, если хотите остаться анонимным; если вы просите показать имя, но не вводите его, появится «Посетитель № …»). Текст и имя видны всем; страну видит только владелец сайта. Для защиты от злоупотреблений сервер в течение часа считает в памяти, сколько отзывов приходит с каждого адреса, не сохраняя их. Не пишите в отзыве личные данные; чтобы удалить отзыв, напишите нам (см. Контакты).",
        "Если вы сообщите о проблеме, написанный вами текст (и, если вы отметите эту опцию, версия приложения, язык, браузер и экран) отправляется на GitHub проекта, где он регистрируется и публично доступен в Интернете всем. Ваш IP-адрес не передаётся. Не пишите личные данные и пароли.",
    ]},
    "tr": {"titulo": "Yorumlar ve bildirilen sorunlar", "paragrafos": [
        "«Yorumlar» sayfasına yorum bırakırsanız metni, tarihi, gönderildiği ülkeyi (örneğin PT, barındırma ağı tarafından bildirilir; IP adresini saklamıyoruz) ve göstermeyi seçtiğiniz adı saklarız (anonim kalmak isterseniz hiçbiri; ad gösterilmesini isteyip boş bırakırsanız «Ziyaretçi no. …» görünür). Metin ve ad herkese görünür; ülkeyi yalnızca site sorumlusu görür. Kötüye kullanımı önlemek için sunucu bir saat boyunca her adresten kaç yorum geldiğini bellekte sayar, saklamaz. Yoruma kişisel veri yazmayın; silinmesini isterseniz bize yazın (bkz. İletişim).",
        "Bir sorun bildirirseniz yazdığınız metin (ve bu seçeneği işaretlerseniz uygulama sürümü, dil, tarayıcı ve ekran) projenin GitHub sayfasına gönderilir; orada kaydedilir ve internette herkese açık olur. IP adresiniz gönderilmez. Kişisel veri veya parola yazmayın.",
    ]},
    "zh": {"titulo": "评论和报告的问题", "paragrafos": [
        "如果您在“评论”页面发表评论，我们会保存文本、日期、发送所在的国家（例如 PT，由托管网络提供；我们不保存 IP 地址）以及您选择显示的名字（若想匿名则不显示；若选择显示名字却未填写，则显示“访客 …号”）。文本和名字对所有人可见；国家仅网站负责人可见。为防止滥用，服务器会在内存中统计一小时内每个地址发来的评论数量，但不保存。请勿在评论中写个人信息；如需删除评论，请联系我们（见“联系”）。",
        "如果您报告问题，您写的文字（以及勾选该选项时的应用版本、语言、浏览器和屏幕）会发送到项目的 GitHub，在那里记录并在互联网上公开，任何人都能看到。不会发送您的 IP 地址。请勿填写个人信息或密码。",
    ]},
    "ja": {"titulo": "コメントと報告された問題", "paragrafos": [
        "「コメント」ページにコメントを残すと、本文、日付、送信元の国（例：PT。ホスティングのネットワークが示すもので、IPアドレスは保存しません）、表示する名前を保存します（匿名の場合は名前なし。名前の表示を選んで空欄にした場合は「訪問者 No. …」と表示）。本文と名前は全員に表示され、国は運営者だけが見られます。不正防止のため、サーバーは1時間だけ各アドレスから届いたコメント数をメモリ上で数え、保存はしません。コメントに個人情報を書かないでください。削除を希望する場合はご連絡ください（お問い合わせ参照）。",
        "問題を報告すると、入力した内容（およびオプションを選んだ場合はアプリのバージョン、言語、ブラウザ、画面）がプロジェクトのGitHubに送られ、記録されてインターネット上で誰でも見られる状態になります。IPアドレスは送信されません。個人情報やパスワードは書かないでください。",
    ]},
    "ko": {"titulo": "댓글과 신고된 문제", "paragrafos": [
        "'댓글' 페이지에 댓글을 남기면 내용, 날짜, 보낸 국가(예: PT, 호스팅 네트워크가 알려 주며 IP 주소는 저장하지 않음), 표시하기로 한 이름을 저장합니다(익명이면 이름 없음, 이름 표시를 선택하고 비워 두면 '방문자 번호 …'로 표시). 내용과 이름은 모두에게 보이고 국가는 사이트 운영자만 볼 수 있습니다. 남용을 막기 위해 서버는 한 시간 동안 각 주소에서 온 댓글 수를 메모리에서만 세며 저장하지 않습니다. 댓글에 개인정보를 쓰지 마세요. 삭제를 원하시면 문의해 주세요(문의 참조).",
        "문제를 신고하면 작성한 내용(그리고 옵션을 선택한 경우 앱 버전, 언어, 브라우저, 화면)이 프로젝트의 GitHub로 전송되어 기록되고 인터넷에 공개되어 누구나 볼 수 있습니다. IP 주소는 전송되지 않습니다. 개인정보나 비밀번호는 쓰지 마세요.",
    ]},
    "hi": {"titulo": "टिप्पणियाँ और रिपोर्ट की गई समस्याएँ", "paragrafos": [
        "यदि आप «टिप्पणियाँ» पेज पर टिप्पणी छोड़ते हैं, तो हम पाठ, तारीख, वह देश जहाँ से वह भेजी गई (जैसे PT, होस्टिंग नेटवर्क बताता है; हम IP पता नहीं सहेजते) और वह नाम सहेजते हैं जो आप दिखाना चुनते हैं (गुमनाम रहना चाहें तो कोई नहीं; नाम दिखाने को कहें पर खाली छोड़ दें तो «आगंतुक क्र. …» दिखता है)। पाठ और नाम सभी को दिखते हैं; देश केवल साइट का ज़िम्मेदार व्यक्ति देखता है। दुरुपयोग रोकने के लिए सर्वर एक घंटे तक मेमोरी में गिनता है कि हर पते से कितनी टिप्पणियाँ आईं, उन्हें सहेजे बिना। टिप्पणी में व्यक्तिगत जानकारी न लिखें; मिटाने के लिए हमें लिखें (संपर्क देखें)।",
        "यदि आप कोई समस्या रिपोर्ट करते हैं, तो आपका लिखा पाठ (और, यह विकल्प चुनने पर, ऐप का संस्करण, भाषा, ब्राउज़र और स्क्रीन) प्रोजेक्ट के GitHub पर भेजा जाता है, जहाँ वह दर्ज होता है और इंटरनेट पर सार्वजनिक होता है, जिसे कोई भी देख सकता है। आपका IP पता नहीं भेजा जाता। व्यक्तिगत जानकारी या पासवर्ड न लिखें।",
    ]},
}


# A autorização para citar um comentário (#355) e como a retirar, só com as vias que existem: o e-mail público (`CONTACTO_EMAIL`) ou, sem ele, outro comentário.
CITACAO: dict[str, dict[str, str]] = {
    "pt": {
        "texto": "Ao deixar um comentário pode, se quiser, autorizar-nos a citá-lo na página inicial e em mensagens de divulgação do site, com o texto exato, o nome que escolheu mostrar e o tipo de organização que indicar (por exemplo escola ou clube). Vem desligado e, sem essa autorização, não o citamos. A sua escolha fica guardada com o comentário, só o responsável do site a vê e não aparece na página «Comentários».",
        "com_email": "Para retirar a autorização ou pedir que o comentário seja apagado, escreva para {email} e diga qual é o comentário.",
        "sem_email": "Para retirar a autorização ou pedir que o comentário seja apagado, deixe outro comentário a dizer qual é: de momento não há um contacto por e-mail, e esse pedido também fica visível na página «Comentários».",
    },
    "en": {
        "texto": "When you leave a comment you can, if you wish, allow us to quote it on the home page and in messages promoting the site, with the exact text, the name you chose to show and the type of organisation you indicate (for example school or club). It is off by default and, without that permission, we do not quote it. Your choice is stored with the comment, only the site owner sees it and it does not appear on the “Comments” page.",
        "com_email": "To withdraw the permission or ask for the comment to be deleted, write to {email} and say which comment it is.",
        "sem_email": "To withdraw the permission or ask for the comment to be deleted, leave another comment saying which one it is: there is no e-mail contact at the moment, and that request is also visible on the “Comments” page.",
    },
    "es": {
        "texto": "Al dejar un comentario puede, si quiere, autorizarnos a citarlo en la página de inicio y en mensajes de difusión del sitio, con el texto exacto, el nombre que eligió mostrar y el tipo de organización que indique (por ejemplo escuela o club). Viene desactivado y, sin esa autorización, no lo citamos. Su elección se guarda con el comentario, solo la ve el responsable del sitio y no aparece en la página «Comentarios».",
        "com_email": "Para retirar la autorización o pedir que se borre el comentario, escriba a {email} e indique de qué comentario se trata.",
        "sem_email": "Para retirar la autorización o pedir que se borre el comentario, deje otro comentario indicando cuál es: por ahora no hay un contacto por correo electrónico, y esa petición también queda visible en la página «Comentarios».",
    },
    "fr": {
        "texto": "En laissant un commentaire, vous pouvez, si vous le souhaitez, nous autoriser à le citer sur la page d'accueil et dans des messages de promotion du site, avec le texte exact, le nom que vous avez choisi d'afficher et le type d'organisation que vous indiquez (par exemple école ou club). L'option est désactivée par défaut et, sans cette autorisation, nous ne le citons pas. Votre choix est conservé avec le commentaire, seul le responsable du site le voit et il n'apparaît pas sur la page « Commentaires ».",
        "com_email": "Pour retirer l'autorisation ou demander la suppression du commentaire, écrivez à {email} en précisant de quel commentaire il s'agit.",
        "sem_email": "Pour retirer l'autorisation ou demander la suppression du commentaire, laissez un autre commentaire en précisant lequel : il n'y a pas de contact par e-mail pour le moment, et cette demande est elle aussi visible sur la page « Commentaires ».",
    },
    "de": {
        "texto": "Wenn Sie einen Kommentar hinterlassen, können Sie uns auf Wunsch erlauben, ihn auf der Startseite und in Werbenachrichten für die Website zu zitieren, mit dem genauen Text, dem Namen, den Sie anzeigen lassen, und der Art der Organisation, die Sie angeben (zum Beispiel Schule oder Klub). Die Option ist standardmäßig aus, und ohne diese Erlaubnis zitieren wir ihn nicht. Ihre Entscheidung wird mit dem Kommentar gespeichert, nur der Betreiber sieht sie, und sie erscheint nicht auf der Seite „Kommentare“.",
        "com_email": "Um die Erlaubnis zu widerrufen oder den Kommentar löschen zu lassen, schreiben Sie an {email} und nennen Sie den Kommentar.",
        "sem_email": "Um die Erlaubnis zu widerrufen oder den Kommentar löschen zu lassen, hinterlassen Sie einen weiteren Kommentar, der sagt, um welchen es geht: Derzeit gibt es keinen Kontakt per E-Mail, und auch diese Bitte ist auf der Seite „Kommentare“ sichtbar.",
    },
    "it": {
        "texto": "Lasciando un commento puoi, se vuoi, autorizzarci a citarlo nella pagina iniziale e nei messaggi promozionali del sito, con il testo esatto, il nome che ha scelto di mostrare e il tipo di organizzazione che indica (per esempio scuola o club). L'opzione è disattivata e, senza questa autorizzazione, non lo citiamo. La tua scelta è conservata con il commento, la vede solo il responsabile del sito e non compare nella pagina «Commenti».",
        "com_email": "Per revocare l'autorizzazione o chiedere che il commento sia eliminato, scrivi a {email} e indica di quale commento si tratta.",
        "sem_email": "Per revocare l'autorizzazione o chiedere che il commento sia eliminato, lascia un altro commento indicando quale: al momento non c'è un contatto e-mail, e anche questa richiesta è visibile nella pagina «Commenti».",
    },
    "nl": {
        "texto": "Als u een reactie achterlaat, kunt u ons desgewenst toestaan haar te citeren op de startpagina en in promotieberichten van de site, met de exacte tekst, de naam die u wilde tonen en het soort organisatie dat u opgeeft (bijvoorbeeld school of club). Dit staat standaard uit en zonder die toestemming citeren we haar niet. Uw keuze wordt bij de reactie bewaard, alleen de beheerder ziet haar en ze verschijnt niet op de pagina ‘Reacties’.",
        "com_email": "Om de toestemming in te trekken of de reactie te laten verwijderen, schrijft u naar {email} en vermeldt u om welke reactie het gaat.",
        "sem_email": "Om de toestemming in te trekken of de reactie te laten verwijderen, laat u een andere reactie achter waarin staat om welke het gaat: er is op dit moment geen contact per e-mail, en ook dat verzoek is zichtbaar op de pagina ‘Reacties’.",
    },
    "pl": {
        "texto": "Zostawiając komentarz, możesz, jeśli chcesz, pozwolić nam cytować go na stronie głównej i w wiadomościach promujących serwis, z dokładnym tekstem, imieniem, które wybrano do wyświetlenia, i podanym rodzajem organizacji (np. szkoła lub klub). Opcja jest domyślnie wyłączona, a bez tej zgody go nie cytujemy. Twój wybór jest przechowywany razem z komentarzem, widzi go tylko administrator serwisu i nie pojawia się na stronie „Komentarze”.",
        "com_email": "Aby wycofać zgodę lub poprosić o usunięcie komentarza, napisz na {email} i podaj, o który komentarz chodzi.",
        "sem_email": "Aby wycofać zgodę lub poprosić o usunięcie komentarza, zostaw kolejny komentarz z informacją, o który chodzi: obecnie nie ma kontaktu e-mailowego, a taka prośba też jest widoczna na stronie „Komentarze”.",
    },
    "sv": {
        "texto": "När du lämnar en kommentar kan du, om du vill, låta oss citera den på startsidan och i meddelanden som marknadsför webbplatsen, med den exakta texten, namnet du valde att visa och den typ av organisation du anger (till exempel skola eller klubb). Det är avstängt från början, och utan det tillståndet citerar vi den inte. Ditt val sparas med kommentaren, bara webbplatsens ansvarige ser det och det visas inte på sidan ”Kommentarer”.",
        "com_email": "Vill du ta tillbaka tillståndet eller få kommentaren raderad, skriv till {email} och ange vilken kommentar det gäller.",
        "sem_email": "Vill du ta tillbaka tillståndet eller få kommentaren raderad, lämna en ny kommentar och ange vilken det gäller: just nu finns ingen e-postkontakt, och även den begäran syns på sidan ”Kommentarer”.",
    },
    "cs": {
        "texto": "Když zanecháte komentář, můžete nám, chcete-li, dovolit citovat ho na úvodní stránce a ve zprávách propagujících web, s přesným textem, jménem, které jste se rozhodli zobrazit, a typem organizace, který uvedete (např. škola nebo klub). Volba je ve výchozím stavu vypnutá a bez tohoto svolení ho necitujeme. Vaše volba se ukládá spolu s komentářem, vidí ji jen provozovatel webu a na stránce „Komentáře“ se nezobrazuje.",
        "com_email": "Chcete-li svolení odvolat nebo požádat o smazání komentáře, napište na {email} a uveďte, o který komentář jde.",
        "sem_email": "Chcete-li svolení odvolat nebo požádat o smazání komentáře, zanechte další komentář s uvedením, o který jde: e-mailový kontakt teď není k dispozici a i tato žádost je vidět na stránce „Komentáře“.",
    },
    "ro": {
        "texto": "Când lăsați un comentariu puteți, dacă doriți, să ne permiteți să-l cităm pe pagina principală și în mesaje de promovare a site-ului, cu textul exact, numele pe care ați ales să-l afișați și tipul de organizație pe care îl indicați (de exemplu școală sau club). Opțiunea este dezactivată implicit și, fără acest acord, nu îl cităm. Alegerea dumneavoastră este păstrată împreună cu comentariul, o vede doar responsabilul site-ului și nu apare pe pagina „Comentarii”.",
        "com_email": "Ca să retrageți acordul sau să cereți ștergerea comentariului, scrieți la {email} și spuneți despre ce comentariu este vorba.",
        "sem_email": "Ca să retrageți acordul sau să cereți ștergerea comentariului, lăsați alt comentariu în care spui despre care este vorba: momentan nu există un contact prin e-mail, iar această cerere este și ea vizibilă pe pagina „Comentarii”.",
    },
    "el": {
        "texto": "Όταν αφήνετε ένα σχόλιο μπορείτε, αν θέλετε, να μας επιτρέψετε να το παραθέτουμε στην αρχική σελίδα και σε μηνύματα προώθησης του ιστότοπου, με το ακριβές κείμενο, το όνομα που επιλέξατε να εμφανίζεται και το είδος οργανισμού που δηλώνετε (π.χ. σχολείο ή λέσχη). Είναι απενεργοποιημένο εξαρχής και, χωρίς αυτή την άδεια, δεν το παραθέτουμε. Η επιλογή σας φυλάσσεται μαζί με το σχόλιο, τη βλέπει μόνο ο υπεύθυνος του ιστότοπου και δεν εμφανίζεται στη σελίδα «Σχόλια».",
        "com_email": "Για να ανακαλέσετε την άδεια ή να ζητήσετε τη διαγραφή του σχολίου, γράψτε στο {email} και πείτε ποιο σχόλιο είναι.",
        "sem_email": "Για να ανακαλέσετε την άδεια ή να ζητήσετε τη διαγραφή του σχολίου, αφήστε ένα άλλο σχόλιο λέγοντας ποιο είναι: προς το παρόν δεν υπάρχει επικοινωνία μέσω e-mail, και αυτό το αίτημα είναι επίσης ορατό στη σελίδα «Σχόλια».",
    },
    "ru": {
        "texto": "Оставляя отзыв, вы можете, если хотите, разрешить нам цитировать его на главной странице и в сообщениях, рекламирующих сайт, с точным текстом, именем, которое вы решили показать, и видом организации, который вы укажете (например, школа или клуб). По умолчанию это выключено, и без такого разрешения мы его не цитируем. Ваш выбор хранится вместе с отзывом, его видит только владелец сайта, и на странице «Отзывы» он не показывается.",
        "com_email": "Чтобы отозвать разрешение или попросить удалить отзыв, напишите на {email} и укажите, о каком отзыве речь.",
        "sem_email": "Чтобы отозвать разрешение или попросить удалить отзыв, оставьте ещё один отзыв и укажите, о каком речь: сейчас связаться по e-mail нельзя, и такая просьба тоже видна на странице «Отзывы».",
    },
    "tr": {
        "texto": "Yorum bırakırken isterseniz onu ana sayfada ve siteyi tanıtan mesajlarda alıntılamamıza izin verebilirsiniz; metnin aynısı, göstermeyi seçtiğiniz ad ve belirttiğiniz kuruluş türü (örneğin okul veya kulüp) ile. Seçenek kapalı gelir ve bu izin olmadan yorumu alıntılamayız. Seçiminiz yorumla birlikte saklanır, yalnızca site sorumlusu görür ve «Yorumlar» sayfasında görünmez.",
        "com_email": "İzni geri almak veya yorumun silinmesini istemek için {email} adresine yazın ve hangi yorum olduğunu belirtin.",
        "sem_email": "İzni geri almak veya yorumun silinmesini istemek için hangisi olduğunu belirten başka bir yorum bırakın: şu anda e-posta ile iletişim yok ve bu istek de «Yorumlar» sayfasında görünür.",
    },
    "zh": {
        "texto": "发表评论时，您可以自愿允许我们在首页和网站宣传信息中引用它，引用时使用原文、您选择显示的名字以及您注明的组织类型（例如学校或俱乐部）。该选项默认关闭；没有这项许可，我们不会引用。您的选择与评论一起保存，仅网站负责人可见，不会出现在“评论”页面。",
        "com_email": "如需撤回许可或要求删除评论，请写信至 {email} 并说明是哪条评论。",
        "sem_email": "如需撤回许可或要求删除评论，请再发表一条评论说明是哪一条：目前没有电子邮件联系方式，该请求同样会显示在“评论”页面。",
    },
    "ja": {
        "texto": "コメントを残すとき、希望すれば、トップページやサイトの告知メッセージでの引用を許可できます。引用するのは原文のまま、表示を選んだ名前、および示した団体の種類（例：学校、クラブ）です。初期状態ではオフで、この許可がなければ引用しません。選択はコメントとともに保存され、サイト運営者だけが見られ、「コメント」ページには表示されません。",
        "com_email": "許可を取り消す場合やコメントの削除を希望する場合は、どのコメントかを書いて {email} までご連絡ください。",
        "sem_email": "許可を取り消す場合やコメントの削除を希望する場合は、どのコメントかを書いた別のコメントを残してください。現在メールでの連絡先はなく、その依頼も「コメント」ページに表示されます。",
    },
    "ko": {
        "texto": "댓글을 남길 때 원하시면 첫 페이지와 사이트 홍보 메시지에 인용하도록 허락할 수 있습니다. 원문 그대로, 표시하기로 한 이름, 알려 주신 단체 종류(예: 학교, 동호회)와 함께 인용합니다. 기본값은 꺼짐이며, 허락이 없으면 인용하지 않습니다. 선택은 댓글과 함께 저장되고 사이트 운영자만 볼 수 있으며 '댓글' 페이지에는 표시되지 않습니다.",
        "com_email": "허락을 철회하거나 댓글 삭제를 요청하려면 {email}(으)로 어떤 댓글인지 알려 주세요.",
        "sem_email": "허락을 철회하거나 댓글 삭제를 요청하려면 어떤 댓글인지 적은 다른 댓글을 남겨 주세요. 현재 이메일 연락처가 없으며, 그 요청도 '댓글' 페이지에 보입니다.",
    },
    "hi": {
        "texto": "टिप्पणी छोड़ते समय आप चाहें तो हमें उसे मुखपृष्ठ पर और साइट के प्रचार संदेशों में उद्धृत करने की अनुमति दे सकते हैं, मूल पाठ, आपके चुने हुए नाम और आपके बताए संगठन के प्रकार (जैसे विद्यालय या क्लब) के साथ। यह शुरू में बंद रहता है और इस अनुमति के बिना हम उसे उद्धृत नहीं करते। आपका चुनाव टिप्पणी के साथ सहेजा जाता है, उसे केवल साइट का ज़िम्मेदार व्यक्ति देखता है और वह «टिप्पणियाँ» पेज पर नहीं दिखता।",
        "com_email": "अनुमति वापस लेने या टिप्पणी मिटाने का अनुरोध करने के लिए {email} पर लिखें और बताएँ कि कौन-सी टिप्पणी है।",
        "sem_email": "अनुमति वापस लेने या टिप्पणी मिटाने का अनुरोध करने के लिए एक और टिप्पणी छोड़कर बताएँ कि कौन-सी है: फ़िलहाल ईमेल से संपर्क उपलब्ध नहीं है, और वह अनुरोध भी «टिप्पणियाँ» पेज पर दिखता है।",
    },
    "ca": {
        "texto": "En deixar un comentari podeu, si voleu, autoritzar-nos a citar-lo a la pàgina d'inici i en missatges de difusió del lloc, amb el text exacte, el nom que heu triat mostrar i el tipus d'organització que indiqueu (per exemple escola o club). Ve desactivat i, sense aquesta autorització, no el citem. La vostra elecció es desa amb el comentari, només la veu el responsable del lloc i no apareix a la pàgina «Comentaris».",
        "com_email": "Per retirar l'autorització o demanar que s'esborri el comentari, escriviu a {email} i digueu quin comentari és.",
        "sem_email": "Per retirar l'autorització o demanar que s'esborri el comentari, deixeu un altre comentari dient quin és: ara mateix no hi ha un contacte per correu electrònic, i aquesta petició també queda visible a la pàgina «Comentaris».",
    },
    "uk": {
        "texto": "Залишаючи відгук, ви можете, якщо хочете, дозволити нам цитувати його на головній сторінці та в повідомленнях, що рекламують сайт, з точним текстом, ім'ям, яке ви вирішили показати, і видом організації, який ви вкажете (наприклад, школа чи клуб). Спочатку це вимкнено, і без такого дозволу ми його не цитуємо. Ваш вибір зберігається разом із відгуком, його бачить лише власник сайту, і на сторінці «Відгуки» він не показується.",
        "com_email": "Щоб відкликати дозвіл або попросити видалити відгук, напишіть на {email} і вкажіть, про який відгук ідеться.",
        "sem_email": "Щоб відкликати дозвіл або попросити видалити відгук, залиште ще один відгук і вкажіть, про який ідеться: наразі зв'язатися електронною поштою не можна, і таке прохання теж видно на сторінці «Відгуки».",
    },
    "id": {
        "texto": "Saat meninggalkan komentar, jika mau, Anda dapat mengizinkan kami mengutipnya di halaman utama dan dalam pesan promosi situs, dengan teks persisnya, nama yang Anda pilih untuk ditampilkan, dan jenis organisasi yang Anda sebutkan (misalnya sekolah atau klub). Opsi ini nonaktif sejak awal dan, tanpa izin itu, kami tidak mengutipnya. Pilihan Anda disimpan bersama komentar, hanya dilihat pengelola situs, dan tidak muncul di halaman «Komentar».",
        "com_email": "Untuk menarik izin atau meminta komentar dihapus, tulis ke {email} dan sebutkan komentar yang mana.",
        "sem_email": "Untuk menarik izin atau meminta komentar dihapus, tinggalkan komentar lain yang menyebutkan komentar yang mana: saat ini tidak ada kontak email, dan permintaan itu juga terlihat di halaman «Komentar».",
    },
    "vi": {
        "texto": "Khi để lại bình luận, nếu muốn, bạn có thể cho phép chúng tôi trích dẫn nó trên trang chủ và trong các thông điệp quảng bá trang, với đúng nguyên văn, tên bạn chọn hiển thị và loại tổ chức bạn cho biết (ví dụ trường học hoặc câu lạc bộ). Tùy chọn này mặc định tắt và nếu không có sự cho phép đó, chúng tôi không trích dẫn. Lựa chọn của bạn được lưu cùng bình luận, chỉ người phụ trách trang thấy và không hiện trên trang «Bình luận».",
        "com_email": "Để rút lại sự cho phép hoặc yêu cầu xóa bình luận, hãy viết đến {email} và cho biết đó là bình luận nào.",
        "sem_email": "Để rút lại sự cho phép hoặc yêu cầu xóa bình luận, hãy để lại một bình luận khác nói rõ đó là bình luận nào: hiện chưa có liên hệ qua email, và yêu cầu đó cũng hiển thị trên trang «Bình luận».",
    },
}


def aplicar(pagina: dict, lingua: str, email: str = "") -> dict:
    """A página de privacidade com a secção dos comentários e problemas, no fim (`pagina` já copiada e preenchida). `email`: o contacto público, se houver."""
    d, c = TEXTOS.get(lingua, TEXTOS["pt"]), CITACAO.get(lingua, CITACAO["pt"])
    comentario, problema = d["paragrafos"]
    retirar = c["com_email"].format(email=email) if email else c["sem_email"]
    pagina["seccoes"].append({"titulo": d["titulo"], "paragrafos": [comentario, f"{c['texto']} {retirar}", problema]})
    return pagina


# as linguas novas trazem estes textos no seu proprio `legal/<lingua>.py` (ver docs/LINGUAS.md)
from importlib import import_module  # noqa: E402

from .legal import LINGUAS_NOVAS  # noqa: E402

for _lg in LINGUAS_NOVAS:
    TEXTOS[_lg] = import_module(f"{__package__}.legal.{_lg}").OPINIAO


from core import ptbr  # noqa: E402

TEXTOS["pt-br"] = ptbr.derivar_tudo(TEXTOS["pt"])       # o português do Brasil deriva-se do de Portugal (core/ptbr.py)
CITACAO["pt-br"] = ptbr.derivar_tudo(CITACAO["pt"])
