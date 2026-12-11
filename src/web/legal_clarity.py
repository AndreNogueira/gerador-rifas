"""O que a Política de privacidade diz sobre o Microsoft Clarity (análise de uso do site: sessões anónimas e mapas de calor).

O texto normal (`legal/<língua>.py`) promete «sem ferramentas de seguimento de terceiros» e «sem cookies de seguimento»: com o Clarity sempre ativo
isso deixa de ser verdade, por isso `textos_legais.pagina("privacidade", …)` troca, **sempre**, a 1.ª frase do Resumo (`RESUMO`) e a última do
parágrafo «No seu browser» (`COOKIES`), e acrescenta uma secção «Análise do site» (`SECCAO`). Um texto por língua (provisório como os restantes:
sem revisão nativa nem jurídica; em caso de divergência vale o português).

atalho: se `ADSENSE_CLIENTE` estiver também ativo, `legal_anuncios.aplicar` corre depois (em `textos_legais.pagina`) e troca de novo as mesmas duas
frases; como a troca é total (não soma texto), a menção aos anúncios ganha à do Clarity nessas duas frases — a secção «Análise do site» continua
sempre presente. Juntar as duas frases numa só, se um dia os dois estiverem ligados ao mesmo tempo em produção.
"""
from __future__ import annotations

from .legal_anuncios import trocar_primeira_frase, trocar_ultima_frase

