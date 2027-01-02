"""Ligacoes as ferramentas no meio dos passos dos guias (#315). O texto de cada passo leva marcadores `{id}` ou `{id:rotulo}`
(sem HTML); o servidor (`seo._body_guide`) e o React (`Guia.tsx`) trocam-nos por ligacoes com o prefixo da lingua, para os destinos
em `ligacoes`. Os marcadores poem-se ao ler o guia (depois do editado no painel):
 - onde o texto ja falava da ferramenta («use a pagina «Sorteio»»), essa mencao passa a ligacao;
 - senao (ou se a mencao nao se encontrar), junta-se ao passo uma frase curta, na lingua, com o marcador.
pt-br deriva-se de pt (`core/ptbr.py`)."""
from __future__ import annotations

import re

from core import i18n
from core import ptbr as _ptbr

from .. import faq

# id -> (caminho sem prefixo de lingua, chave do nome em `core.i18n`; "" = o nome e o proprio texto fixo)
FERRAMENTAS = {
    "sorteio": ("/sorteio", "web_sorteio"),
    "editor": ("/editor", "web_editor"),
    "calculadora": ("/calculadora-de-rifa", "web_calculadora"),
    "cartaz": ("/cartaz", "web_cartaz_titulo"),
    "cartela": ("/cartela-de-rifa", "web_cartela_titulo"),
    "calendario": ("/calendario-de-atividades", "web_calendario_titulo"),
    "precario": ("/precario", "web_precario_titulo"),
    "api": ("/api-publica", ""),
    "contacto": ("/contacto", "web_contacto"),
    # as duas perguntas sobre o Canva e o Word (#305): o nome e a propria pergunta, o destino a sua ancora
    "canva": ("/perguntas-frequentes#numerar-canva", ""),
    "word": ("/perguntas-frequentes#numerar-word", ""),
}
MARCADOR = re.compile(r"\{(\w+)(?::([^{}]*))?\}")

_PUBLICO = {2: ["editor"], 5: ["sorteio"]}                 # os guias por publico ja falam das duas nestes passos
# guia -> {numero do passo: ferramentas}
PASSOS: dict[str, dict[int, list[str]]] = {
    "escolas": {**_PUBLICO, 3: ["cartela"], 4: ["cartaz"]},
    "associacoes": {**_PUBLICO, 1: ["calendario"]},
    "clubes": {**_PUBLICO, 1: ["calendario"]},
    "bombeiros": _PUBLICO,
    "festas": {**_PUBLICO, 4: ["precario"]},
    "igrejas": {**_PUBLICO, 4: ["precario"]},
    "numerar": {1: ["api", "cartela"], 3: ["editor", "faq"]},
    "sorteio": {1: ["calendario"], 4: ["sorteio"]},
    "quantos": {3: ["calculadora", "cartela"], 5: ["cartaz"]},
    "precario": {2: ["precario"], 5: ["cartaz"]},
    "exemplo": {1: ["calculadora"], 5: ["sorteio"]},
    "comparacao": {2: ["calculadora"], 4: ["sorteio"]},
    "graficas": {4: ["editor"], 5: ["api", "contacto"]},     # os marcadores ja estao no texto
}

