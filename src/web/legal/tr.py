"""Koşullar, gizlilik ve iletişim Türkçe: `pt.py` çevirisi (aynı sayfalar, bölümler, paragraflar ve {yer tutucular}). Anadili konuşanlarca denetlenmedi; Portekizce geçerlidir."""
FRASES = {
    "responsavel_com": "Hizmeti {nome} yönetir.",
    "responsavel_sem": "Hizmeti yazarı, yani onu çevrimiçi sunan kişi yönetir.",
    "contacto_com": "Bize {email} adresinden ulaşabilirsiniz.",
    "contacto_sem": "Şu anda herkese açık bir iletişim yok.",
    "contacto_pagina_com": "Sorular, hatalar ya da öneriler için {email} adresine yazın. Bir derneği, bir belediyeyi ya da bir matbaayı mı temsil ediyorsunuz? Siz de bize yazın.",
    "contacto_pagina_sem": "Şu anda herkese açık bir iletişim yok. Sitede yorum bırakabilirsiniz; yorumlar herkese açıktır, bu yüzden oraya iletişim bilgisi yazmayın.",
    "atualizado": "1 Ocak 2027",
}

AVISO = ("Geçici sürüm; hukuki destekle gözden geçirilmelidir. Burada bir şey hizmetin yaptığından farklıysa düzeltmemizi isteyin. "
         "Bu, anadili konuşanlarca denetlenmemiş bir çeviridir: sürümler farklıysa Portekizce sürüm geçerlidir.")

