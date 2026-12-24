"""O que a Política de privacidade diz sobre os cookies das preferências (bloco B6: `frontend/src/preferencias.ts`, `preferencias.py`).

A língua, o tema visual e o modo claro/escuro passaram do armazenamento local para cookies primários (`rifas_lingua`, `rifas_visual`,
`rifas_tema`, mais `rifas_aviso` para não repetir o aviso). O texto normal (`legal/<língua>.py`) ainda diz, na 1.ª frase do parágrafo «No seu
browser», que essas preferências ficam no armazenamento local: `textos_legais.pagina("privacidade", …)` troca **sempre** essa frase (`browser`:
ficam lá os valores do formulário e os rascunhos das outras páginas) e põe antes dela um parágrafo sobre os cookies (`cookies`). Corre antes dos anúncios, que
trocam a ÚLTIMA frase do último parágrafo dessa secção (a do «sem cookies de seguimento»): por isso o parágrafo novo entra no início.
Um texto por língua (provisório como os restantes: sem revisão nativa nem jurídica; em caso de divergência vale o português).
"""
from __future__ import annotations

from .legal_anuncios import trocar_primeira_frase

TEXTOS: dict[str, dict[str, str]] = {
    "pt": {
        "browser": "Guardamos no seu browser (armazenamento local) os últimos valores do formulário e os rascunhos do preçário, do cartaz, do calendário de atividades, das etiquetas e do editor de templates; ficam lá até os mudar ou até apagar os dados deste site no browser.",
        "cookies": "As suas preferências (a língua, o tema visual e o modo claro ou escuro) ficam em cookies deste site no seu browser (rifas_lingua, rifas_visual e rifas_tema), mais um (rifas_aviso) que só lembra que já viu o aviso sobre eles. Guardam apenas o código do que escolheu (por exemplo «en» ou «escuro»), duram um ano e não servem para o identificar nem para seguimento. O nosso servidor só lê o da língua: quem abre a página inicial em português depois de ter escolhido outra língua é levado para essa. Escolher a opção automática apaga o cookie correspondente, e «Esquecer as minhas escolhas», no aviso, apaga-os todos.",
    },
    "en": {
        "browser": "We store in your browser (local storage) the last form values and the drafts of the price list, poster, activity calendar, labels and template editor; they stay there until you change them or delete this site's data in the browser.",
        "cookies": "Your preferences (the language, the visual theme and light or dark mode) are kept in this site's cookies in your browser (rifas_lingua, rifas_visual and rifas_tema), plus one (rifas_aviso) that only remembers you have seen the notice about them. They hold only the code of what you chose (for example “en” or “escuro”), last one year and are not used to identify you or to track you. Our server only reads the language one: if you open the Portuguese home page after choosing another language, you are taken to that one. Choosing the automatic option deletes the matching cookie, and “Forget my choices”, in the notice, deletes them all.",
    },
    "es": {
        "browser": "Guardamos en su navegador (almacenamiento local) los últimos valores del formulario y los borradores de la lista de precios, del cartel, del calendario de actividades, de las etiquetas y del editor de plantillas; se quedan ahí hasta que los cambie o borre los datos de este sitio en el navegador.",
        "cookies": "Sus preferencias (el idioma, el tema visual y el modo claro u oscuro) se guardan en cookies de este sitio en su navegador (rifas_lingua, rifas_visual y rifas_tema), más una (rifas_aviso) que solo recuerda que ya vio el aviso sobre ellas. Guardan solo el código de lo que eligió (por ejemplo «en» o «escuro»), duran un año y no sirven para identificarle ni para seguimiento. Nuestro servidor solo lee la del idioma: si abre la página de inicio en portugués después de haber elegido otro idioma, se le lleva a ese. Elegir la opción automática borra la cookie correspondiente, y «Olvidar mis elecciones», en el aviso, las borra todas.",
    },
    "fr": {
        "browser": "Nous conservons dans votre navigateur (stockage local) les dernières valeurs du formulaire et les brouillons du tarif, de l'affiche, du calendrier d'activités, des étiquettes et de l'éditeur de modèles ; ils y restent jusqu'à ce que vous les changiez ou que vous effaciez les données de ce site dans le navigateur.",
        "cookies": "Vos préférences (la langue, le thème visuel et le mode clair ou sombre) sont conservées dans des cookies de ce site dans votre navigateur (rifas_lingua, rifas_visual et rifas_tema), plus un (rifas_aviso) qui retient seulement que vous avez vu l'avis à leur sujet. Ils ne contiennent que le code de votre choix (par exemple « en » ou « escuro »), durent un an et ne servent ni à vous identifier ni à vous suivre. Notre serveur ne lit que celui de la langue : si vous ouvrez la page d'accueil en portugais après avoir choisi une autre langue, vous êtes redirigé vers celle-ci. Choisir l'option automatique supprime le cookie correspondant, et « Oublier mes choix », dans l'avis, les supprime tous.",
    },
    "de": {
        "browser": "Wir speichern in Ihrem Browser (lokaler Speicher) die letzten Formularwerte und die Entwürfe der Preisliste, des Plakats, des Veranstaltungskalenders, der Etiketten und des Vorlageneditors; sie bleiben dort, bis Sie sie ändern oder die Daten dieser Website im Browser löschen.",
        "cookies": "Ihre Einstellungen (Sprache, Design und heller oder dunkler Modus) liegen in Cookies dieser Website in Ihrem Browser (rifas_lingua, rifas_visual und rifas_tema), dazu eines (rifas_aviso), das sich nur merkt, dass Sie den Hinweis dazu gesehen haben. Sie enthalten nur den Code Ihrer Auswahl (zum Beispiel „en“ oder „escuro“), gelten ein Jahr und dienen weder dazu, Sie zu identifizieren, noch zum Tracking. Unser Server liest nur das Sprach-Cookie: Wer die portugiesische Startseite öffnet, nachdem er eine andere Sprache gewählt hat, wird zu dieser weitergeleitet. Die automatische Option zu wählen löscht das jeweilige Cookie, und „Meine Auswahl vergessen“ im Hinweis löscht alle.",
    },
    "it": {
        "browser": "Conserviamo nel suo browser (archiviazione locale) gli ultimi valori del modulo e le bozze del listino, della locandina, del calendario delle attività, delle etichette e dell'editor di modelli; restano lì finché non li cambia o non cancella i dati di questo sito nel browser.",
        "cookies": "Le sue preferenze (la lingua, il tema visivo e la modalità chiara o scura) restano in cookie di questo sito nel suo browser (rifas_lingua, rifas_visual e rifas_tema), più uno (rifas_aviso) che ricorda solo che ha già visto l'avviso che li riguarda. Contengono solo il codice di ciò che ha scelto (per esempio «en» o «escuro»), durano un anno e non servono a identificarla né a tracciarla. Il nostro server legge solo quello della lingua: chi apre la pagina iniziale in portoghese dopo aver scelto un'altra lingua viene portato a quella. Scegliere l'opzione automatica cancella il cookie corrispondente, e «Dimentica le mie scelte», nell'avviso, li cancella tutti.",
    },
    "nl": {
        "browser": "We bewaren in uw browser (lokale opslag) de laatste formulierwaarden en de concepten van de prijslijst, de poster, de activiteitenkalender, de etiketten en de sjablooneditor; ze blijven daar tot u ze wijzigt of de gegevens van deze site in de browser wist.",
        "cookies": "Uw voorkeuren (de taal, het thema en de lichte of donkere modus) staan in cookies van deze site in uw browser (rifas_lingua, rifas_visual en rifas_tema), plus één (rifas_aviso) die alleen onthoudt dat u de melding erover al hebt gezien. Ze bevatten alleen de code van uw keuze (bijvoorbeeld ‘en’ of ‘escuro’), blijven één jaar en dienen niet om u te identificeren of te volgen. Onze server leest alleen die van de taal: wie de Portugese startpagina opent nadat hij een andere taal heeft gekozen, wordt naar die taal gebracht. De automatische optie kiezen wist de bijbehorende cookie, en ‘Mijn keuzes vergeten’ in de melding wist ze allemaal.",
    },
    "pl": {
        "browser": "W Twojej przeglądarce (pamięć lokalna) zapisujemy ostatnie wartości formularza oraz szkice cennika, plakatu, kalendarza wydarzeń, etykiet i edytora szablonów; pozostają tam, dopóki ich nie zmienisz lub nie usuniesz danych tej strony w przeglądarce.",
        "cookies": "Twoje preferencje (język, motyw i tryb jasny lub ciemny) są przechowywane w plikach cookie tej witryny w Twojej przeglądarce (rifas_lingua, rifas_visual i rifas_tema), oraz w jednym (rifas_aviso), który pamięta tylko, że widziałeś już informację o nich. Zawierają wyłącznie kod tego, co wybrałeś (na przykład „en” lub „escuro”), są ważne rok i nie służą do identyfikowania ani śledzenia. Nasz serwer odczytuje tylko plik języka: kto otworzy stronę główną po portugalsku po wybraniu innego języka, zostanie przeniesiony do tego języka. Wybranie opcji automatycznej usuwa odpowiedni plik cookie, a „Zapomnij moje wybory” w informacji usuwa wszystkie.",
    },
    "sv": {
        "browser": "Vi sparar i din webbläsare (lokal lagring) de senaste formulärvärdena och utkasten till prislistan, affischen, aktivitetskalendern, etiketterna och mallredigeraren; de ligger kvar tills du ändrar dem eller raderar den här webbplatsens data i webbläsaren.",
        "cookies": "Dina inställningar (språk, tema och ljust eller mörkt läge) sparas i den här webbplatsens kakor i din webbläsare (rifas_lingua, rifas_visual och rifas_tema), plus en (rifas_aviso) som bara kommer ihåg att du har sett meddelandet om dem. De innehåller bara koden för det du valde (till exempel ”en” eller ”escuro”), gäller i ett år och används inte för att identifiera eller spåra dig. Vår server läser bara språkkakan: den som öppnar startsidan på portugisiska efter att ha valt ett annat språk skickas till det språket. Att välja det automatiska alternativet tar bort motsvarande kaka, och ”Glöm mina val” i meddelandet tar bort alla.",
    },
    "cs": {
        "browser": "Ve vašem prohlížeči (místní úložiště) ukládáme poslední hodnoty formuláře a koncepty ceníku, plakátu, kalendáře akcí, štítků a editoru šablon; zůstávají tam, dokud je nezměníte nebo v prohlížeči nesmažete data tohoto webu.",
        "cookies": "Vaše předvolby (jazyk, motiv a světlý nebo tmavý režim) jsou uloženy v cookies tohoto webu ve vašem prohlížeči (rifas_lingua, rifas_visual a rifas_tema), plus v jedné (rifas_aviso), která si jen pamatuje, že jste už viděli upozornění na ně. Obsahují jen kód toho, co jste zvolili (například „en“ nebo „escuro“), platí jeden rok a neslouží k vaší identifikaci ani ke sledování. Náš server čte jen cookie jazyka: kdo otevře úvodní stránku v portugalštině poté, co si zvolil jiný jazyk, je přesměrován na něj. Volba automatické možnosti příslušnou cookie smaže a „Zapomenout mé volby“ v upozornění smaže všechny.",
    },
    "ro": {
        "browser": "Păstrăm în browserul dvs. (stocare locală) ultimele valori ale formularului și ciornele listei de prețuri, afișului, calendarului de activități, etichetelor și editorului de șabloane; rămân acolo până le schimbați sau ștergeți datele acestui site din browser.",
        "cookies": "Preferințele dvs. (limba, tema vizuală și modul luminos sau întunecat) sunt păstrate în cookie-uri ale acestui site în browserul dvs. (rifas_lingua, rifas_visual și rifas_tema), plus unul (rifas_aviso) care reține doar că ați văzut deja anunțul despre ele. Conțin doar codul a ceea ce ați ales (de exemplu „en” sau „escuro”), durează un an și nu servesc nici la identificarea, nici la urmărirea dvs. Serverul nostru citește doar cookie-ul limbii: cine deschide pagina principală în portugheză după ce a ales altă limbă este dus la aceasta. Alegerea opțiunii automate șterge cookie-ul respectiv, iar „Uită alegerile mele”, din anunț, le șterge pe toate.",
    },
    "el": {
        "browser": "Αποθηκεύουμε στον περιηγητή σας (τοπική αποθήκευση) τις τελευταίες τιμές της φόρμας και τα πρόχειρα του τιμοκαταλόγου, της αφίσας, του ημερολογίου δραστηριοτήτων, των ετικετών και του επεξεργαστή προτύπων· μένουν εκεί ώσπου να τα αλλάξετε ή να διαγράψετε τα δεδομένα αυτού του ιστότοπου στον περιηγητή.",
        "cookies": "Οι προτιμήσεις σας (η γλώσσα, το οπτικό θέμα και η φωτεινή ή σκοτεινή λειτουργία) φυλάσσονται σε cookies αυτού του ιστότοπου στον περιηγητή σας (rifas_lingua, rifas_visual και rifas_tema), καθώς και σε ένα ακόμη (rifas_aviso) που θυμάται μόνο ότι είδατε ήδη την ειδοποίηση γι' αυτά. Περιέχουν μόνο τον κωδικό της επιλογής σας (για παράδειγμα «en» ή «escuro»), διαρκούν έναν χρόνο και δεν χρησιμεύουν ούτε για την αναγνώρισή σας ούτε για παρακολούθηση. Ο διακομιστής μας διαβάζει μόνο το cookie της γλώσσας: όποιος ανοίγει την αρχική σελίδα στα πορτογαλικά αφού έχει επιλέξει άλλη γλώσσα μεταφέρεται σε αυτήν. Η επιλογή της αυτόματης ρύθμισης σβήνει το αντίστοιχο cookie, και το «Ξεχάστε τις επιλογές μου», στην ειδοποίηση, τα σβήνει όλα.",
    },
    "ru": {
        "browser": "В вашем браузере (локальное хранилище) мы сохраняем последние значения формы и черновики прайс-листа, афиши, календаря мероприятий, этикеток и редактора шаблонов; они остаются там, пока вы их не измените или не удалите данные этого сайта в браузере.",
        "cookies": "Ваши настройки (язык, тема и светлый или тёмный режим) хранятся в cookie этого сайта в вашем браузере (rifas_lingua, rifas_visual и rifas_tema), а ещё в одном (rifas_aviso), который лишь помнит, что вы уже видели уведомление о них. В них только код выбранного (например, «en» или «escuro»), они действуют один год и не служат ни для вашей идентификации, ни для отслеживания. Наш сервер читает только cookie языка: тот, кто открывает главную страницу на португальском после выбора другого языка, переходит на этот язык. Выбор автоматического варианта удаляет соответствующий cookie, а «Забыть мой выбор» в уведомлении удаляет их все.",
    },
    "tr": {
        "browser": "Tarayıcınızda (yerel depolama) formun son değerlerini ve fiyat listesi, afiş, etkinlik takvimi, etiketler ile şablon düzenleyicinin taslaklarını saklarız; siz değiştirene veya tarayıcıda bu sitenin verilerini silene kadar orada kalırlar.",
        "cookies": "Tercihleriniz (dil, görsel tema ve açık veya koyu mod) bu sitenin tarayıcınızdaki çerezlerinde (rifas_lingua, rifas_visual ve rifas_tema) ve yalnızca onlarla ilgili bildirimi gördüğünüzü hatırlayan bir çerezde (rifas_aviso) tutulur. Yalnızca seçtiğiniz şeyin kodunu (örneğin «en» veya «escuro») içerir, bir yıl sürer ve sizi tanımlamak ya da izlemek için kullanılmaz. Sunucumuz yalnızca dil çerezini okur: başka bir dil seçtikten sonra Portekizce ana sayfayı açan kişi o dile yönlendirilir. Otomatik seçeneği seçmek ilgili çerezi siler; bildirimdeki «Seçimlerimi unut» ise hepsini siler.",
    },
    "zh": {
        "browser": "我们在您的浏览器（本地存储）中保存表单的最近数值，以及价目表、海报、活动日历、标签和模板编辑器的草稿；它们会一直保留，直到您更改它们或在浏览器中删除本网站的数据。",
        "cookies": "您的偏好（语言、视觉主题以及浅色或深色模式）保存在本网站存于您浏览器中的 Cookie 里（rifas_lingua、rifas_visual 和 rifas_tema），另有一个（rifas_aviso）仅用于记住您已看过相关提示。它们只保存您所选内容的代码（例如「en」或「escuro」），有效期一年，不用于识别或跟踪您。我们的服务器只读取语言 Cookie：选择了其他语言后再打开葡萄牙语首页的用户会被带到该语言。选择自动选项会删除对应的 Cookie，提示中的「忘记我的选择」会将它们全部删除。",
    },
    "ja": {
        "browser": "お使いのブラウザ（ローカルストレージ）に、フォームの直近の値と、価格表、ポスター、行事カレンダー、ラベル、テンプレートエディターの下書きを保存します。変更するか、ブラウザで当サイトのデータを削除するまで残ります。",
        "cookies": "言語、ビジュアルテーマ、ライト/ダークモードの設定は、ブラウザ内の当サイトのCookie（rifas_lingua、rifas_visual、rifas_tema）に保存され、さらにそれについてのお知らせを見たことだけを覚えるCookie（rifas_aviso）が1つあります。保存するのは選んだものを表すコード（例:「en」や「escuro」）だけで、有効期間は1年、あなたの識別や追跡には使いません。当方のサーバーが読むのは言語のCookieだけです。ほかの言語を選んだ後にポルトガル語のトップページを開くと、その言語のページへ移動します。自動を選ぶと該当するCookieが削除され、お知らせの「選択を忘れる」ですべて削除されます。",
    },
    "ko": {
        "browser": "브라우저(로컬 저장소)에 양식의 최근 값과 가격표, 포스터, 활동 달력, 라벨, 템플릿 편집기의 초안을 저장합니다. 직접 바꾸거나 브라우저에서 이 사이트의 데이터를 지울 때까지 남아 있습니다.",
        "cookies": "언어, 시각 테마, 밝은/어두운 모드 같은 설정은 브라우저에 있는 이 사이트의 쿠키(rifas_lingua, rifas_visual, rifas_tema)에 저장되며, 이에 관한 안내를 이미 보았다는 것만 기억하는 쿠키(rifas_aviso)가 하나 더 있습니다. 선택한 항목의 코드(예: 「en」 또는 「escuro」)만 담고, 1년간 유지되며, 사용자를 식별하거나 추적하는 데 쓰지 않습니다. 저희 서버는 언어 쿠키만 읽습니다. 다른 언어를 선택한 뒤 포르투갈어 첫 페이지를 열면 그 언어로 이동합니다. 자동 옵션을 고르면 해당 쿠키가 삭제되고, 안내의 「내 선택 지우기」는 모두 삭제합니다.",
    },
    "hi": {
        "browser": "हम आपके ब्राउज़र (लोकल स्टोरेज) में फ़ॉर्म के अंतिम मान और मूल्य-सूची, पोस्टर, गतिविधि कैलेंडर, लेबल और टेम्पलेट संपादक के मसौदे सहेजते हैं; वे तब तक वहीं रहते हैं जब तक आप उन्हें बदलें या ब्राउज़र में इस साइट का डेटा मिटा दें।",
        "cookies": "आपकी पसंद (भाषा, विज़ुअल थीम और हल्का या गहरा मोड) आपके ब्राउज़र में इस साइट की कुकीज़ (rifas_lingua, rifas_visual और rifas_tema) में रहती है, साथ में एक और (rifas_aviso) जो सिर्फ़ यह याद रखती है कि आप उनके बारे में सूचना देख चुके हैं। इनमें केवल आपकी चुनी हुई चीज़ का कोड होता है (जैसे «en» या «escuro»), ये एक साल तक रहती हैं और आपकी पहचान या ट्रैकिंग के लिए इस्तेमाल नहीं होतीं। हमारा सर्वर केवल भाषा वाली कुकी पढ़ता है: जो कोई दूसरी भाषा चुनने के बाद पुर्तगाली होम पेज खोलता है, उसे उसी भाषा में ले जाया जाता है। स्वचालित विकल्प चुनने से संबंधित कुकी मिट जाती है, और सूचना में «मेरी पसंद भूल जाएँ» सभी को मिटा देता है।",
    },
    "ca": {
        "browser": "Desem al navegador (emmagatzematge local) els últims valors del formulari i els esborranys de la llista de preus, del cartell, del calendari d'activitats, de les etiquetes i de l'editor de plantilles; s'hi queden fins que els canvieu o esborreu les dades d'aquest lloc al navegador.",
        "cookies": "Les vostres preferències (la llengua, el tema visual i el mode clar o fosc) es desen en galetes d'aquest lloc al vostre navegador (rifas_lingua, rifas_visual i rifas_tema), més una (rifas_aviso) que només recorda que ja heu vist l'avís sobre elles. Només contenen el codi del que heu triat (per exemple «en» o «escuro»), duren un any i no serveixen per identificar-vos ni per fer-vos seguiment. El nostre servidor només llegeix la de la llengua: qui obre la pàgina d'inici en portuguès després d'haver triat una altra llengua és portat a aquesta. Triar l'opció automàtica esborra la galeta corresponent, i «Oblida les meves eleccions», a l'avís, les esborra totes.",
    },
    "uk": {
        "browser": "Ми зберігаємо у вашому браузері (локальне сховище) останні значення форми та чернетки прайс-листа, афіші, календаря заходів, етикеток і редактора шаблонів; вони залишаються там, доки ви їх не зміните або не видалите дані цього сайту в браузері.",
        "cookies": "Ваші налаштування (мова, візуальна тема та світлий або темний режим) зберігаються у файлах cookie цього сайту у вашому браузері (rifas_lingua, rifas_visual і rifas_tema), а також в одному (rifas_aviso), який лише пам'ятає, що ви вже бачили повідомлення про них. Вони містять лише код вибраного (наприклад, «en» або «escuro»), діють один рік і не слугують ні для вашої ідентифікації, ні для відстеження. Наш сервер читає лише cookie мови: той, хто відкриває головну сторінку португальською після вибору іншої мови, переходить на цю мову. Вибір автоматичного варіанта видаляє відповідний cookie, а «Забути мій вибір» у повідомленні видаляє їх усі.",
    },
    "id": {
        "browser": "Kami menyimpan di browser Anda (penyimpanan lokal) nilai formulir terakhir serta draf daftar harga, poster, kalender kegiatan, label, dan editor templat; semuanya tetap di sana sampai Anda mengubahnya atau menghapus data situs ini di browser.",
        "cookies": "Preferensi Anda (bahasa, tema visual, dan mode terang atau gelap) disimpan dalam cookie situs ini di browser Anda (rifas_lingua, rifas_visual, dan rifas_tema), ditambah satu lagi (rifas_aviso) yang hanya mengingat bahwa Anda sudah melihat pemberitahuan tentangnya. Cookie ini hanya berisi kode pilihan Anda (misalnya “en” atau “escuro”), berlaku satu tahun, dan tidak dipakai untuk mengenali atau melacak Anda. Server kami hanya membaca cookie bahasa: siapa pun yang membuka beranda berbahasa Portugis setelah memilih bahasa lain akan dibawa ke bahasa tersebut. Memilih opsi otomatis menghapus cookie yang sesuai, dan “Lupakan pilihan saya” pada pemberitahuan menghapus semuanya.",
    },
    "vi": {
        "browser": "Chúng tôi lưu trong trình duyệt của bạn (bộ nhớ cục bộ) các giá trị biểu mẫu gần nhất và bản nháp của bảng giá, áp phích, lịch hoạt động, nhãn và trình chỉnh sửa mẫu; chúng ở đó cho đến khi bạn thay đổi hoặc xóa dữ liệu của trang này trong trình duyệt.",
        "cookies": "Tùy chọn của bạn (ngôn ngữ, giao diện và chế độ sáng hoặc tối) được lưu trong cookie của trang này trên trình duyệt của bạn (rifas_lingua, rifas_visual và rifas_tema), cộng thêm một cookie (rifas_aviso) chỉ để nhớ rằng bạn đã xem thông báo về chúng. Chúng chỉ chứa mã của lựa chọn (ví dụ “en” hoặc “escuro”), có hiệu lực một năm và không dùng để nhận diện hay theo dõi bạn. Máy chủ của chúng tôi chỉ đọc cookie ngôn ngữ: ai mở trang chủ tiếng Bồ Đào Nha sau khi đã chọn ngôn ngữ khác sẽ được chuyển sang ngôn ngữ đó. Chọn tùy chọn tự động sẽ xóa cookie tương ứng, và “Quên lựa chọn của tôi” trong thông báo sẽ xóa tất cả.",
    },
}


def aplicar(pagina: dict, lingua: str) -> dict:
    """A página de privacidade com os cookies das preferências (`pagina` já copiada e preenchida; devolve-a alterada)."""
    d = TEXTOS.get(lingua, TEXTOS["pt"])
    browser = pagina["seccoes"][2]["paragrafos"]
    browser[0] = trocar_primeira_frase(browser[0], d["browser"])
    browser.insert(0, d["cookies"])
    return pagina


from core import ptbr  # noqa: E402

TEXTOS["pt-br"] = ptbr.derivar_tudo(TEXTOS["pt"])       # o português do Brasil deriva-se do de Portugal (core/ptbr.py)
