"""O que a Política de privacidade diz sobre as medições do site: a origem das visitas (só categorias, `metricas.categoria_de_origem`) e o desempenho nos browsers
(LCP, CLS e INP: três números, `desempenho.ts`) e os erros que lá acontecem (três códigos, `erroCliente.ts`).

`textos_legais` acrescenta, no fim da página (antes da secção dos comentários), uma secção «Origem das visitas e desempenho»: só categorias gerais (nunca o endereço da
página de origem nem o IP), o nome da campanha (`utm_source`) se o endereço o trouxer e três números de desempenho anónimos e os códigos dos erros. Um texto por língua (provisório como os
restantes: sem revisão nativa nem jurídica; em caso de divergência vale o português).
"""

from __future__ import annotations

TEXTOS: dict[str, dict] = {
    "pt": {"titulo": "Origem das visitas e desempenho", "paragrafos": [
        "Para saber de onde vêm as visitas, registamos a origem de cada uma em categorias gerais (por exemplo «pesquisa», «rede social», «e-mail», «outro site» ou «direta») e, se o endereço da ligação o trouxer, o nome de campanha (utm_source). Nunca guardamos o endereço completo da página de onde veio nem o seu endereço IP.",
        "Medimos também, de forma anónima, o desempenho do site no seu navegador: quanto tempo a página demora a aparecer, quanto o conteúdo se mexe enquanto carrega e quanto demora a responder a um clique. São apenas três números (por exemplo «2,1 segundos»), enviados uma vez por visita, sem nada que o identifique, sem a página que viu e sem o seu endereço IP.",
        "Se o site falhar no seu navegador, este avisa-nos só com três códigos: o tipo de falha (um erro no nosso código ou um ficheiro que não carregou), a página do site em que aconteceu e a classe técnica do erro (por exemplo «TypeError»), no máximo uma vez por tipo e por separador. A mensagem do erro e o que escreveu nunca são enviados, e não guardamos o seu endereço IP.",
    ]},
    "en": {"titulo": "Where visits come from, and performance", "paragrafos": [
        "To know where visits come from, we record the origin of each one in general categories (for example “search”, “social network”, “e-mail”, “other site” or “direct”) and, if the link carries it, the campaign name (utm_source). We never store the full address of the page you came from, nor your IP address.",
        "We also measure, anonymously, how the site performs in your browser: how long the page takes to appear, how much the content moves while loading and how long it takes to respond to a click. These are just three numbers (for example “2.1 seconds”), sent once per visit, with nothing that identifies you, without the page you saw and without your IP address.",
        "If the site fails in your browser, it tells us with just three codes: the kind of failure (an error in our code or a file that did not load), the page of the site where it happened and the technical class of the error (for example “TypeError”), at most once per kind and per tab. The error message and what you wrote are never sent, and we do not store your IP address.",
    ]},
    "es": {"titulo": "Origen de las visitas y rendimiento", "paragrafos": [
        "Para saber de dónde vienen las visitas, registramos el origen de cada una en categorías generales (por ejemplo «búsqueda», «red social», «correo», «otro sitio» o «directa») y, si el enlace lo trae, el nombre de campaña (utm_source). Nunca guardamos la dirección completa de la página de la que viene ni su dirección IP.",
        "También medimos, de forma anónima, el rendimiento del sitio en su navegador: cuánto tarda en aparecer la página, cuánto se mueve el contenido mientras carga y cuánto tarda en responder a un clic. Son solo tres números (por ejemplo «2,1 segundos»), enviados una vez por visita, sin nada que le identifique, sin la página que vio y sin su dirección IP.",
        "Si el sitio falla en su navegador, este nos avisa solo con tres códigos: el tipo de fallo (un error en nuestro código o un archivo que no se cargó), la página del sitio en la que ocurrió y la clase técnica del error (por ejemplo «TypeError»), como máximo una vez por tipo y por pestaña. El mensaje del error y lo que usted escribió nunca se envían, y no guardamos su dirección IP.",
    ]},
    "fr": {"titulo": "Origine des visites et performances", "paragrafos": [
        "Pour savoir d'où viennent les visites, nous enregistrons l'origine de chacune en catégories générales (par exemple « recherche », « réseau social », « e-mail », « autre site » ou « directe ») et, si le lien le contient, le nom de campagne (utm_source). Nous ne conservons jamais l'adresse complète de la page d'où vous venez, ni votre adresse IP.",
        "Nous mesurons aussi, de façon anonyme, les performances du site dans votre navigateur : le temps que met la page à apparaître, de combien le contenu bouge pendant le chargement et le temps de réponse à un clic. Ce ne sont que trois nombres (par exemple « 2,1 secondes »), envoyés une fois par visite, sans rien qui vous identifie, sans la page consultée et sans votre adresse IP.",
        "Si le site tombe en panne dans votre navigateur, celui-ci nous prévient avec trois codes seulement : le type de panne (une erreur dans notre code ou un fichier qui ne s'est pas chargé), la page du site concernée et la classe technique de l'erreur (par exemple « TypeError »), au plus une fois par type et par onglet. Le message d'erreur et ce que vous avez écrit ne sont jamais envoyés, et nous ne conservons pas votre adresse IP.",
    ]},
    "de": {"titulo": "Herkunft der Besuche und Leistung", "paragrafos": [
        "Um zu wissen, woher die Besuche kommen, erfassen wir die Herkunft jedes Besuchs in allgemeinen Kategorien (zum Beispiel „Suche“, „soziales Netzwerk“, „E-Mail“, „andere Website“ oder „direkt“) und, falls der Link ihn enthält, den Kampagnennamen (utm_source). Wir speichern nie die vollständige Adresse der Seite, von der Sie kommen, und auch nicht Ihre IP-Adresse.",
        "Wir messen außerdem anonym, wie die Website in Ihrem Browser abschneidet: wie lange die Seite bis zur Anzeige braucht, wie stark sich der Inhalt beim Laden verschiebt und wie lange die Reaktion auf einen Klick dauert. Das sind nur drei Zahlen (zum Beispiel „2,1 Sekunden“), einmal pro Besuch gesendet, ohne etwas, das Sie identifiziert, ohne die besuchte Seite und ohne Ihre IP-Adresse.",
        "Wenn die Website in Ihrem Browser versagt, meldet er uns nur drei Codes: die Art des Fehlers (ein Fehler in unserem Code oder eine Datei, die nicht geladen wurde), die betroffene Seite der Website und die technische Fehlerklasse (zum Beispiel „TypeError“), höchstens einmal pro Art und Tab. Die Fehlermeldung und das, was Sie geschrieben haben, werden nie gesendet, und Ihre IP-Adresse speichern wir nicht.",
    ]},
    "it": {"titulo": "Provenienza delle visite e prestazioni", "paragrafos": [
        "Per sapere da dove arrivano le visite, registriamo la provenienza di ciascuna in categorie generali (ad esempio «ricerca», «social network», «e-mail», «altro sito» o «diretta») e, se il link lo contiene, il nome della campagna (utm_source). Non conserviamo mai l'indirizzo completo della pagina da cui arrivi né il tuo indirizzo IP.",
        "Misuriamo anche, in forma anonima, le prestazioni del sito nel tuo browser: quanto impiega la pagina ad apparire, quanto si sposta il contenuto durante il caricamento e quanto impiega a rispondere a un clic. Sono solo tre numeri (ad esempio «2,1 secondi»), inviati una volta per visita, senza nulla che ti identifichi, senza la pagina vista e senza il tuo indirizzo IP.",
        "Se il sito si blocca nel tuo browser, questo ci avvisa con soli tre codici: il tipo di guasto (un errore nel nostro codice o un file che non si è caricato), la pagina del sito in cui è successo e la classe tecnica dell'errore (ad esempio «TypeError»), al massimo una volta per tipo e per scheda. Il messaggio dell'errore e ciò che hai scritto non vengono mai inviati, e non conserviamo il tuo indirizzo IP.",
    ]},
    "nl": {"titulo": "Herkomst van bezoeken en prestaties", "paragrafos": [
        "Om te weten waar bezoeken vandaan komen, registreren we de herkomst van elk bezoek in algemene categorieën (bijvoorbeeld “zoeken”, “sociaal netwerk”, “e-mail”, “andere site” of “direct”) en, als de link die bevat, de campagnenaam (utm_source). We bewaren nooit het volledige adres van de pagina waar u vandaan komt, noch uw IP-adres.",
        "We meten ook, anoniem, hoe de site presteert in uw browser: hoe lang de pagina erover doet om te verschijnen, hoeveel de inhoud verschuift tijdens het laden en hoe lang het duurt om op een klik te reageren. Het zijn slechts drie getallen (bijvoorbeeld “2,1 seconden”), eenmaal per bezoek verstuurd, zonder iets dat u identificeert, zonder de bekeken pagina en zonder uw IP-adres.",
        "Als de site in uw browser misgaat, meldt die ons dat met slechts drie codes: het soort fout (een fout in onze code of een bestand dat niet is geladen), de pagina van de site waar het gebeurde en de technische klasse van de fout (bijvoorbeeld “TypeError”), hoogstens één keer per soort en per tabblad. De foutmelding en wat u hebt geschreven worden nooit verstuurd, en we bewaren uw IP-adres niet.",
    ]},
    "pl": {"titulo": "Źródło wizyt i wydajność", "paragrafos": [
        "Aby wiedzieć, skąd przychodzą wizyty, zapisujemy źródło każdej z nich w ogólnych kategoriach (na przykład „wyszukiwarka”, „sieć społecznościowa”, „e-mail”, „inna strona” lub „bezpośrednio”) oraz, jeśli link go zawiera, nazwę kampanii (utm_source). Nigdy nie zapisujemy pełnego adresu strony, z której Państwo przychodzą, ani adresu IP.",
        "Mierzymy też anonimowo, jak strona działa w Państwa przeglądarce: ile czasu trwa jej pojawienie się, jak bardzo zawartość przesuwa się podczas ładowania i ile trwa reakcja na kliknięcie. To tylko trzy liczby (na przykład „2,1 sekundy”), wysyłane raz na wizytę, bez niczego, co Państwa identyfikuje, bez oglądanej strony i bez adresu IP.",
        "Jeśli strona zawiedzie w Państwa przeglądarce, ta powiadamia nas tylko trzema kodami: rodzaj awarii (błąd w naszym kodzie lub plik, który się nie wczytał), strona serwisu, na której to się stało, i techniczna klasa błędu (na przykład „TypeError”), najwyżej raz na rodzaj i na kartę. Komunikat błędu ani wpisane treści nigdy nie są wysyłane i nie zapisujemy adresu IP.",
    ]},
    "sv": {"titulo": "Varifrån besöken kommer och prestanda", "paragrafos": [
        "För att veta varifrån besöken kommer registrerar vi ursprunget för varje besök i allmänna kategorier (till exempel ”sökning”, ”socialt nätverk”, ”e-post”, ”annan webbplats” eller ”direkt”) och, om länken innehåller det, kampanjnamnet (utm_source). Vi sparar aldrig den fullständiga adressen till sidan du kom från och inte heller din IP-adress.",
        "Vi mäter också, anonymt, hur webbplatsen presterar i din webbläsare: hur lång tid sidan tar på sig att visas, hur mycket innehållet flyttar sig medan den laddas och hur lång tid det tar att svara på ett klick. Det är bara tre siffror (till exempel ”2,1 sekunder”), skickade en gång per besök, utan något som identifierar dig, utan sidan du såg och utan din IP-adress.",
        "Om webbplatsen slutar fungera i din webbläsare meddelar den oss med bara tre koder: typen av fel (ett fel i vår kod eller en fil som inte laddades), sidan på webbplatsen där det hände och felets tekniska klass (till exempel ”TypeError”), högst en gång per typ och flik. Felmeddelandet och det du har skrivit skickas aldrig, och vi sparar inte din IP-adress.",
    ]},
    "cs": {"titulo": "Původ návštěv a výkon", "paragrafos": [
        "Abychom věděli, odkud návštěvy přicházejí, zaznamenáváme původ každé z nich v obecných kategoriích (například „vyhledávání“, „sociální síť“, „e-mail“, „jiný web“ nebo „přímo“) a, pokud ho odkaz obsahuje, název kampaně (utm_source). Nikdy neukládáme úplnou adresu stránky, odkud přicházíte, ani vaši IP adresu.",
        "Anonymně také měříme, jak se web chová ve vašem prohlížeči: jak dlouho trvá, než se stránka zobrazí, jak moc se obsah při načítání posouvá a jak dlouho trvá odpověď na kliknutí. Jsou to jen tři čísla (například „2,1 sekundy“), odesílaná jednou za návštěvu, bez čehokoli, co by vás identifikovalo, bez zobrazené stránky a bez vaší IP adresy.",
        "Pokud web ve vašem prohlížeči selže, prohlížeč nám to oznámí jen třemi kódy: druh selhání (chyba v našem kódu nebo soubor, který se nenačetl), stránka webu, kde k němu došlo, a technická třída chyby (například „TypeError“), nejvýše jednou za druh a kartu. Chybová zpráva ani to, co jste napsali, se nikdy neodesílají a vaši IP adresu neukládáme.",
    ]},
    "ro": {"titulo": "Proveniența vizitelor și performanța", "paragrafos": [
        "Pentru a ști de unde vin vizitele, înregistrăm proveniența fiecăreia în categorii generale (de exemplu „căutare”, „rețea socială”, „e-mail”, „alt site” sau „directă”) și, dacă linkul îl conține, numele campaniei (utm_source). Nu păstrăm niciodată adresa completă a paginii de unde veniți și nici adresa dvs. IP.",
        "Măsurăm, de asemenea, anonim, cum se comportă site-ul în browserul dvs.: cât durează până apare pagina, cât se mișcă conținutul în timpul încărcării și cât durează să răspundă la un clic. Sunt doar trei numere (de exemplu „2,1 secunde”), trimise o dată pe vizită, fără nimic care să vă identifice, fără pagina văzută și fără adresa dvs. IP.",
        "Dacă site-ul se defectează în browserul dvs., acesta ne anunță doar prin trei coduri: tipul defecțiunii (o eroare în codul nostru sau un fișier care nu s-a încărcat), pagina site-ului în care s-a întâmplat și clasa tehnică a erorii (de exemplu „TypeError”), cel mult o dată pe tip și pe filă. Mesajul erorii și ceea ce ați scris nu sunt trimise niciodată și nu păstrăm adresa dvs. IP.",
    ]},
    "el": {"titulo": "Προέλευση των επισκέψεων και απόδοση", "paragrafos": [
        "Για να ξέρουμε από πού έρχονται οι επισκέψεις, καταγράφουμε την προέλευση κάθε μίας σε γενικές κατηγορίες (για παράδειγμα «αναζήτηση», «κοινωνικό δίκτυο», «e-mail», «άλλος ιστότοπος» ή «άμεση») και, αν ο σύνδεσμος την περιέχει, το όνομα της καμπάνιας (utm_source). Δεν αποθηκεύουμε ποτέ την πλήρη διεύθυνση της σελίδας από την οποία έρχεστε ούτε τη διεύθυνση IP σας.",
        "Μετράμε επίσης, ανώνυμα, πώς αποδίδει ο ιστότοπος στο πρόγραμμα περιήγησής σας: πόσο αργεί να εμφανιστεί η σελίδα, πόσο μετακινείται το περιεχόμενο κατά τη φόρτωση και πόσο αργεί να ανταποκριθεί σε ένα κλικ. Είναι μόνο τρεις αριθμοί (για παράδειγμα «2,1 δευτερόλεπτα»), που στέλνονται μία φορά ανά επίσκεψη, χωρίς τίποτα που να σας ταυτοποιεί, χωρίς τη σελίδα που είδατε και χωρίς τη διεύθυνση IP σας.",
        "Αν ο ιστότοπος παρουσιάσει βλάβη στο πρόγραμμα περιήγησής σας, εκείνο μας ειδοποιεί μόνο με τρεις κωδικούς: το είδος της βλάβης (ένα σφάλμα στον κώδικά μας ή ένα αρχείο που δεν φορτώθηκε), τη σελίδα του ιστότοπου όπου συνέβη και την τεχνική κατηγορία του σφάλματος (για παράδειγμα «TypeError»), το πολύ μία φορά ανά είδος και ανά καρτέλα. Το μήνυμα του σφάλματος και όσα γράψατε δεν στέλνονται ποτέ, και δεν αποθηκεύουμε τη διεύθυνση IP σας.",
    ]},
    "ru": {"titulo": "Откуда приходят посетители и производительность", "paragrafos": [
        "Чтобы знать, откуда приходят посетители, мы записываем источник каждого визита в общих категориях (например, «поиск», «социальная сеть», «e-mail», «другой сайт» или «напрямую») и, если ссылка его содержит, название кампании (utm_source). Мы никогда не сохраняем полный адрес страницы, с которой вы пришли, и ваш IP-адрес.",
        "Мы также анонимно измеряем, как сайт работает в вашем браузере: сколько времени страница появляется, насколько смещается содержимое при загрузке и сколько времени уходит на отклик на щелчок. Это всего три числа (например, «2,1 секунды»), отправляемые один раз за визит, без чего-либо, что вас идентифицирует, без просмотренной страницы и без вашего IP-адреса.",
        "Если сайт даёт сбой в вашем браузере, браузер сообщает нам об этом только тремя кодами: вид сбоя (ошибка в нашем коде или файл, который не загрузился), страница сайта, где это произошло, и технический класс ошибки (например, «TypeError»), не чаще одного раза на вид и на вкладку. Текст ошибки и то, что вы написали, никогда не отправляются, и ваш IP-адрес мы не храним.",
    ]},
    "tr": {"titulo": "Ziyaretlerin kaynağı ve performans", "paragrafos": [
        "Ziyaretlerin nereden geldiğini bilmek için her birinin kaynağını genel kategoriler halinde (örneğin “arama”, “sosyal ağ”, “e-posta”, “başka site” veya “doğrudan”) ve bağlantı taşıyorsa kampanya adını (utm_source) kaydederiz. Geldiğiniz sayfanın tam adresini ve IP adresinizi asla saklamayız.",
        "Ayrıca sitenin tarayıcınızda nasıl çalıştığını anonim olarak ölçeriz: sayfanın görünmesinin ne kadar sürdüğünü, yüklenirken içeriğin ne kadar kaydığını ve bir tıklamaya ne kadar sürede yanıt verdiğini. Bunlar yalnızca üç sayıdır (örneğin “2,1 saniye”), ziyaret başına bir kez gönderilir; sizi tanımlayan hiçbir şey, gördüğünüz sayfa ve IP adresiniz içermez.",
        "Site tarayıcınızda bozulursa tarayıcı bize yalnızca üç kodla haber verir: arızanın türü (kodumuzdaki bir hata veya yüklenmeyen bir dosya), sitenin hangi sayfasında olduğu ve hatanın teknik sınıfı (örneğin “TypeError”); her tür ve sekme için en fazla bir kez. Hata mesajı ve yazdıklarınız asla gönderilmez, IP adresinizi de saklamayız.",
    ]},
    "zh": {"titulo": "访问来源与性能", "paragrafos": [
        "为了了解访问从何而来，我们按一般类别记录每次访问的来源（例如“搜索”“社交网络”“电子邮件”“其他网站”或“直接访问”），如果链接带有活动名称（utm_source），也会记录。我们绝不保存您所来自页面的完整地址，也不保存您的 IP 地址。",
        "我们还会匿名测量网站在您浏览器中的表现：页面出现需要多长时间、加载时内容移动了多少，以及响应一次点击需要多长时间。这只有三个数字（例如“2.1 秒”），每次访问发送一次，不含任何可识别您的信息，也不含您看过的页面和您的 IP 地址。",
        "如果网站在您的浏览器中出现故障，浏览器只会用三个代码通知我们：故障类型（我们代码中的错误或未能加载的文件）、发生故障的网站页面，以及错误的技术类别（例如“TypeError”），每个标签页每种类型最多一次。错误消息和您填写的内容绝不会发送，我们也不保存您的 IP 地址。",
    ]},
    "ja": {"titulo": "訪問の流入元とパフォーマンス", "paragrafos": [
        "訪問がどこから来たかを知るため、各訪問の流入元を一般的なカテゴリ（たとえば「検索」「SNS」「メール」「その他のサイト」「直接」）で記録し、リンクに含まれていればキャンペーン名（utm_source）も記録します。訪問元ページの完全なアドレスやIPアドレスは保存しません。",
        "また、サイトがお使いのブラウザでどの程度動作するかを匿名で測定します：ページが表示されるまでの時間、読み込み中にコンテンツがどれだけ動くか、クリックへの応答にかかる時間です。数値は3つだけ（例：「2.1秒」）で、1回の訪問につき1度送信され、お客様を特定するものも、閲覧したページも、IPアドレスも含まれません。",
        "サイトがお使いのブラウザで不具合を起こした場合、ブラウザは3つのコードだけを当方に知らせます：不具合の種類（当サイトのコードのエラー、または読み込めなかったファイル）、発生したサイトのページ、エラーの技術的な分類（例：「TypeError」）です。種類ごとに1つのタブにつき最大1回です。エラーメッセージや入力した内容は決して送信されず、IPアドレスも保存しません。",
    ]},
    "ko": {"titulo": "방문 경로와 성능", "paragrafos": [
        "방문이 어디에서 오는지 알기 위해 각 방문의 경로를 일반적인 범주(예: “검색”, “소셜 네트워크”, “이메일”, “다른 사이트”, “직접”)로 기록하고, 링크에 포함되어 있으면 캠페인 이름(utm_source)도 기록합니다. 방문하신 이전 페이지의 전체 주소나 IP 주소는 절대 저장하지 않습니다.",
        "또한 웹사이트가 브라우저에서 어떻게 동작하는지 익명으로 측정합니다: 페이지가 나타나는 데 걸리는 시간, 로딩 중 콘텐츠가 움직이는 정도, 클릭에 반응하는 데 걸리는 시간입니다. 숫자 세 개(예: “2.1초”)뿐이며 방문당 한 번 전송되고, 사용자를 식별하는 정보도, 본 페이지도, IP 주소도 포함하지 않습니다.",
        "웹사이트가 브라우저에서 고장 나면 브라우저는 세 가지 코드로만 알려 줍니다: 고장의 종류(코드 오류 또는 불러오지 못한 파일), 고장이 난 사이트 페이지, 오류의 기술적 분류(예: “TypeError”)이며, 종류별로 탭당 최대 한 번입니다. 오류 메시지와 작성하신 내용은 절대 전송되지 않으며 IP 주소도 저장하지 않습니다.",
    ]},
    "hi": {"titulo": "विज़िट कहाँ से आती हैं और प्रदर्शन", "paragrafos": [
        "यह जानने के लिए कि विज़िट कहाँ से आती हैं, हम हर विज़िट का स्रोत सामान्य श्रेणियों में दर्ज करते हैं (जैसे “खोज”, “सोशल नेटवर्क”, “ईमेल”, “अन्य साइट” या “सीधे”) और, यदि लिंक में हो, तो अभियान का नाम (utm_source)। आप जिस पेज से आए उसका पूरा पता और आपका IP पता हम कभी सहेजते नहीं।",
        "हम गुमनाम रूप से यह भी मापते हैं कि साइट आपके ब्राउज़र में कैसा प्रदर्शन करती है: पेज दिखने में कितना समय लगता है, लोड होते समय सामग्री कितनी हिलती है और क्लिक का जवाब देने में कितना समय लगता है। ये केवल तीन संख्याएँ हैं (जैसे “2.1 सेकंड”), जो प्रति विज़िट एक बार भेजी जाती हैं, बिना ऐसी किसी चीज़ के जो आपको पहचाने, बिना देखे गए पेज के और बिना आपके IP पते के।",
        "यदि साइट आपके ब्राउज़र में गड़बड़ा जाए, तो ब्राउज़र हमें केवल तीन कोड से बताता है: गड़बड़ी का प्रकार (हमारे कोड में त्रुटि या कोई फ़ाइल जो लोड नहीं हुई), साइट का वह पेज जहाँ यह हुआ, और त्रुटि की तकनीकी श्रेणी (जैसे “TypeError”), हर प्रकार और हर टैब के लिए अधिकतम एक बार। त्रुटि का संदेश और आपका लिखा हुआ कभी नहीं भेजा जाता, और हम आपका IP पता नहीं सहेजते।",
    ]},
    "ca": {"titulo": "Origen de les visites i rendiment", "paragrafos": [
        "Per saber d'on vénen les visites, registrem l'origen de cadascuna en categories generals (per exemple «cerca», «xarxa social», «correu», «un altre lloc» o «directa») i, si l'enllaç el porta, el nom de campanya (utm_source). Mai no desem l'adreça completa de la pàgina d'on veniu ni la vostra adreça IP.",
        "També mesurem, de forma anònima, el rendiment del lloc al vostre navegador: quant triga a aparèixer la pàgina, quant es mou el contingut mentre carrega i quant triga a respondre a un clic. Són només tres números (per exemple «2,1 segons»), enviats un cop per visita, sense res que us identifiqui, sense la pàgina que heu vist i sense la vostra adreça IP.",
        "Si el lloc falla al vostre navegador, aquest ens avisa només amb tres codis: el tipus de fallada (un error al nostre codi o un fitxer que no s'ha carregat), la pàgina del lloc on ha passat i la classe tècnica de l'error (per exemple «TypeError»), com a màxim un cop per tipus i per pestanya. El missatge de l'error i el que heu escrit no s'envien mai, i no desem la vostra adreça IP.",
    ]},
    "uk": {"titulo": "Звідки приходять відвідувачі та продуктивність", "paragrafos": [
        "Щоб знати, звідки приходять відвідувачі, ми записуємо джерело кожного візиту в загальних категоріях (наприклад, «пошук», «соціальна мережа», «e-mail», «інший сайт» або «напряму») і, якщо посилання його містить, назву кампанії (utm_source). Ми ніколи не зберігаємо повну адресу сторінки, з якої ви прийшли, та вашу IP-адресу.",
        "Ми також анонімно вимірюємо, як сайт працює у вашому браузері: скільки часу з'являється сторінка, наскільки зміщується вміст під час завантаження і скільки триває відповідь на клік. Це лише три числа (наприклад, «2,1 секунди»), що надсилаються раз за візит, без нічого, що вас ідентифікує, без переглянутої сторінки та без вашої IP-адреси.",
        "Якщо сайт дає збій у вашому браузері, браузер повідомляє нам про це лише трьома кодами: вид збою (помилка в нашому коді або файл, який не завантажився), сторінка сайту, де це сталося, і технічний клас помилки (наприклад, «TypeError»), не більше одного разу на вид і на вкладку. Текст помилки та написане вами ніколи не надсилаються, і вашу IP-адресу ми не зберігаємо.",
    ]},
    "id": {"titulo": "Asal kunjungan dan kinerja", "paragrafos": [
        "Untuk mengetahui dari mana kunjungan berasal, kami mencatat asal tiap kunjungan dalam kategori umum (misalnya “pencarian”, “jejaring sosial”, “email”, “situs lain” atau “langsung”) dan, jika tautannya memuat, nama kampanye (utm_source). Kami tidak pernah menyimpan alamat lengkap halaman asal Anda maupun alamat IP Anda.",
        "Kami juga mengukur, secara anonim, kinerja situs di peramban Anda: berapa lama halaman muncul, seberapa banyak konten bergeser saat dimuat, dan berapa lama merespons sebuah klik. Hanya tiga angka (misalnya “2,1 detik”), dikirim sekali per kunjungan, tanpa sesuatu yang mengidentifikasi Anda, tanpa halaman yang Anda lihat dan tanpa alamat IP Anda.",
        "Jika situs bermasalah di peramban Anda, peramban memberi tahu kami hanya dengan tiga kode: jenis masalah (kesalahan dalam kode kami atau berkas yang tidak termuat), halaman situs tempat hal itu terjadi, dan kelas teknis kesalahannya (misalnya “TypeError”), paling banyak sekali per jenis dan per tab. Pesan kesalahan dan apa yang Anda tulis tidak pernah dikirim, dan kami tidak menyimpan alamat IP Anda.",
    ]},
    "vi": {"titulo": "Nguồn của các lượt truy cập và hiệu năng", "paragrafos": [
        "Để biết lượt truy cập đến từ đâu, chúng tôi ghi lại nguồn của từng lượt theo các nhóm chung (ví dụ “tìm kiếm”, “mạng xã hội”, “email”, “trang khác” hoặc “trực tiếp”) và, nếu liên kết có, tên chiến dịch (utm_source). Chúng tôi không bao giờ lưu địa chỉ đầy đủ của trang bạn đến từ đâu, cũng như địa chỉ IP của bạn.",
        "Chúng tôi cũng đo ẩn danh hiệu năng của trang trong trình duyệt của bạn: trang mất bao lâu để hiện ra, nội dung dịch chuyển bao nhiêu khi đang tải và mất bao lâu để phản hồi một cú nhấp. Chỉ có ba con số (ví dụ “2,1 giây”), gửi một lần mỗi lượt truy cập, không có gì định danh bạn, không có trang bạn xem và không có địa chỉ IP của bạn.",
        "Nếu trang gặp sự cố trong trình duyệt của bạn, trình duyệt chỉ báo cho chúng tôi bằng ba mã: loại sự cố (lỗi trong mã của chúng tôi hoặc một tệp không tải được), trang nơi xảy ra và lớp kỹ thuật của lỗi (ví dụ “TypeError”), tối đa một lần cho mỗi loại trên mỗi thẻ. Thông báo lỗi và những gì bạn viết không bao giờ được gửi đi, và chúng tôi không lưu địa chỉ IP của bạn.",
    ]},
}


def aplicar(pagina: dict, lingua: str) -> dict:
    """A página de privacidade com a secção da origem das visitas e do desempenho, no fim (`pagina` já copiada e preenchida)."""
    d = TEXTOS.get(lingua, TEXTOS["pt"])
    pagina["seccoes"].append({"titulo": d["titulo"], "paragrafos": list(d["paragrafos"])})
    return pagina


from core import ptbr  # noqa: E402

TEXTOS["pt-br"] = ptbr.derivar_tudo(TEXTOS["pt"])       # o português do Brasil deriva-se do de Portugal (core/ptbr.py)