TEXTOS = {
    "termos": {
        "titulo": "Kullanım koşulları",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Bu hizmet nedir",
             "paragrafos": ["Bilet Üreticisi, şenlikler ve bağış kampanyaları için numaralı biletler ve fiyat listesi, kupon, etiket, afiş ve takvim gibi başka malzemeler oluşturur. Numara çekmek için bir sayfası da vardır. Bilet satmaz, çekilişin parasını almaz ve katılımcı listesi tutmaz. Çekilişin tek başına hukuki bir değeri yoktur.",
                            "{responsavel}"]},
            {"titulo": "Çekilişi düzenleyen ondan sorumludur",
             "paragrafos": ["Çekilişler, tombalalar ve piyangolar duruma göre değişen yasal kurallara tabidir (örneğin belediye izinleri ve dernekler için kurallar). "
                            "Çekilişi düzenleyen, yasaya uymaktan, ücret tahsil etmekten ve ödülleri teslim etmekten tek başına sorumludur. Bu hizmet hukuki danışmanlık vermez."]},
            {"titulo": "İzin verilen kullanım",
             "paragrafos": ["Hizmet ücretsizdir ve makul kullanım içindir. Sahtekârlık biletleri üretmek ya da sunucuyu aşırı yüklemek için kullanılamaz: dosya boyutuna, "
                            "istek başına numaraya ({max_numeros}) ve dakikada isteğe sınırlar vardır; aynı anda yalnızca bir üretim yapılır."]},
            {"titulo": "Dosyalarınız",
             "paragrafos": ["Şablon ve rakamlar yalnızca biletlerinizi üretmeye yarar ve {validade} dakika etkinlik olmazsa ya da «Hepsini temizle»ye bastığınızda sunucudan silinir. "
                            "Başka hiçbir şey için kullanmayız. Sizin kalırlar: yalnızca yüklediklerinizi kullanma hakkınız olmalıdır (görseller, yazı tipleri, logolar)."]},
            {"titulo": "Garanti yok",
             "paragrafos": ["Hizmet «olduğu gibi» sunulur; her zaman erişilebilir ya da hatasız olacağına dair garanti yoktur. Yazdırmadan önce PDF'leri her zaman kontrol edin (hizmet "
                            "üretilen numaraları doğrular, ancak son kontrol size aittir). Yasanın izin verdiği ölçüde, hizmetin kullanımına bağlı zararlardan sorumlu değiliz."]},
            {"titulo": "Değişiklikler",
             "paragrafos": ["Bu koşullar değişebilir; son güncelleme tarihi {atualizado}. Hizmet bir gün ücretli olursa, ücret almadan önce bu açıkça söylenecektir."]},
            {"titulo": "İletişim", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Gizlilik politikası",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Özet",
             "paragrafos": ["Hesap, reklam ve üçüncü taraf izleme aracı yoktur. Dosyalarınız {validade} dakika içinde sunucudan silinir. "
                            "Kullanım istatistikleri yalnızca toplu sayılardır."]},
            {"titulo": "Hangi verileri işleriz",
             "paragrafos": ["Yüklediğiniz dosyalar (şablon ve rakamlar) yalnızca biletleri üretmek için işlenir, sunucuda geçici bir klasörde durur ve {validade} dakika etkinlik olmazsa "
                            "ya da «Hepsini temizle»ye bastığınızda silinir."
                            " Biletler için yazdığınız metinler, örneğin arka yüzdeki, yalnızca PDF'leri oluşturmak için kullanılır ve onlarla birlikte silinir; istatistiklere veya kayıtlara girmez, arka yüz metni başka bir cihaz için verilen koda da eklenmez."
                            " Her bilete farklı bir metin koyarsanız (örneğin davetli adları), seçilen sütun sunucuya yalnızca önizlemeyi ve PDF'yi oluşturmak için gönderilir. Bellekte işlenir ve yanıt alındıktan sonra saklanmaz: ne diskte ne de kayıtlarda, istatistiklerde veya hata mesajlarında.",
                            "Hizmetin nasıl kullanıldığını bilmek için sayımlar kaydederiz: kaç ziyaret, üretim ve indirme, seçilen dil ve tema ile ekran türü. "
                            "Ziyaretin ülkesini de kaydederiz (yalnızca kodu, örneğin «PT»); bunu barındırma ağı IP adresinden çıkarır, IP'nin kendisini saklamayız. IP adreslerini, dosya adlarını, dosya içeriğini ve tarayıcının tam kimliğini asla kaydetmeyiz.",
                            "IP adresi yalnızca bellekte, bir an için, dakikadaki istek sayısını sınırlamak amacıyla kullanılır ve bizce saklanmaz. Barındırma sağlayıcısı "
                            "(Frankfurt'taki Render, Avrupa Birliği) teknik kayıtlarında IP adreslerini tutabilir.",
                            "Yaka kartları, sertifikalar ve masa isimliklerinde isim listesi ve metinler yalnızca PDF'i oluşturmak için sunucuya gönderilir ve saklanmaz. Sayımlara yalnızca seçilen tasarım ve yaklaşık isim sayısı (aralık olarak) girer."]},
            {"titulo": "Tarayıcınızda",
             "paragrafos": ["Tarayıcınızda (yerel depolama) tercihlerinizi saklarız: dil, görsel tema, açık veya koyu mod ve formun son değerleri. "
                            "Yıldan yıla işi tekrarlamamanız için rakam dosyası da tarayıcınızda kalabilir (asla sunucumuzda değil); «Hepsini temizle» onu siler. "
                            "Reklam ya da izleme çerezleri kullanmayız.",
                            "Çekiliş sayfasında yaptığınız çekilişler (tarih, başlık, çekilen numaralar ve bağlantı) tarayıcınızda, yalnızca bu cihazda ve alıcı adları olmadan bir listede tutulur; her birini ya da tümünü aynı sayfadan silebilirsiniz.",
                            "Blogdaki videolar Google'a ait YouTube'dadır. Oynatıcı yalnızca videoya tıkladığınızda açılır; o andan itibaren YouTube IP adresinizi alır ve kendi gizlilik kurallarını uygular."]},
            {"titulo": '“Kayıtlarım”',
             "paragrafos": ['“Bir sonraki sefer için kaydet” düğmesi, şablonu, rakamları ve seçenekleri, seçtiğiniz adla, yalnızca kendi tarayıcınızda kaydeder; bunlar hiçbir zaman sunucumuza ulaşmaz ve aynı pencerede istediğiniz an silebilirsiniz.',
                            'Aynı kaydı başka bir cihazda kullanmak için bir kod isterseniz, yalnızca seçenekler ve verdiğiniz ad (dosyalar değil) 90 gün boyunca sunucuda kalır; bu sürenin ardından kod kendiliğinden çalışmayı bırakır.']},
            {"titulo": "Hukuki dayanak ve saklama",
             "paragrafos": ["Bu verileri, hizmeti sunma ve güvenli tutma konusundaki meşru menfaat temelinde işleriz (GDPR, madde 6/1-f). Dosyalar dakikalarca durur; "
                            "toplu sayımlar kimseyi tanımlamaz."]},
            {"titulo": "Numara tablosu",
             "paragrafos": ["«Numara tablosu» sayfasında dolu numaralar, yazdığınız adlar ve çekilişin adı, siz «Hepsini sil»e basana ya da bu sitenin verilerini temizleyene kadar yalnızca tarayıcınızda (yerel depolama) saklanır; bazı tarayıcılar uzun süre ziyaret olmazsa onları kendiliğinden siler. Onları sunucumuza göndermeyiz ve istatistiklere girmezler.",
                            "Adlar sayfadan yalnızca siz aldığınızda çıkar: kaydettiğiniz dosyada ya da listede veya göstermeyi seçerseniz görselde. Çekilişe yalnızca numaralar geçer. Bunlar başka kişilerin verileridir: onları yalnızca gerektiği sürece saklamak ve yalnızca görmesi gerekenlere göstermek çekilişi düzenleyenin sorumluluğundadır."]},
            {"titulo": "Bingo kartları",
             "paragrafos": ["“Bingo kartları” sayfasında kelimeler ve etkinliğin adı yalnızca PDF'i oluşturmak için sunucuya gönderilir ve orada saklanmaz. Sayımlara yalnızca bingo türü ve yaklaşık kart sayısı (aralık olarak) girer. Seçimleriniz, kelimeler ve çıkanlar, oyun kaybolmasın diye “Baştan başla” düğmesine basana veya bu sitenin verilerini silene kadar tarayıcınızda (yerel depolama) kalır."]},
            {"titulo": "Etkinlik listeleri",
             "paragrafos": ["Etkinlik listelerinde (katılım, görevler ve kim ne getiriyor) yazdıklarınız yalnızca PDF'i oluşturmak için sunucuya gönderilir ve saklanmaz. Sayımlara yalnızca seçilen liste ve boş olup olmadığı girer."]},
            {"titulo": "Masa planı",
             "paragrafos": ["“Masa planı” sayfasında yapıştırdığınız adlar, yemeğin adı ve masalar yalnızca tarayıcınızda (yerel depolama) saklanır; “Hepsini sil” düğmesine basana ya da bu sitenin verilerini silene kadar. Bunları sunucumuza göndermeyiz ve istatistiklere girmez. Adlar oradan yalnızca yazdırırsanız çıkar. Bunlar başkalarının verileridir: yalnızca gerektiği sürece saklayın."]},
            {"titulo": "Haklarınız",
             "paragrafos": ["Erişim, düzeltme, silme ve itiraz hakkınız ile veri koruma otoritenize şikâyet hakkınız vardır (Portekiz'de CNPD, cnpd.pt). "
                            "Sizi tanımlayan veri saklamadığımız için pratikte erişilecek ya da silinecek az şey vardır; sorunuz varsa bize ulaşın."]},
            {"titulo": "Kim sorumludur", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Güncelleme", "paragrafos": ["Son güncelleme: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "İletişim",
        "aviso": "",
        "seccoes": [
            {"titulo": "Bize yazın",
             "paragrafos": ["{contacto_pagina}",
                            "Bir hata bulursanız ne yaptığınızı ve ne beklediğinizi yazın; kişisel veri içeriyorsa şablonunuzu göndermeyin."]},
        ],
    },
}