# como cada lingua se refere a ferramenta no meio de uma frase, quando nao e o nome tal e qual (declinacoes)
MENCOES: dict[str, dict[str, list[str]]] = {
    "pt": {"calculadora": ["calculadora de rentabilidade da rifa"], "sorteio": ["página Sorteio"]},
    "en": {"calculadora": ["raffle profitability calculator"], "sorteio": ["Draw page"]},
    "es": {"calculadora": ["calculadora de rentabilidad de la rifa"], "sorteio": ["página Sorteo"]},
    "fr": {"calculadora": ["calculatrice de rentabilité de la tombola"], "sorteio": ["page Tirage"]},
    "de": {"calculadora": ["Rentabilitätsrechner der Tombola"], "sorteio": ["Ziehungsseite"]},
    "it": {"calculadora": ["calcolatore di redditività della lotteria"], "sorteio": ["pagina Estrazione"]},
    "nl": {"calculadora": ["rendementscalculator van de tombola"], "sorteio": ["Trekking-pagina"]},
    "pl": {"calculadora": ["kalkulatorze rentowności loterii"], "editor": ["Edytorze szablonów", "Edytora szablonów"], "sorteio": ["stronie Losowanie"]},
    "sv": {"calculadora": ["lotteriets lönsamhetskalkylator"], "editor": ["Mallredigeraren"], "sorteio": ["Dragning-sidan"]},
    "cs": {"calculadora": ["kalkulačce rentability tomboly"], "editor": ["Editoru šablon"], "sorteio": ["stránce Losování"]},
    "ro": {"calculadora": ["calculatorul de rentabilitate al tombolei"], "editor": ["Editorul de șabloane"], "sorteio": ["pagina Tragere"]},
    "el": {"calculadora": ["υπολογιστή αποδοτικότητας της λαχειοφόρου"], "editor": ["Επεξεργαστή προτύπων"], "sorteio": ["σελίδα Κλήρωση"]},
    "ru": {"calculadora": ["калькуляторе доходности лотереи"], "editor": ["Редакторе шаблонов"]},
    "tr": {"calculadora": ["çekilişin kârlılık hesaplayıcısında"], "editor": ["Şablon düzenleyicide"], "sorteio": ["Çekiliş sayfasında"]},
    "zh": {"calculadora": ["抽奖盈利计算器"], "sorteio": ["开奖页面"]},
    "ja": {"calculadora": ["抽選会の収益計算ツール"], "sorteio": ["抽選ページ"]},
    "ko": {"calculadora": ["추첨 수익성 계산기"], "sorteio": ["추첨 페이지"]},
    "hi": {"calculadora": ["रैफ़ल की मुनाफ़ा कैलकुलेटर"], "sorteio": ["ड्रॉ पेज"]},
    "ca": {"calculadora": ["calculadora de rendibilitat de la rifa"], "sorteio": ["pàgina Sorteig"]},
    "uk": {"calculadora": ["калькуляторі прибутковості лотереї"], "editor": ["Редакторі шаблонів", "Редактором шаблонів"]},
    "id": {"calculadora": ["kalkulator keuntungan undian"], "sorteio": ["halaman Pengundian"]},
    "vi": {"calculadora": ["công cụ tính lợi nhuận của buổi bốc thăm"], "sorteio": ["trang Bốc thăm"]},
}
MENCOES["pt-br"] = MENCOES["pt"]