TEXTOS: dict[str, dict] = {
    "pt": {
        "resumo": "Não há contas, nem anúncios; usamos o Microsoft Clarity para entender como o site é usado.",
        "cookies": "O único cookie de seguimento é o do Microsoft Clarity (ver «Análise do site»).",
        "seccao": {"titulo": "Análise do site", "paragrafos": [
            "Usamos o Microsoft Clarity, da Microsoft Corporation, para entender como o site é usado: grava sessões anónimas (cliques, deslocação do rato, páginas visitadas) e mostra mapas de calor agregados. Pode usar cookies e identificadores do seu navegador; não ligamos esses dados a nenhum ficheiro seu, à sua folha de rifas nem aos números gerados.",
            "O Clarity corre em todas as páginas públicas do site (nunca no painel de administração nem nos PDFs gerados). Saiba como a Microsoft trata os dados em privacy.microsoft.com/privacystatement e em clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "en": {
        "resumo": "There are no accounts and no ads; we use Microsoft Clarity to understand how the site is used.",
        "cookies": "The only tracking cookie is Microsoft Clarity's (see “Site analytics”).",
        "seccao": {"titulo": "Site analytics", "paragrafos": [
            "We use Microsoft Clarity, from Microsoft Corporation, to understand how the site is used: it records anonymous sessions (clicks, mouse movement, pages visited) and shows aggregated heatmaps. It may use cookies and identifiers from your browser; we never link that data to any file of yours, your raffle sheet or the generated numbers.",
            "Clarity runs on every public page of the site (never on the admin panel nor in the generated PDFs). Learn how Microsoft handles the data at privacy.microsoft.com/privacystatement and clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "es": {
        "resumo": "No hay cuentas ni anuncios; usamos Microsoft Clarity para entender cómo se usa el sitio.",
        "cookies": "La única cookie de seguimiento es la de Microsoft Clarity (vea «Análisis del sitio»).",
        "seccao": {"titulo": "Análisis del sitio", "paragrafos": [
            "Usamos Microsoft Clarity, de Microsoft Corporation, para entender cómo se usa el sitio: registra sesiones anónimas (clics, movimiento del ratón, páginas visitadas) y muestra mapas de calor agregados. Puede usar cookies e identificadores de su navegador; nunca relacionamos esos datos con ningún archivo suyo, su hoja de rifas ni los números generados.",
            "Clarity funciona en todas las páginas públicas del sitio (nunca en el panel de administración ni en los PDF generados). Sepa cómo trata Microsoft los datos en privacy.microsoft.com/privacystatement y clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "fr": {
        "resumo": "Il n'y a pas de comptes ni de publicités ; nous utilisons Microsoft Clarity pour comprendre comment le site est utilisé.",
        "cookies": "Le seul cookie de suivi est celui de Microsoft Clarity (voir « Analyse du site »).",
        "seccao": {"titulo": "Analyse du site", "paragrafos": [
            "Nous utilisons Microsoft Clarity, de Microsoft Corporation, pour comprendre comment le site est utilisé : il enregistre des sessions anonymes (clics, mouvements de la souris, pages visitées) et affiche des cartes de chaleur agrégées. Il peut utiliser des cookies et des identifiants de votre navigateur ; nous ne relions jamais ces données à vos fichiers, à votre feuille de tombola ni aux numéros générés.",
            "Clarity s'exécute sur toutes les pages publiques du site (jamais sur le panneau d'administration ni dans les PDF générés). Découvrez comment Microsoft traite les données sur privacy.microsoft.com/privacystatement et clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "de": {
        "resumo": "Es gibt keine Konten und keine Werbung; wir nutzen Microsoft Clarity, um zu verstehen, wie die Website genutzt wird.",
        "cookies": "Das einzige Tracking-Cookie ist das von Microsoft Clarity (siehe „Website-Analyse“).",
        "seccao": {"titulo": "Website-Analyse", "paragrafos": [
            "Wir nutzen Microsoft Clarity von Microsoft Corporation, um zu verstehen, wie die Website genutzt wird: Es zeichnet anonyme Sitzungen auf (Klicks, Mausbewegungen, besuchte Seiten) und zeigt aggregierte Heatmaps. Es kann Cookies und Kennungen Ihres Browsers verwenden; wir verknüpfen diese Daten nie mit einer Ihrer Dateien, Ihrem Rifa-Blatt oder den erzeugten Nummern.",
            "Clarity läuft auf allen öffentlichen Seiten der Website (nie im Admin-Bereich oder in den erzeugten PDFs). Erfahren Sie, wie Microsoft die Daten behandelt, unter privacy.microsoft.com/privacystatement und clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "it": {
        "resumo": "Non ci sono account né pubblicità; usiamo Microsoft Clarity per capire come viene usato il sito.",
        "cookies": "L'unico cookie di tracciamento è quello di Microsoft Clarity (vedi «Analisi del sito»).",
        "seccao": {"titulo": "Analisi del sito", "paragrafos": [
            "Usiamo Microsoft Clarity, di Microsoft Corporation, per capire come viene usato il sito: registra sessioni anonime (clic, movimento del mouse, pagine visitate) e mostra mappe di calore aggregate. Può usare cookie e identificatori del tuo browser; non colleghiamo mai questi dati a nessun tuo file, al tuo foglio di rifas né ai numeri generati.",
            "Clarity funziona su tutte le pagine pubbliche del sito (mai nel pannello di amministrazione né nei PDF generati). Scopri come Microsoft tratta i dati su privacy.microsoft.com/privacystatement e clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "nl": {
        "resumo": "Er zijn geen accounts en geen advertenties; we gebruiken Microsoft Clarity om te begrijpen hoe de site wordt gebruikt.",
        "cookies": "Het enige trackingcookie is dat van Microsoft Clarity (zie “Siteanalyse”).",
        "seccao": {"titulo": "Siteanalyse", "paragrafos": [
            "We gebruiken Microsoft Clarity, van Microsoft Corporation, om te begrijpen hoe de site wordt gebruikt: het registreert anonieme sessies (klikken, muisbewegingen, bezochte pagina's) en toont samengevoegde heatmaps. Het kan cookies en identificatoren van uw browser gebruiken; we koppelen die gegevens nooit aan een van uw bestanden, uw lotenvel of de gegenereerde nummers.",
            "Clarity draait op alle openbare pagina's van de site (nooit in het beheerpaneel of in de gegenereerde PDF's). Lees hoe Microsoft de gegevens behandelt op privacy.microsoft.com/privacystatement en clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "pl": {
        "resumo": "Nie ma kont ani reklam; używamy Microsoft Clarity, aby zrozumieć, jak korzysta się z witryny.",
        "cookies": "Jedynym plikiem cookie do śledzenia jest plik Microsoft Clarity (zob. „Analiza witryny”).",
        "seccao": {"titulo": "Analiza witryny", "paragrafos": [
            "Używamy Microsoft Clarity firmy Microsoft Corporation, aby zrozumieć, jak korzysta się z witryny: nagrywa anonimowe sesje (kliknięcia, ruch myszy, odwiedzone strony) i pokazuje zagregowane mapy ciepła. Może używać plików cookie i identyfikatorów przeglądarki; nigdy nie łączymy tych danych z żadnym Państwa plikiem, kartą loterii ani wygenerowanymi numerami.",
            "Clarity działa na wszystkich publicznych stronach witryny (nigdy w panelu administracyjnym ani w generowanych plikach PDF). Dowiedz się, jak Microsoft przetwarza dane, na privacy.microsoft.com/privacystatement i clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "sv": {
        "resumo": "Det finns inga konton och ingen reklam; vi använder Microsoft Clarity för att förstå hur webbplatsen används.",
        "cookies": "Den enda spårningscookien är Microsoft Claritys (se ”Webbplatsanalys”).",
        "seccao": {"titulo": "Webbplatsanalys", "paragrafos": [
            "Vi använder Microsoft Clarity, från Microsoft Corporation, för att förstå hur webbplatsen används: det spelar in anonyma sessioner (klick, musrörelser, besökta sidor) och visar aggregerade värmekartor. Det kan använda cookies och identifierare från din webbläsare; vi kopplar aldrig dessa uppgifter till någon av dina filer, ditt lottblad eller de genererade numren.",
            "Clarity körs på alla offentliga sidor på webbplatsen (aldrig i administrationspanelen eller i de genererade PDF-filerna). Läs om hur Microsoft hanterar uppgifterna på privacy.microsoft.com/privacystatement och clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "cs": {
        "resumo": "Neexistují žádné účty ani reklamy; používáme Microsoft Clarity, abychom pochopili, jak se web používá.",
        "cookies": "Jediným sledovacím cookie je cookie Microsoft Clarity (viz „Analýza webu“).",
        "seccao": {"titulo": "Analýza webu", "paragrafos": [
            "Používáme Microsoft Clarity od Microsoft Corporation, abychom pochopili, jak se web používá: zaznamenává anonymní relace (kliknutí, pohyb myši, navštívené stránky) a zobrazuje agregované teplotní mapy. Může používat cookies a identifikátory vašeho prohlížeče; tyto údaje nikdy nespojujeme s žádným vaším souborem, losovacím listem ani s vygenerovanými čísly.",
            "Clarity běží na všech veřejných stránkách webu (nikdy v administrátorském panelu ani ve vygenerovaných PDF). Zjistěte, jak Microsoft nakládá s údaji, na privacy.microsoft.com/privacystatement a clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "ro": {
        "resumo": "Nu există conturi și nici reclame; folosim Microsoft Clarity pentru a înțelege cum este folosit site-ul.",
        "cookies": "Singurul cookie de urmărire este cel al Microsoft Clarity (vezi „Analiza site-ului”).",
        "seccao": {"titulo": "Analiza site-ului", "paragrafos": [
            "Folosim Microsoft Clarity, de la Microsoft Corporation, pentru a înțelege cum este folosit site-ul: înregistrează sesiuni anonime (clicuri, mișcarea mouse-ului, paginile vizitate) și arată hărți termice agregate. Poate folosi cookie-uri și identificatori ai browserului dvs.; nu legăm niciodată aceste date de vreun fișier al dvs., de foaia de tombolă sau de numerele generate.",
            "Clarity funcționează pe toate paginile publice ale site-ului (niciodată în panoul de administrare sau în PDF-urile generate). Vedeți cum gestionează Microsoft datele la privacy.microsoft.com/privacystatement și clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "el": {
        "resumo": "Δεν υπάρχουν λογαριασμοί ούτε διαφημίσεις· χρησιμοποιούμε το Microsoft Clarity για να κατανοήσουμε πώς χρησιμοποιείται ο ιστότοπος.",
        "cookies": "Το μόνο cookie παρακολούθησης είναι αυτό του Microsoft Clarity (δείτε «Ανάλυση ιστότοπου»).",
        "seccao": {"titulo": "Ανάλυση ιστότοπου", "paragrafos": [
            "Χρησιμοποιούμε το Microsoft Clarity, της Microsoft Corporation, για να κατανοήσουμε πώς χρησιμοποιείται ο ιστότοπος: καταγράφει ανώνυμες συνεδρίες (κλικ, κίνηση ποντικιού, σελίδες που επισκεφθήκατε) και εμφανίζει συναθροισμένους χάρτες θερμότητας. Μπορεί να χρησιμοποιεί cookies και αναγνωριστικά του προγράμματος περιήγησής σας· δεν συνδέουμε ποτέ αυτά τα δεδομένα με κανένα αρχείο σας, το φυλλάδιο λαχειοφόρου σας ή τους αριθμούς που δημιουργούνται.",
            "Το Clarity λειτουργεί σε όλες τις δημόσιες σελίδες του ιστότοπου (ποτέ στον πίνακα διαχείρισης ούτε στα PDF που δημιουργούνται). Μάθετε πώς η Microsoft χειρίζεται τα δεδομένα στο privacy.microsoft.com/privacystatement και στο clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "ru": {
        "resumo": "Нет учётных записей и нет рекламы; мы используем Microsoft Clarity, чтобы понять, как используется сайт.",
        "cookies": "Единственный файл cookie для отслеживания — это файл Microsoft Clarity (см. «Аналитика сайта»).",
        "seccao": {"titulo": "Аналитика сайта", "paragrafos": [
            "Мы используем Microsoft Clarity от Microsoft Corporation, чтобы понять, как используется сайт: он записывает анонимные сессии (клики, движение мыши, посещённые страницы) и показывает агрегированные тепловые карты. Он может использовать файлы cookie и идентификаторы вашего браузера; мы никогда не связываем эти данные ни с каким вашим файлом, листом розыгрыша или сгенерированными номерами.",
            "Clarity работает на всех публичных страницах сайта (никогда в панели администратора и в сгенерированных PDF). Узнайте, как Microsoft обрабатывает данные, на privacy.microsoft.com/privacystatement и clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "tr": {
        "resumo": "Hesap yoktur, reklam yoktur; sitenin nasıl kullanıldığını anlamak için Microsoft Clarity kullanıyoruz.",
        "cookies": "Tek takip çerezi Microsoft Clarity'ninkidir (bkz. “Site analizi”).",
        "seccao": {"titulo": "Site analizi", "paragrafos": [
            "Sitenin nasıl kullanıldığını anlamak için Microsoft Corporation'a ait Microsoft Clarity'yi kullanıyoruz: anonim oturumları (tıklamalar, fare hareketi, ziyaret edilen sayfalar) kaydeder ve toplu ısı haritaları gösterir. Tarayıcınızdan çerezler ve tanımlayıcılar kullanabilir; bu verileri asla sizin hiçbir dosyanızla, çekiliş sayfanızla veya oluşturulan numaralarla ilişkilendirmeyiz.",
            "Clarity, sitenin tüm genel sayfalarında çalışır (yönetim panelinde veya oluşturulan PDF'lerde asla çalışmaz). Microsoft'un verileri nasıl işlediğini privacy.microsoft.com/privacystatement ve clarity.microsoft.com/docs/privacy-faq adreslerinde öğrenin.",
        ]},
    },
    "zh": {
        "resumo": "没有帐户，也没有广告；我们使用 Microsoft Clarity 来了解网站的使用情况。",
        "cookies": "唯一的追踪 Cookie 是 Microsoft Clarity 的（见「网站分析」）。",
        "seccao": {"titulo": "网站分析", "paragrafos": [
            "我们使用 Microsoft Corporation 的 Microsoft Clarity 来了解网站的使用情况：它会记录匿名会话（点击、鼠标移动、访问过的页面）并显示汇总的热图。它可能使用您浏览器的 Cookie 和标识符；我们绝不会将这些数据与您的任何文件、您的抽奖表或生成的号码关联起来。",
            "Clarity 在网站的所有公开页面上运行（从不在管理面板或生成的 PDF 中运行）。请在 privacy.microsoft.com/privacystatement 和 clarity.microsoft.com/docs/privacy-faq 了解 Microsoft 如何处理数据。",
        ]},
    },
    "ja": {
        "resumo": "アカウントも広告もありません。サイトの使われ方を理解するために Microsoft Clarity を使用しています。",
        "cookies": "唯一の追跡用クッキーは Microsoft Clarity のものです（「サイト分析」を参照）。",
        "seccao": {"titulo": "サイト分析", "paragrafos": [
            "サイトの使われ方を理解するために、Microsoft Corporation の Microsoft Clarity を使用しています。匿名のセッション（クリック、マウスの動き、閲覧したページ）を記録し、集計されたヒートマップを表示します。お使いのブラウザのクッキーや識別子を使用する場合がありますが、このデータをお客様のファイル、ラッフルシート、生成された番号と結び付けることはありません。",
            "Clarity はサイトの公開ページすべてで動作します（管理パネルや生成された PDF では動作しません）。Microsoft がデータをどのように扱うかは、privacy.microsoft.com/privacystatement と clarity.microsoft.com/docs/privacy-faq をご覧ください。",
        ]},
    },
    "ko": {
        "resumo": "계정도 없고 광고도 없습니다. 사이트가 어떻게 사용되는지 이해하기 위해 Microsoft Clarity를 사용합니다.",
        "cookies": "유일한 추적 쿠키는 Microsoft Clarity의 쿠키입니다(“사이트 분석” 참조).",
        "seccao": {"titulo": "사이트 분석", "paragrafos": [
            "사이트가 어떻게 사용되는지 이해하기 위해 Microsoft Corporation의 Microsoft Clarity를 사용합니다. 익명 세션(클릭, 마우스 이동, 방문한 페이지)을 기록하고 집계된 히트맵을 보여줍니다. 브라우저의 쿠키와 식별자를 사용할 수 있으며, 이 데이터를 귀하의 파일, 응모권 시트 또는 생성된 번호와 연결하지 않습니다.",
            "Clarity는 사이트의 모든 공개 페이지에서 실행됩니다(관리자 패널이나 생성된 PDF에서는 실행되지 않습니다). Microsoft가 데이터를 처리하는 방식은 privacy.microsoft.com/privacystatement 및 clarity.microsoft.com/docs/privacy-faq에서 확인하세요.",
        ]},
    },
    "hi": {
        "resumo": "कोई खाता नहीं है और कोई विज्ञापन नहीं है; हम यह समझने के लिए Microsoft Clarity का उपयोग करते हैं कि साइट का उपयोग कैसे किया जाता है।",
        "cookies": "एकमात्र ट्रैकिंग कुकी Microsoft Clarity की है (देखें “साइट विश्लेषण”)।",
        "seccao": {"titulo": "साइट विश्लेषण", "paragrafos": [
            "हम यह समझने के लिए Microsoft Corporation के Microsoft Clarity का उपयोग करते हैं कि साइट का उपयोग कैसे किया जाता है: यह गुमनाम सत्र (क्लिक, माउस की गति, देखे गए पेज) रिकॉर्ड करता है और समूहीकृत हीटमैप दिखाता है। यह आपके ब्राउज़र से कुकीज़ और पहचानकर्ताओं का उपयोग कर सकता है; हम इस डेटा को कभी भी आपकी किसी फ़ाइल, आपकी रैफल शीट या जनरेट किए गए नंबरों से नहीं जोड़ते।",
            "Clarity साइट के सभी सार्वजनिक पेजों पर चलता है (कभी भी एडमिन पैनल या जनरेट किए गए PDF में नहीं)। जानें कि Microsoft डेटा को कैसे संभालता है privacy.microsoft.com/privacystatement और clarity.microsoft.com/docs/privacy-faq पर।",
        ]},
    },
    "ca": {
        "resumo": "No hi ha comptes ni anuncis; utilitzem Microsoft Clarity per entendre com s'utilitza el lloc.",
        "cookies": "L'única galeta de seguiment és la de Microsoft Clarity (vegeu «Anàlisi del lloc»).",
        "seccao": {"titulo": "Anàlisi del lloc", "paragrafos": [
            "Utilitzem Microsoft Clarity, de Microsoft Corporation, per entendre com s'utilitza el lloc: enregistra sessions anònimes (clics, moviment del ratolí, pàgines visitades) i mostra mapes de calor agregats. Pot utilitzar galetes i identificadors del vostre navegador; mai no relacionem aquestes dades amb cap fitxer vostre, el vostre full de rifa ni els números generats.",
            "Clarity funciona a totes les pàgines públiques del lloc (mai al tauler d'administració ni als PDF generats). Descobriu com Microsoft tracta les dades a privacy.microsoft.com/privacystatement i clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "uk": {
        "resumo": "Немає облікових записів і немає реклами; ми використовуємо Microsoft Clarity, щоб зрозуміти, як використовується сайт.",
        "cookies": "Єдиний відстежувальний файл cookie — це файл Microsoft Clarity (див. «Аналітика сайту»).",
        "seccao": {"titulo": "Аналітика сайту", "paragrafos": [
            "Ми використовуємо Microsoft Clarity від Microsoft Corporation, щоб зрозуміти, як використовується сайт: він записує анонімні сесії (кліки, рух миші, відвідані сторінки) і показує агреговані теплові карти. Він може використовувати файли cookie та ідентифікатори вашого браузера; ми ніколи не пов'язуємо ці дані з жодним вашим файлом, аркушем лотереї чи згенерованими номерами.",
            "Clarity працює на всіх публічних сторінках сайту (ніколи в панелі адміністратора чи у згенерованих PDF). Дізнайтеся, як Microsoft обробляє дані, на privacy.microsoft.com/privacystatement та clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "id": {
        "resumo": "Tidak ada akun dan tidak ada iklan; kami menggunakan Microsoft Clarity untuk memahami bagaimana situs digunakan.",
        "cookies": "Satu-satunya cookie pelacakan adalah milik Microsoft Clarity (lihat “Analitik situs”).",
        "seccao": {"titulo": "Analitik situs", "paragrafos": [
            "Kami menggunakan Microsoft Clarity, dari Microsoft Corporation, untuk memahami bagaimana situs digunakan: ia merekam sesi anonim (klik, gerakan mouse, halaman yang dikunjungi) dan menampilkan peta panas agregat. Ia dapat menggunakan cookie dan pengenal dari peramban Anda; kami tidak pernah menghubungkan data tersebut dengan berkas Anda, lembar undian Anda, atau nomor yang dihasilkan.",
            "Clarity berjalan di semua halaman publik situs (tidak pernah di panel admin maupun di PDF yang dihasilkan). Pelajari cara Microsoft menangani data di privacy.microsoft.com/privacystatement dan clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
    "vi": {
        "resumo": "Không có tài khoản và không có quảng cáo; chúng tôi dùng Microsoft Clarity để hiểu cách trang web được sử dụng.",
        "cookies": "Cookie theo dõi duy nhất là cookie của Microsoft Clarity (xem “Phân tích trang web”).",
        "seccao": {"titulo": "Phân tích trang web", "paragrafos": [
            "Chúng tôi dùng Microsoft Clarity, của Microsoft Corporation, để hiểu cách trang web được sử dụng: nó ghi lại các phiên ẩn danh (nhấp chuột, di chuyển chuột, các trang đã xem) và hiển thị bản đồ nhiệt tổng hợp. Nó có thể dùng cookie và số nhận dạng từ trình duyệt của bạn; chúng tôi không bao giờ liên kết dữ liệu đó với bất kỳ tệp nào của bạn, tờ vé số của bạn hay các số đã tạo.",
            "Clarity chạy trên mọi trang công khai của trang web (không bao giờ chạy trong bảng quản trị hay trong các PDF được tạo ra). Tìm hiểu cách Microsoft xử lý dữ liệu tại privacy.microsoft.com/privacystatement và clarity.microsoft.com/docs/privacy-faq.",
        ]},
    },
}


def aplicar(pagina: dict, lingua: str) -> dict:
    """A página de privacidade com o Microsoft Clarity (`pagina` já copiada e preenchida; devolve-a alterada)."""
    d = TEXTOS.get(lingua, TEXTOS["pt"])
    seccoes = pagina["seccoes"]
    seccoes[0]["paragrafos"][0] = trocar_primeira_frase(seccoes[0]["paragrafos"][0], d["resumo"])
    seccoes[2]["paragrafos"][-1] = trocar_ultima_frase(seccoes[2]["paragrafos"][-1], d["cookies"])
    seccoes.append({"titulo": d["seccao"]["titulo"], "paragrafos": list(d["seccao"]["paragrafos"])})
    return pagina


from core import ptbr  # noqa: E402

TEXTOS["pt-br"] = ptbr.derivar_tudo(TEXTOS["pt"])       # o português do Brasil deriva-se do de Portugal (core/ptbr.py)
