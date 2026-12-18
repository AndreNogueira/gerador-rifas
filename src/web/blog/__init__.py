"""O blog (bloco B9, `docs/PLANO_PROXIMA_VERSAO.md` secção 6): artigos de leitura a partir dos vídeos do canal do YouTube
(https://www.youtube.com/@RaffleTicketMaker).

Esta primeira versão é só a infraestrutura (índice, página de artigo, API, SEO) — os URLs dos vídeos reais vêm do dono e
NUNCA se inventam aqui (CLAUDE.md §4). Por isso o único artigo por agora (`em-breve`) fica com `video_id` vazio: o
componente de vídeo do frontend (`VideoYoutube.tsx`) mostra uma ligação ao canal em vez de incorporar algo que não existe.
As páginas do blog ficam por agora em `seo.SEM_INDICE` (fora do sitemap, `noindex`), como `/comentarios`: nunca se indexa
conteúdo de exemplo. Quando um artigo a sério substituir `em-breve`, passa para `seo.ROTAS` como os guias.

Os artigos não têm slugs aninhados (`/blog/<nome>`): seguem a mesma convenção do resto do site (`guias.CAMINHOS`,
`/rifas-para-escolas`), um URL plano por artigo, para não precisar de nenhuma rota dinâmica nova no frontend.
"""
from __future__ import annotations

from core import ptbr as _ptbr

CAMINHO_INDICE = "/blog"