# a frase que se junta a um passo que ainda nao fala da ferramenta (cada uma com o seu marcador)
FRASES: dict[str, dict[str, str]] = {
    "pt": {
        "editor": "Pode fazer o desenho no «{editor}».",
        "sorteio": "No dia do sorteio pode usar a página «{sorteio}».",
        "calendario": "Pode marcar as datas no «{calendario}».",
        "cartela": "Para uma rifa muito pequena, basta uma «{cartela}».",
        "cartaz": "Para anunciar a rifa, pode fazer um «{cartaz}».",
        "precario": "Para os preços de comida e bebida, há o «{precario}».",
        "calculadora": "A «{calculadora}» faz estas contas por si.",
        "api": "Para gerar muitos conjuntos a partir de um programa, há a «{api}».",
        "faq": "Já tem um desenho noutro programa? Veja «{canva}» e «{word}».",
    },
    "en": {
        "editor": "You can draw the design in the “{editor}”.",
        "sorteio": "On draw day you can use the “{sorteio}” page.",
        "calendario": "You can put the dates in the “{calendario}”.",
        "cartela": "For a very small raffle, one “{cartela}” is enough.",
        "cartaz": "To announce the raffle, you can make a “{cartaz}”.",
        "precario": "For food and drink prices, there is the “{precario}”.",
        "calculadora": "The “{calculadora}” does these sums for you.",
        "api": "To generate many sets from a program, there is the “{api}”.",
        "faq": "Already have a design from another program? See “{canva}” and “{word}”.",
    },
    "es": {
        "editor": "Puede hacer el diseño en el «{editor}».",
        "sorteio": "El día del sorteo puede usar la página «{sorteio}».",
        "calendario": "Puede anotar las fechas en el «{calendario}».",
        "cartela": "Para una rifa muy pequeña basta una «{cartela}».",
        "cartaz": "Para anunciar la rifa, puede hacer un «{cartaz}».",
        "precario": "Para los precios de comida y bebida, está el «{precario}».",
        "calculadora": "La «{calculadora}» hace estas cuentas por usted.",
        "api": "Para generar muchos juegos desde un programa, está la «{api}».",
        "faq": "¿Ya tiene un diseño en otro programa? Vea «{canva}» y «{word}».",
    },
    "fr": {
        "editor": "Vous pouvez dessiner le modèle dans l'« {editor} ».",
        "sorteio": "Le jour du tirage, vous pouvez utiliser la page « {sorteio} ».",
        "calendario": "Vous pouvez noter les dates dans le « {calendario} ».",
        "cartela": "Pour une toute petite tombola, une « {cartela} » suffit.",
        "cartaz": "Pour annoncer la tombola, vous pouvez faire une « {cartaz} ».",
        "precario": "Pour les prix de la nourriture et des boissons, il y a le « {precario} ».",
        "calculadora": "La « {calculadora} » fait ces calculs pour vous.",
        "api": "Pour générer de nombreux jeux depuis un programme, il y a l'« {api} ».",
        "faq": "Vous avez déjà un modèle fait avec un autre logiciel ? Voyez « {canva} » et « {word} ».",
    },
    "de": {
        "editor": "Den Entwurf können Sie im „{editor}“ erstellen.",
        "sorteio": "Am Tag der Ziehung können Sie die Seite „{sorteio}“ nutzen.",
        "calendario": "Die Termine können Sie im „{calendario}“ eintragen.",
        "cartela": "Für eine ganz kleine Tombola genügt ein „{cartela}“.",
        "cartaz": "Um die Tombola anzukündigen, können Sie ein „{cartaz}“ erstellen.",
        "precario": "Für die Preise von Essen und Getränken gibt es den „{precario}“.",
        "calculadora": "Der „{calculadora}“ übernimmt diese Rechnungen für Sie.",
        "api": "Um viele Sätze aus einem Programm heraus zu erzeugen, gibt es die „{api}“.",
        "faq": "Haben Sie schon einen Entwurf aus einem anderen Programm? Siehe „{canva}“ und „{word}“.",
    },
    "it": {
        "editor": "Puoi disegnare il modello nell'«{editor}».",
        "sorteio": "Il giorno dell'estrazione potete usare la pagina «{sorteio}».",
        "calendario": "Puoi segnare le date nel «{calendario}».",
        "cartela": "Per una lotteria molto piccola basta una «{cartela}».",
        "cartaz": "Per annunciare la lotteria, potete fare un «{cartaz}».",
        "precario": "Per i prezzi di cibo e bevande c'è il «{precario}».",
        "calculadora": "Il «{calculadora}» fa questi conti per voi.",
        "api": "Per generare molte serie da un programma c'è l'«{api}».",
        "faq": "Hai già un modello fatto con un altro programma? Vedi «{canva}» e «{word}».",
    },
    "nl": {
        "editor": "U kunt het ontwerp maken in de “{editor}”.",
        "sorteio": "Op de dag van de trekking kunt u de pagina “{sorteio}” gebruiken.",
        "calendario": "U kunt de data noteren in de “{calendario}”.",
        "cartela": "Voor een heel kleine loterij is één “{cartela}” genoeg.",
        "cartaz": "Om de tombola aan te kondigen kunt u een “{cartaz}” maken.",
        "precario": "Voor de prijzen van eten en drinken is er de “{precario}”.",
        "calculadora": "De “{calculadora}” maakt deze berekeningen voor u.",
        "api": "Om vanuit een programma veel reeksen te maken is er de “{api}”.",
        "faq": "Hebt u al een ontwerp uit een ander programma? Zie “{canva}” en “{word}”.",
    },
    "pl": {
        "editor": "Projekt można narysować w narzędziu „{editor}”.",
        "sorteio": "W dniu losowania można użyć strony „{sorteio}”.",
        "calendario": "Terminy można zapisać w narzędziu „{calendario}”.",
        "cartela": "Na bardzo małą loterię wystarczy „{cartela}”.",
        "cartaz": "Aby ogłosić loterię, można zrobić „{cartaz}”.",
        "precario": "Do cen jedzenia i napojów służy „{precario}”.",
        "calculadora": "Narzędzie „{calculadora}” zrobi te obliczenia za Ciebie.",
        "api": "Do tworzenia wielu zestawów z poziomu programu służy „{api}”.",
        "faq": "Masz już projekt z innego programu? Zobacz „{canva}” i „{word}”.",
    },
    "sv": {
        "editor": "Du kan rita designen i ”{editor}”.",
        "sorteio": "På dragningsdagen kan du använda sidan ”{sorteio}”.",
        "calendario": "Du kan skriva in datumen i ”{calendario}”.",
        "cartela": "För ett mycket litet lotteri räcker en ”{cartela}”.",
        "cartaz": "För att annonsera lotteriet kan du göra en ”{cartaz}”.",
        "precario": "För priser på mat och dryck finns ”{precario}”.",
        "calculadora": "”{calculadora}” gör de här uträkningarna åt dig.",
        "api": "För att skapa många uppsättningar från ett program finns ”{api}”.",
        "faq": "Har du redan en design från ett annat program? Se ”{canva}” och ”{word}”.",
    },
    "cs": {
        "editor": "Návrh můžete nakreslit v nástroji „{editor}“.",
        "sorteio": "V den losování můžete použít stránku „{sorteio}“.",
        "calendario": "Termíny si můžete zapsat do nástroje „{calendario}“.",
        "cartela": "Na velmi malou tombolu stačí „{cartela}“.",
        "cartaz": "K ohlášení tomboly si můžete připravit „{cartaz}“.",
        "precario": "Na ceny jídla a pití slouží „{precario}“.",
        "calculadora": "Nástroj „{calculadora}“ tyto výpočty udělá za vás.",
        "api": "K vytváření mnoha sad z programu slouží „{api}“.",
        "faq": "Máte už návrh z jiného programu? Podívejte se na „{canva}“ a „{word}“.",
    },
    "ro": {
        "editor": "Puteți desena modelul în „{editor}”.",
        "sorteio": "În ziua extragerii puteți folosi pagina „{sorteio}”.",
        "calendario": "Puteți nota datele în „{calendario}”.",
        "cartela": "Pentru o tombolă foarte mică ajunge „{cartela}”.",
        "cartaz": "Ca să anunți tombola, puteți face un „{cartaz}”.",
        "precario": "Pentru prețurile la mâncare și băutură există „{precario}”.",
        "calculadora": "„{calculadora}” face aceste calcule pentru tine.",
        "api": "Pentru a genera multe seturi dintr-un program există „{api}”.",
        "faq": "Aveți deja un model făcut în alt program? Vedeți „{canva}” și „{word}”.",
    },
    "el": {
        "editor": "Μπορείτε να σχεδιάσετε το πρότυπο στο εργαλείο «{editor}».",
        "sorteio": "Την ημέρα της κλήρωσης μπορείτε να χρησιμοποιήσετε τη σελίδα «{sorteio}».",
        "calendario": "Μπορείτε να σημειώσετε τις ημερομηνίες στο εργαλείο «{calendario}».",
        "cartela": "Για μια πολύ μικρή λαχειοφόρο αρκεί το «{cartela}».",
        "cartaz": "Για να ανακοινώσετε τη λαχειοφόρο, μπορείτε να φτιάξετε το εργαλείο «{cartaz}».",
        "precario": "Για τις τιμές φαγητού και ποτού υπάρχει το εργαλείο «{precario}».",
        "calculadora": "Το εργαλείο «{calculadora}» κάνει αυτούς τους υπολογισμούς για εσάς.",
        "api": "Για τη δημιουργία πολλών σετ από ένα πρόγραμμα υπάρχει το «{api}».",
        "faq": "Έχετε ήδη σχέδιο από άλλο πρόγραμμα; Δείτε «{canva}» και «{word}».",
    },
    "ru": {
        "editor": "Макет можно нарисовать в инструменте «{editor}».",
        "sorteio": "В день розыгрыша можно воспользоваться страницей «{sorteio}».",
        "calendario": "Даты можно отметить в инструменте «{calendario}».",
        "cartela": "Для совсем маленькой лотереи хватит инструмента «{cartela}».",
        "cartaz": "Чтобы объявить о лотерее, можно сделать «{cartaz}».",
        "precario": "Для цен на еду и напитки есть «{precario}».",
        "calculadora": "Инструмент «{calculadora}» сделает эти расчёты за вас.",
        "api": "Чтобы создавать много наборов из программы, есть «{api}».",
        "faq": "Уже есть макет из другой программы? См. «{canva}» и «{word}».",
    },
    "tr": {
        "editor": "Tasarımı “{editor}” aracında çizebilirsiniz.",
        "sorteio": "Çekiliş günü “{sorteio}” sayfasını kullanabilirsiniz.",
        "calendario": "Tarihleri “{calendario}” aracına yazabilirsiniz.",
        "cartela": "Çok küçük bir çekiliş için tek bir “{cartela}” yeter.",
        "cartaz": "Çekilişi duyurmak için bir “{cartaz}” hazırlayabilirsiniz.",
        "precario": "Yiyecek ve içecek fiyatları için “{precario}” var.",
        "calculadora": "“{calculadora}” bu hesapları sizin için yapar.",
        "api": "Bir programdan çok sayıda set üretmek için “{api}” var.",
        "faq": "Başka bir programda hazır tasarımınız mı var? “{canva}” ve “{word}” yanıtlarına bakın.",
    },
    "zh": {
        "editor": "可以用“{editor}”来设计图样。",
        "sorteio": "开奖当天可以使用“{sorteio}”页面。",
        "calendario": "可以把日期记在“{calendario}”里。",
        "cartela": "很小的抽奖，用一张“{cartela}”就够了。",
        "cartaz": "要宣传抽奖，可以做一张“{cartaz}”。",
        "precario": "餐饮价格可以用“{precario}”来做。",
        "calculadora": "“{calculadora}”可以替您算好这些账。",
        "api": "如需通过程序批量生成多套，可使用“{api}”。",
        "faq": "已经用其他软件做好设计了？请看“{canva}”和“{word}”。",
    },
    "ja": {
        "editor": "デザインは「{editor}」で作れます。",
        "sorteio": "抽選日には「{sorteio}」のページを使えます。",
        "calendario": "日程は「{calendario}」に書き込めます。",
        "cartela": "ごく小さな抽選なら「{cartela}」1枚で足ります。",
        "cartaz": "告知には「{cartaz}」を作れます。",
        "precario": "飲食の値段表には「{precario}」があります。",
        "calculadora": "この計算は「{calculadora}」に任せられます。",
        "api": "プログラムからまとめて作るには「{api}」があります。",
        "faq": "ほかのソフトで作ったデザインがありますか？「{canva}」と「{word}」をご覧ください。",
    },
    "ko": {
        "editor": "디자인은 “{editor}”에서 만들 수 있습니다.",
        "sorteio": "추첨하는 날에는 “{sorteio}” 페이지를 사용할 수 있습니다.",
        "calendario": "날짜는 “{calendario}”에 적어 둘 수 있습니다.",
        "cartela": "아주 작은 추첨이라면 “{cartela}” 한 장이면 됩니다.",
        "cartaz": "추첨을 알리려면 “{cartaz}”를 만들 수 있습니다.",
        "precario": "음식과 음료 가격에는 “{precario}”가 있습니다.",
        "calculadora": "이 계산은 “{calculadora}”가 대신해 줍니다.",
        "api": "프로그램에서 여러 세트를 만들려면 “{api}”를 쓰면 됩니다.",
        "faq": "다른 프로그램에서 만든 디자인이 있나요? “{canva}” 및 “{word}” 항목을 보세요.",
    },
    "hi": {
        "editor": "डिज़ाइन आप “{editor}” में बना सकते हैं।",
        "sorteio": "ड्रॉ के दिन आप “{sorteio}” पेज का इस्तेमाल कर सकते हैं।",
        "calendario": "तारीखें आप “{calendario}” में लिख सकते हैं।",
        "cartela": "बहुत छोटी रैफ़ल के लिए एक “{cartela}” काफ़ी है।",
        "cartaz": "रैफ़ल की घोषणा के लिए आप “{cartaz}” बना सकते हैं।",
        "precario": "खाने-पीने के दामों के लिए “{precario}” है।",
        "calculadora": "“{calculadora}” ये हिसाब आपके लिए कर देता है।",
        "api": "किसी प्रोग्राम से कई सेट बनाने के लिए “{api}” है।",
        "faq": "किसी दूसरे प्रोग्राम में डिज़ाइन पहले से बना है? “{canva}” और “{word}” देखें।",
    },
    "ca": {
        "editor": "Podeu dibuixar el disseny a l'«{editor}».",
        "sorteio": "El dia del sorteig podeu fer servir la pàgina «{sorteio}».",
        "calendario": "Podeu anotar les dates al «{calendario}».",
        "cartela": "Per a una rifa molt petita n'hi ha prou amb una «{cartela}».",
        "cartaz": "Per anunciar la rifa, podeu fer un «{cartaz}».",
        "precario": "Per als preus del menjar i la beguda hi ha el «{precario}».",
        "calculadora": "La «{calculadora}» fa aquests comptes per vosaltres.",
        "api": "Per generar molts jocs des d'un programa hi ha l'«{api}».",
        "faq": "Ja teniu un disseny fet amb un altre programa? Vegeu «{canva}» i «{word}».",
    },
    "uk": {
        "editor": "Макет можна намалювати в інструменті «{editor}».",
        "sorteio": "У день розіграшу можна скористатися сторінкою «{sorteio}».",
        "calendario": "Дати можна позначити в інструменті «{calendario}».",
        "cartela": "Для зовсім маленької лотереї вистачить інструмента «{cartela}».",
        "cartaz": "Щоб оголосити про лотерею, можна зробити «{cartaz}».",
        "precario": "Для цін на їжу та напої є «{precario}».",
        "calculadora": "Інструмент «{calculadora}» зробить ці розрахунки за вас.",
        "api": "Щоб створювати багато наборів із програми, є «{api}».",
        "faq": "Уже маєте макет з іншої програми? Див. «{canva}» і «{word}».",
    },
    "id": {
        "editor": "Anda bisa membuat desainnya di “{editor}”.",
        "sorteio": "Pada hari pengundian, Anda bisa memakai halaman “{sorteio}”.",
        "calendario": "Anda bisa mencatat tanggalnya di “{calendario}”.",
        "cartela": "Untuk undian yang sangat kecil, satu “{cartela}” sudah cukup.",
        "cartaz": "Untuk mengumumkan undian, Anda bisa membuat “{cartaz}”.",
        "precario": "Untuk harga makanan dan minuman ada “{precario}”.",
        "calculadora": "“{calculadora}” menghitungkan semua ini untuk Anda.",
        "api": "Untuk membuat banyak set dari sebuah program ada “{api}”.",
        "faq": "Sudah punya desain dari program lain? Lihat “{canva}” dan “{word}”.",
    },
    "vi": {
        "editor": "Bạn có thể vẽ mẫu trong “{editor}”.",
        "sorteio": "Đến ngày bốc thăm, bạn có thể dùng trang “{sorteio}”.",
        "calendario": "Bạn có thể ghi ngày vào “{calendario}”.",
        "cartela": "Với buổi bốc thăm rất nhỏ, chỉ cần một “{cartela}”.",
        "cartaz": "Để thông báo buổi bốc thăm, bạn có thể làm “{cartaz}”.",
        "precario": "Với giá đồ ăn và thức uống đã có “{precario}”.",
        "calculadora": "“{calculadora}” sẽ tính giúp bạn những con số này.",
        "api": "Để tạo nhiều bộ từ một chương trình đã có “{api}”.",
        "faq": "Đã có mẫu làm bằng chương trình khác? Xem “{canva}” và “{word}”.",
    },
}
FRASES["pt-br"] = _ptbr.derivar_tudo(FRASES["pt"])


def _nome(id_: str, lingua: str) -> str:
    if id_ in ("canva", "word"):
        return next(p["pergunta"] for p in faq.perguntas(lingua) if p["id"] == f"numerar-{id_}")
    chave = FERRAMENTAS[id_][1]
    return i18n.traduzir(chave, lingua) if chave else id_.upper()


def _mencao(texto: str, id_: str, lingua: str) -> str | None:
    """`texto` com a primeira mencao da ferramenta marcada, ou None se nao a tem. O nome entre aspas ganha a palavra solta."""
    nome = _nome(id_, lingua)
    entre_aspas = rf"[«“”„「『‘\"]\s*({re.escape(nome)})\s*[»“”」』’\"]"                     # as aspas ficam fora da ligacao
    procuras = [entre_aspas, *(f"({re.escape(m)})" for m in MENCOES[lingua].get(id_, []))]
    if id_ != "sorteio":                                              # «sorteio» solto e a palavra comum, nao a pagina
        procuras.append(f"({re.escape(nome)})")
    for procura in procuras:
        if achado := re.search(procura, texto):
            return f"{texto[:achado.start(1)]}{{{id_}:{achado[1]}}}{texto[achado.end(1):]}"
    return None


def ligar(guia: str, lingua: str, passos: list[dict]) -> tuple[list[dict], dict[str, dict[str, str]]]:
    """(passos com os marcadores, {id: {nome, caminho}}) deste guia na `lingua`."""
    saida = [dict(p) for p in passos]
    destinos: dict[str, dict[str, str]] = {}
    for numero, ids in PASSOS.get(guia, {}).items():
        for id_ in ids:
            if id_ == "faq":                                              # uma frase com as duas perguntas da FAQ
                destinos.update({q: {"nome": _nome(q, lingua), "caminho": FERRAMENTAS[q][0]} for q in ("canva", "word")})
                espaco = "" if lingua in ("zh", "ja") else " "
                saida[numero - 1]["texto"] += f"{espaco}{FRASES[lingua]['faq']}"
                continue
            destinos[id_] = {"nome": _nome(id_, lingua), "caminho": FERRAMENTAS[id_][0]}
            texto = saida[numero - 1]["texto"]
            if any(m[1] == id_ for m in MARCADOR.finditer(texto)):
                continue                                                  # ja marcado (editado no painel)
            marcado = _mencao(texto, id_, lingua)
            if marcado is None:
                espaco = "" if lingua in ("zh", "ja") else " "
                marcado = f"{texto}{espaco}{FRASES[lingua][id_]}"
            saida[numero - 1]["texto"] = marcado
    return saida, destinos