# {nome: {"video_id": str, <lingua>: {"titulo", "resumo", "corpo": [paragrafos]}}}. Sem revisao por falantes nativos
# (como os guias). O portugues do Brasil deriva-se do de Portugal (core/ptbr.py) mais abaixo.
ARTIGOS: dict[str, dict] = {
    "em-breve": {
        "video_id": "",
        "pt": {
            "titulo": "Em breve: artigos a partir dos vídeos do canal",
            "resumo": "O blog ainda não tem nenhum artigo publicado; esta página mostra como vai ficar.",
            "corpo": [
                "Este espaço vai transformar os vídeos do nosso canal do YouTube em artigos para ler com calma, com o "
                "vídeo ao lado do texto. Por agora é só um exemplo, sem nenhum vídeo ligado — os artigos a sério chegam "
                "a seguir.",
            ],
        },
        "en": {
            "titulo": "Coming soon: articles from our channel's videos",
            "resumo": "The blog has no published articles yet; this page shows how it will look.",
            "corpo": [
                "This space will turn the videos from our YouTube channel into articles to read at your own pace, with "
                "the video next to the text. For now it is just an example, with no video linked yet — real articles "
                "are coming next.",
            ],
        },
        "es": {
            "titulo": "Próximamente: artículos a partir de los vídeos del canal",
            "resumo": "El blog todavía no tiene ningún artículo publicado; esta página muestra cómo quedará.",
            "corpo": [
                "Este espacio convertirá los vídeos de nuestro canal de YouTube en artículos para leer con calma, con el "
                "vídeo junto al texto. Por ahora es solo un ejemplo, sin ningún vídeo enlazado: los artículos de verdad "
                "llegarán después.",
            ],
        },
        "fr": {
            "titulo": "Bientôt : des articles à partir des vidéos de la chaîne",
            "resumo": "Le blog n'a encore aucun article publié ; cette page montre à quoi il ressemblera.",
            "corpo": [
                "Cet espace transformera les vidéos de notre chaîne YouTube en articles à lire tranquillement, avec la "
                "vidéo à côté du texte. Pour l'instant, ce n'est qu'un exemple, sans vidéo liée — les vrais articles "
                "arrivent ensuite.",
            ],
        },
        "de": {
            "titulo": "Demnächst: Artikel aus den Videos unseres Kanals",
            "resumo": "Der Blog hat noch keinen veröffentlichten Artikel; diese Seite zeigt, wie es aussehen wird.",
            "corpo": [
                "Dieser Bereich wird die Videos unseres YouTube-Kanals in Artikel zum gemütlichen Lesen verwandeln, mit "
                "dem Video neben dem Text. Vorerst ist es nur ein Beispiel ohne verknüpftes Video — die echten Artikel "
                "folgen bald.",
            ],
        },
        "it": {
            "titulo": "Prossimamente: articoli dai video del canale",
            "resumo": "Il blog non ha ancora nessun articolo pubblicato; questa pagina mostra come sarà.",
            "corpo": [
                "Questo spazio trasformerà i video del nostro canale YouTube in articoli da leggere con calma, con il "
                "video accanto al testo. Per ora è solo un esempio, senza nessun video collegato: gli articoli veri "
                "arriveranno presto.",
            ],
        },
        "nl": {
            "titulo": "Binnenkort: artikelen van de video's van ons kanaal",
            "resumo": "De blog heeft nog geen gepubliceerd artikel; deze pagina laat zien hoe het eruit gaat zien.",
            "corpo": [
                "Deze ruimte zal de video's van ons YouTube-kanaal omzetten in artikelen om rustig te lezen, met de "
                "video naast de tekst. Voorlopig is het maar een voorbeeld, zonder gekoppelde video — de echte "
                "artikelen volgen binnenkort.",
            ],
        },
        "pl": {
            "titulo": "Wkrótce: artykuły na podstawie filmów z kanału",
            "resumo": "Na blogu nie ma jeszcze żadnego opublikowanego artykułu; ta strona pokazuje, jak będzie wyglądać.",
            "corpo": [
                "Ta przestrzeń zamieni filmy z naszego kanału YouTube w artykuły do spokojnego czytania, z filmem obok "
                "tekstu. Na razie to tylko przykład, bez podpiętego filmu — prawdziwe artykuły pojawią się wkrótce.",
            ],
        },
        "sv": {
            "titulo": "Kommer snart: artiklar från kanalens videor",
            "resumo": "Bloggen har ännu ingen publicerad artikel; den här sidan visar hur det kommer att se ut.",
            "corpo": [
                "Den här ytan kommer att göra om videorna från vår YouTube-kanal till artiklar att läsa i lugn och ro, "
                "med videon bredvid texten. Just nu är det bara ett exempel, utan någon kopplad video — de riktiga "
                "artiklarna kommer snart.",
            ],
        },
        "cs": {
            "titulo": "Již brzy: články z videí z našeho kanálu",
            "resumo": "Blog zatím nemá žádný zveřejněný článek; tato stránka ukazuje, jak bude vypadat.",
            "corpo": [
                "Tento prostor promění videa z našeho kanálu YouTube na články ke klidnému čtení, s videem vedle "
                "textu. Zatím je to jen ukázka, bez propojeného videa — skutečné články přijdou brzy.",
            ],
        },
        "ro": {
            "titulo": "În curând: articole din videoclipurile canalului",
            "resumo": "Blogul nu are încă niciun articol publicat; această pagină arată cum va arăta.",
            "corpo": [
                "Acest spațiu va transforma videoclipurile de pe canalul nostru de YouTube în articole de citit în "
                "liniște, cu videoclipul lângă text. Deocamdată este doar un exemplu, fără niciun videoclip legat — "
                "articolele adevărate vor urma curând.",
            ],
        },
        "el": {
            "titulo": "Σύντομα: άρθρα από τα βίντεο του καναλιού",
            "resumo": "Το blog δεν έχει ακόμη κανένα δημοσιευμένο άρθρο· αυτή η σελίδα δείχνει πώς θα μοιάζει.",
            "corpo": [
                "Αυτός ο χώρος θα μετατρέψει τα βίντεο του καναλιού μας στο YouTube σε άρθρα για ήρεμο διάβασμα, με το "
                "βίντεο δίπλα στο κείμενο. Προς το παρόν είναι απλώς ένα παράδειγμα, χωρίς κανένα συνδεδεμένο βίντεο — "
                "τα πραγματικά άρθρα έρχονται σύντομα.",
            ],
        },
        "ru": {
            "titulo": "Скоро: статьи по видео с нашего канала",
            "resumo": "В блоге пока нет ни одной опубликованной статьи; эта страница показывает, как он будет выглядеть.",
            "corpo": [
                "Этот раздел превратит видео с нашего канала YouTube в статьи для спокойного чтения, с видео рядом с "
                "текстом. Пока это только пример, без привязанного видео — настоящие статьи появятся скоро.",
            ],
        },
        "tr": {
            "titulo": "Yakında: kanalımızın videolarından makaleler",
            "resumo": "Blogda henüz yayımlanmış bir makale yok; bu sayfa nasıl görüneceğini gösteriyor.",
            "corpo": [
                "Bu alan, YouTube kanalımızdaki videoları, videonun metnin yanında olduğu, sakince okunacak makalelere "
                "dönüştürecek. Şimdilik bu sadece bağlı bir videosu olmayan bir örnek — gerçek makaleler yakında "
                "geliyor.",
            ],
        },
        "zh": {
            "titulo": "即将推出：根据频道视频撰写的文章",
            "resumo": "博客目前还没有发布任何文章；这个页面展示了它未来的样子。",
            "corpo": [
                "这个版块将把我们 YouTube 频道的视频，变成配有视频、可以慢慢阅读的文章。目前这只是一个示例，还没有"
                "链接任何视频——真正的文章很快就会发布。",
            ],
        },
        "ja": {
            "titulo": "近日公開：チャンネルの動画から記事を作成",
            "resumo": "ブログにはまだ公開された記事がありません。このページはその完成イメージを示しています。",
            "corpo": [
                "このスペースでは、YouTubeチャンネルの動画を、動画と並べてじっくり読める記事に変えていきます。今はまだ"
                "動画がリンクされていない例にすぎません。本当の記事はまもなく公開されます。",
            ],
        },
        "ko": {
            "titulo": "곧 공개: 채널 영상을 바탕으로 한 글",
            "resumo": "블로그에는 아직 게시된 글이 없습니다. 이 페이지는 앞으로 어떤 모습일지 보여줍니다.",
            "corpo": [
                "이 공간은 저희 유튜브 채널의 영상을 영상과 함께 천천히 읽을 수 있는 글로 바꿀 예정입니다. 지금은 아직 "
                "연결된 영상이 없는 예시일 뿐이며, 진짜 글은 곧 올라옵니다.",
            ],
        },
        "hi": {
            "titulo": "जल्द आ रहा है: चैनल के वीडियो पर आधारित लेख",
            "resumo": "ब्लॉग में अभी तक कोई प्रकाशित लेख नहीं है; यह पन्ना दिखाता है कि यह कैसा दिखेगा।",
            "corpo": [
                "यह जगह हमारे YouTube चैनल के वीडियो को, वीडियो के साथ आराम से पढ़े जाने वाले लेखों में बदल देगी। "
                "फ़िलहाल यह सिर्फ़ एक उदाहरण है, जिसमें अभी कोई वीडियो जोड़ा नहीं गया है — असली लेख जल्द ही आएंगे।",
            ],
        },
        "ca": {
            "titulo": "Properament: articles a partir dels vídeos del canal",
            "resumo": "El blog encara no té cap article publicat; aquesta pàgina mostra com quedarà.",
            "corpo": [
                "Aquest espai convertirà els vídeos del nostre canal de YouTube en articles per llegir amb calma, amb "
                "el vídeo al costat del text. De moment és només un exemple, sense cap vídeo enllaçat: els articles de "
                "debò arribaran aviat.",
            ],
        },
        "uk": {
            "titulo": "Незабаром: статті за відео нашого каналу",
            "resumo": "У блозі ще немає жодної опублікованої статті; ця сторінка показує, як він виглядатиме.",
            "corpo": [
                "Цей розділ перетворить відео з нашого каналу YouTube на статті для спокійного читання, з відео поруч "
                "із текстом. Поки що це лише приклад, без жодного прив'язаного відео — справжні статті з'являться "
                "незабаром.",
            ],
        },
        "id": {
            "titulo": "Segera hadir: artikel dari video kanal kami",
            "resumo": "Blog ini belum memiliki artikel yang diterbitkan; halaman ini menunjukkan tampilannya nanti.",
            "corpo": [
                "Ruang ini akan mengubah video dari kanal YouTube kami menjadi artikel untuk dibaca dengan santai, "
                "dengan video di samping teksnya. Untuk saat ini masih sekadar contoh, tanpa video yang terhubung — "
                "artikel sungguhan akan segera hadir.",
            ],
        },
        "vi": {
            "titulo": "Sắp ra mắt: bài viết từ video của kênh",
            "resumo": "Blog chưa có bài viết nào được đăng; trang này cho thấy nó sẽ trông như thế nào.",
            "corpo": [
                "Không gian này sẽ biến các video trên kênh YouTube của chúng tôi thành những bài viết để đọc thong "
                "thả, với video đặt cạnh văn bản. Hiện tại đây chỉ là một ví dụ, chưa có video nào được gắn — các bài "
                "viết thật sẽ sớm xuất hiện.",
            ],
        },
    },
}

CAMINHOS = {nome: f"/blog-{nome}" for nome in ARTIGOS}
NOMES = tuple(ARTIGOS)

for _nome in ARTIGOS:
    ARTIGOS[_nome]["pt-br"] = _ptbr.derivar_tudo(ARTIGOS[_nome]["pt"])


def lista(lingua: str = "pt") -> list[dict]:
    """Os artigos na `lingua`, para o índice `/blog`: `{nome, caminho, titulo, resumo}`."""
    saida = []
    for nome in NOMES:
        d = ARTIGOS[nome].get(lingua) or ARTIGOS[nome]["pt"]
        saida.append({"nome": nome, "caminho": CAMINHOS[nome], "titulo": d["titulo"], "resumo": d["resumo"]})
    return saida


def artigo(nome: str, lingua: str = "pt") -> dict:
    """O artigo `nome` na `lingua` (o português se não houver): `{titulo, resumo, corpo: [paragrafos], video_id}`."""
    d = ARTIGOS[nome].get(lingua) or ARTIGOS[nome]["pt"]
    return {"titulo": d["titulo"], "resumo": d["resumo"], "corpo": list(d["corpo"]), "video_id": ARTIGOS[nome]["video_id"]}
