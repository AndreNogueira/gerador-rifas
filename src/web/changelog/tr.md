# Changelog (Türkçe özet)

`../CHANGELOG.md` dosyasının çevrilmiş özeti: aynı sürümler, bölümler ve maddeler, daha kısa. Tam metin Portekizcedir.

## 4.0.0 — 2026-12-19

- Artık [çekilişi yapabilir](/sorteio), sonucu paylaşabilir ve kazanan kartını indirebilirsiniz.
- Artık A4, A3 veya A2 boyutunda [şenlik afişi hazırlayabilirsiniz](/cartaz).
- Artık yazdırmaya hazır bir [etkinlik takvimi planlayabilirsiniz](/calendario-de-atividades).
- Artık [şablonu ve seçenekleri bir adla kaydedebilirsiniz](/criar), “Kayıtlarım” bölümünde.
- Artık Canva'yı açmadan [bilet tasarımını galeriden seçebilirsiniz](/criar).

### Yeni
- **[Çözümlü örnek kılavuzu](/exemplo-de-rifa-resolvido)**: baştan sona kurgu ama eksiksiz bir örneği anlatan yeni sayfa — bir okulun Noel çekilişi, hedef, fiyat, baskı sayısı, sınıf başına seri, üç haftalık satış ve çekilişle, hepsi somut sayılarla.
- **[«Çekiliş mi, başka yol mu» kılavuzu](/rifa-ou-outra-forma-de-angariar-fundos)**: çekilişi kek satışı, kitle fonlaması ve ek aidatla karşılaştıran yeni sayfa — her yöntemin emeği, getirisi ve hesap verme şekli.
- **QR doğrulama sayfasında tanıtım bağlantısı**: bir biletin kodunu doğrulayan sayfa artık siteye bir bağlantı da gösteriyor ve kendi çekilişinizi ücretsiz oluşturmaya davet ediyor.
- **Biletteki isteğe bağlı imza**: her biletin altbilgisinde küçük bir satırda sitenin adresini gösteren yeni kutu (varsayılan olarak kapalı), böylece bileti fotoğraflayan veya saklayan kişi de üreticiyi bulabilir.
- **Yeni ana sayfa**: `/` artık hizmeti açıklıyor; oluşturucu `/criar` adresine taşındı, eski bağlantılardan yönlendirmelerle.
- **Yeniden düzenlenmiş üst menü**, kategorilere göre (Oluştur, Öğren, Araçlar), artık başlığın tüm genişliğinde.
- **Çerez bildirimi**: dil, tema ve kontrast artık çerezlerde saklanıyor, ilk seferde göze batmayan bir bildirimle.
- **Etkinlik takvimi**: haftanın birkaç gününü, her biri kendi ayarıyla planlamak için yeni araç.
- **Kendi şablonuyla numaralı etiketler**: boyut ve biçim seçilebilir, otomatik numaralandırma.
- **Blog**: `/blog` sayfası, 23 dilde; kanalın dokuz videosunun her biri için uzun bir yazı içerir. Video, siz ona tıklayana kadar YouTube'a bağlanmaz.
- **Parti afişi**: A4/A3/A2 boyutunda yeni oluşturucu; parti programı, kendi arka plan görseliniz ve bir QR koduyla (örneğin fiyat listesi için).
- **Çekilen numarayı sesli okutma**: Çekiliş sayfasında bir düğme.
- **Kazanan kartı**: ödülü, çekilen numarayı ve doğrulama QR kodunu içeren PDF.
- **Matbaa için sipariş fişi**: parti özelliklerini içeren tek sayfalık PDF.
- **Alıcıya hazır WhatsApp mesajı**, bilet numarası ve çekiliş saatiyle.
- **Nakit satış mutabakatı**, kârlılık hesaplayıcısında.
- **Birden fazla ödüllü çekiliş**, her biri kendi doğrulanabilir herkese açık koduyla.
- **API: kendi kendine üyelik** ile küçük kotalı anahtarlar, sahibiyle iletişime geçmeden.
- **API: parti bitiminde callback**, yalnızca periyodik sorgulama yerine.
- **API: istek penceresi, idempotans anahtarı, ücretsiz doğrulama, parti başına kupon ve etiket**.
- **API tanıtım sayfası** (`/api-publica`, altbilgide bağlantılı), ne işe yaradığını anlatır ve zaten anahtar istenebilen Swagger belgelerine yönlendirir.
- **Kayıtlarım**: yeni bir düğme şablonu, rakam dosyasını ve tüm seçenekleri bir ada kaydeder, daha sonra tekrar kullanmak için — her şey tarayıcıda kalır. Sunucu, yalnızca seçenekleri (dosyaları değil) başka bir cihaza taşımak için 90 gün geçerli bir kod isterseniz bu seçenekleri ve adı saklar.
- **Kimseyi beklemeden API anahtarı:** anahtar isteyen bir kod alır ve onaydan sonra anahtarı yalnızca bir kez kendisi teslim alır. Hesap ya da e-posta gerekmez.
- **Yazarlı ve tarihli kılavuzlar:** her kılavuz kimin yazdığını ve ne zaman güncellendiğini belirtir.
- **Sahip paneli:** boyuta göre üretilen çekilişler, ayrı sayılan robotlar ve veritabanı kapalı olsa bile üretim hatalarında uyarı.
- **Çekiliş sonucunu paylaşma:** tek bir düğme, herkesin doğrulayabilmesi için numaraları ve bağlantıyı gönderir.
- **Belediye için sayfa:** çekiliş rehberi yöntemi tek sayfada anlatır; yazdırıp izin başvurusuna ekleyebilirsiniz.
- **Bir A4 sayfaya kaç bilet sığar:** bilet sayısı rehberinde çeşitli boyutları gösteren bir tablo var.
- **Canva ve Word:** sık sorulan sorular, bu programlarda hazırlanan biletlerin nasıl numaralandırılacağını açıklıyor.
- **Telefonda düzenleyici:** bir liste, biletin herhangi bir öğesini çizimde parmakla denk getirmeye gerek kalmadan seçer.
- **Daha küçük biletler:** galeride A4 sayfası başına 5, 8 veya 10 bilet seçin ve kaç sayfa harcayacağınızı hemen görün.
- **Bilette fiyat ve izin:** galeri tasarımlarında iki isteğe bağlı alan. İzin numarası küçük puntoyla basılır.
- **Ne kadar toplayacaksınız:** bir biletin fiyatını yazın ve hepsini satarsanız çıkan hesabı görün.
- **Bir tasarımla başlayın:** ana sayfada bir tasarıma dokunun, oluşturucu o tasarım seçili olarak açılsın.
- **QR kodunda çekiliş kimliği:** çekilişinizi aynı adlı diğerlerinden ayırır. Aynı çekilişi yeniden basmak için saklayın.
- **Yorumdan alıntı:** yorum yaparken onu alıntılamamıza izin verebilirsiniz. İsteğe bağlıdır ve varsayılan olarak kapalıdır.
- **Yazdırılabilir çekiliş bileti şablonları:** 25 tasarımı etkinliklere göre gösteren yeni bir sayfa; her biri oluşturucuyu o tasarım seçili olarak açar.
- **100 numaralı çekiliş tablosu:** her numarayı alan kişinin adını elle yazmak için 00'dan 99'a veya 1'den 100'e kadar 100 kutulu bir A4 sayfası. Sonunda çekilişe bağlantı verir.
- **Matbaalar için kılavuz:** müşteriler için çekiliş bileti basanlara yönelik yeni bir sayfa; siparişten teslimata kadar. Ana sayfadan, API'den ve sipariş fişinden bağlanır.
- **Deste deste numaralandırma:** her PDF'nin sayfalarını birlikte kesin; her bilet destesi sıralı çıkar. “Numaraların sırası” bölümünden seçilir.
- **Koçan teslim çizelgesi:** koçan başına bilet sayısını girin ve satıcı, tarih, satılan, iade ve paraf için yer bulunan, koçan başına bir satırlık PDF indirin.
- **Yalnızca satılan biletler arasında çekiliş:** [çekilişte](/sorteio) bilet listesini açın veya numaraları yapıştırın; yalnızca onlar katılır. Adlar cihazınızdan çıkmaz ve bağlantıyı alan kişi hangi listenin kullanıldığını doğrulayabilir.
- **Tam ekran çekiliş:** şenlikte yansıtmak için. [Çekilişte](/sorteio) başlık, kısa bir geri sayım ve dev rakamlarla kazanan numara, her seferinde bir ödül.
- **İkişer ikişer numaralandırma ve sonek:** ikişer, beşer veya başka bir artışla sayın ve rakamlardan sonra metin ekleyin (0001-A). “Numara artışı” ve “Sonek” alanlarındadır.
- **[Yaka kartları, sertifikalar ve masa isimlikleri](/crachas-e-certificados):** isim listesini yapıştırıp tek bir A4 PDF indirin; uzun isimler küçülür ve liste saklanmaz.
- **Boş ve dolu numaralar tablosu:** [tabloda](/quadro-de-numeros) alınmış numaraları işaretleyin, yalnızca numaralı bir görsel paylaşın ve sonunda dolular arasında çekiliş yapın. Adlar cihazınızda kalır.
- **Biletin arkasında metin:** kuralları, ödül teslimini veya iletişim bilgilerini “Arka yüz metni” alanına yazın; PDF'de her yapraktan sonra çift taraflı baskıya hazır arka yüzü gelir.
- **Çekiliş görseli:** [çekilişte](/sorteio) sosyal medya için sonucun kare ya da dikey görselini oluşturun. Yaptığınız çekilişler yalnızca bu cihazdaki bir listede kalır.
- **Görsel olarak bilet belgesi:** alıcı için mesajda çekilişin adı, numara ve çekiliş tarihiyle paylaşabileceğiniz veya indirebileceğiniz bir görsel oluşturun. Alıcı adı ve fiyat içermez, kâğıt biletin yerine geçmediğini belirtir.
- **İsim çekilişi:** [çekilişte](/sorteio) bir isim listesi yapıştırıp çarkı çevirin; liste uzunsa isimler ekranda akar. Çıkanları listeden kaldırabilirsiniz ve siz istemedikçe isimler cihazınızdan ayrılmaz.
- **[Bingo kartları ve çekiliş](/cartoes-de-bingo):** 75 veya 90 sayılı ya da kelimeli, hepsi farklı kartlar tek bir PDF'te. Etkinlik günü sayıları sesli olarak tam ekranda çekin ve kazanan kartı kontrol edin. Para tutarı yoktur.
- **Hazır perforeli kâğıtlar:** ölçüsüne göre biçimi seçin, test sayfasını yazdırın ve yazıcının kaymasını düzeltin: her bilet kendi kartına denk gelir.
- **Çekiliş web sitenizde:** [çekilişte](/sorteio) “Web siteme ekle”, sonucu veya boş bir çekilişi derneğinizin sayfasında göstermek için HTML kodunu verir. Çerez kullanmaz ve hiçbir şey kaydetmez.
- **Bilette barkod:** numara Code 128 olarak basılır, okuyucu sizin yerinize yazar; galeri tasarımlarında ve numaralı etiketlerde. Doğrulama QR kodunun yerini tutmaz.
- **Numaralı bileklikler:** numaralı etiketlerde artık “Kâğıt bileklik” boyutu var (19 × 256 mm, A4 başına 10), yapıştırma ucu boş, numara görünürde.
- **[Etkinlik listeleri](/folhas-de-organizacao):** katılım, görev ve “kim ne getiriyor” listelerini ekranda doldurun ya da boş yazdırın, A4 PDF olarak.
- **Masa planı:** [masa planında](/mapa-de-mesas) adları yapıştırın, kişileri masalara dağıtın, planı ve listeyi yazdırın. Yer eksikse uyarır ve adlar cihazınızda kalır.
- **Takımlar, eşler ve yılbaşı çekilişi:** [çekilişte](/sorteio) adları yapıştırıp takım veya eş oluşturun ya da kime kimin çıkmayacağına kural koyarak yılbaşı çekilişi yapın. Herkes kendi bağlantısını alır ve adlar sunucumuza gönderilmez.
- **Telefon daveti ve takvim:** [şenlik afişinde](/cartaz) kare ya da dikey bir görsel ile Google, Apple veya Outlook takvimi için bir dosya indirin.
- **Her bilette bir ad:** bir hesap tablosunu CSV olarak açın, sütunu ve konumu seçin: her satır bir bilet olur. Uzun adlar küçülür, fazla veya eksik satırlar bildirilir ve liste saklanmaz.
- Çekilişte duyurduğunuz drand saatini ya da turunu artık aynen isteyebilirsiniz; sonuç turu ve saati gösterir.

### İyileştirildi
- **Eğitim ve Yardım birleştirildi** tek bir bölümde.
- **Yönetim paneli**: günlük kayıtlar tablosu artık sayfalanmış durumda.
- **Rapor e-postaları birleştirildi**; istatistiklerde daha fazla ülke ve bot isimle görünüyor.
- **Kağıt sayfa tahmini**, oluşturmadan önce özette.
- **Lisans uyarısı**, oluşturucunun ilk adımında.
- **API: istek sınırı başlıkları** tüm yanıtlarda.
- **Oturum süresi dolmak üzere uyarısı**: "Oluştur" adımında, hareketsizlik nedeniyle süre dolmasına birkaç dakika kala göze çarpmayan bir uyarı görünür; çalışmayı kaybetmeden devam etmek için bir düğme sunar.
- **Daha zengin ana sayfa**: üç adımda nasıl çalıştığı, kılavuzlara bağlanan kullanım örnekleri ve sık sorulan soruların özeti.
- **Görselli ana sayfa**: numaralı sayfa, her adımdan bir kesit ve galeriden tasarımlar, seçtiğiniz dilde. Metinler daha kısa.
- **Microsoft Clarity kaldırıldı**: site, üçüncü taraf çerezleri kaydeden bu ziyaret analizi aracını artık kullanmıyor.
- **Herkese açık çekiliş kodu**: kılavuzlar, yardım ve SSS artık piyango yerine drand'ın herkese açık rastgeleliğini öneriyor.
- **Sayfalar daha hızlı görünüyor:** yavaş ağda bile üst bölüm bir saniyeden kısa sürede görünür ve sayfalar yüklenirken artık zıplamaz.
- **Yüklü uygulama:** seçilen dilde doğrudan üreticide açılır ve ilk ziyaretten hemen sonra internetsiz çalışır.
- **"Oluştur" menüsü dizüstünde görünür:** üst bölümde dil, kodu yazan bir küreye dönüştü.
- **Hesaplayıcı:** sonuçlar öne çıkar, "1.500" veya "2 €" gibi değerleri anlar, anlamadığında uyarır.
- **Afiş:** A3 ve A2'de A4 ile aynı düzen ve büyük yazı; uzun başlık iki satıra geçer.
- **Örneği kullanmadan önce uyarı:** henüz bir şey yazılmadıysa galeri ve afiş, örnek metinlerle devam etmeden önce sorar.
- **Açık API:** bir toplu iş başarısız olunca günlük kota geri gelir; belgelerden dosya yüklenebilir ve hatalar açıklanır.
- **Okul ve dernek kılavuzları:** 30.000 numara sınırını belirtir; okul kılavuzu adımların özetiyle başlar.
- **Daha anlaşılır çekiliş:** “tohum” artık “herkese açık çekiliş kodu” olarak adlandırılıyor ve onu drand'den almak ilk adım.
- **Silmeden önce sorar:** “Baştan başla” ve “Hepsini temizle”, kaybedilecek bir çalışma olduğunda onay ister.
- **İndirme:** düğmeler dosyanın hazırlandığını gösterir ve aynı dosyayı iki kez indirmez.
- **Paylaşma:** üst bölümdeki düğme bulunduğunuz sayfayı gönderir ve bağlantılar kendi dilinizde açılır.
- **Araçlara bağlanan rehberler:** adımlar çekilişe, düzenleyiciye, hesaplayıcıya ve diğer sayfalara götürür.
- **Portekiz'de izin:** sık sorulan sorular, iznin belediyeden (câmara municipal) istendiğini belirtiyor ve mevzuata bağlantı veriyor.
- **Alanın yanında hatalar:** “Oluştur” bölümünde açıklama düzeltilmesi gereken yerin altında görünür; ad yazılmadan “PDF oluştur” seçilirse doğrudan alana gidilir.
- **Sonuç gözünüzün önünde:** ilerleme ve hazır dosyalar “PDF oluştur” düğmesinin hemen altında görünür ve ekran sizi oraya götürür.
- **Doğru boyutta yazdırın:** indirirken “Gerçek boyut” veya %100 seçmenizi hatırlatırız.
- **Matbaa için sipariş formu:** numaralandırmanın PDF'te zaten bulunduğunu belirtir; perforaj ve koçanlar için yer vardır.
- **Gizlilik politikası:** her şeyin ne kadar süre saklandığını, yedeklerde nelerin kaldığını ve çekilişin ne zaman harici bir hizmete bağlandığını açıklar.
- **Tarayıcınızdaki hatalar:** site bir sayfanın hata verdiğini yalnızca üç koddan öğrenir; sizi tanımlayan hiçbir şey yoktur.
- **Çekiliş açıklaması:** sayfa nasıl çekiliş yapılacağını, sonucun neden doğrulanabildiğini ve satılmayan biletlerin nasıl dışarıda bırakılacağını anlatır.
- **Birbirine bağlı araçlar:** fiyat listesi, afiş, takvim ve hesap makinesinden oluşturucuya ulaşılır; hesap makinesi bilet sayısını da aktarır.
- **Tarayıcı çubuğu:** telefonda seçilen temanın rengini alır.
- **“template” yerine “modelo”:** Portekizce sürümde Canva dosyasının adı artık bütün sayfalarda aynı.
- **Hata iletileri:** sırada ne yapılacağını, Canva düğmelerinin kendi dilinizdeki adlarıyla söylüyor.
- **Ana sayfa, “Hakkında” ve sık sorulan sorular:** hepsi 23 dil diyor ve şablonunuza ne olduğunu daha iyi anlatıyor.
- **Satış kontrol çizelgesi:** çekilişin adı ve sütun başlıkları Rusça, Yunanca, Lehçe, Çekçe, Çince, Japonca ve Korece okunuyor.
- **Hesaplayıcı:** istek başına numara sınırı aşıldığında kaç isteğe bölmeniz gerektiğini söyleyip ilkini hazırlıyor.
- **Arama sonuçları:** sayfa açıklamaları birçok dilde daha eksiksiz.
- **Logo ve QR doğru yerde:** «Otomatik» konumuyla çekilişin boş bir alanına yerleşirler. Bir numarayı kapatırlarsa önizleme uyarır.
- **Fiyatlar yazıldığı gibi:** bilet fiyatı ve hesap makinesi daha fazla para birimini tanır, örneğin «kr. 5» veya «50.000đ». Yanlış yazılmış bir fiyat tahmin edilmek yerine reddedilir.
- **Boyuta göre yemek kuponları:** iki boyutlu bir fiyat listesinde, her boyut için kendi fiyatıyla bir kupon çıkar.
- **Çekiliş ve izin:** kılavuz ve sık sorulan sorular drand'ı açıklar; Portekiz'de satıştan önce yöntemin belediye ile kararlaştırılması gerektiğini hatırlatır.
- **Kazanan kartı:** çekiliş kimliğini kabul eder ve yazılar tüm dillerde iyi okunur.
- **Sahip paneli:** yazılmakta olan hedefler artık kaybolmaz; veritabanındaki kısa bir kesinti istatistiklerde boşluk bırakmaz.
- **Daha kolay bilet oluşturma:** yalnızca gerekli olanlar görünür; gerisi «Diğer seçenekler» ve «Listeler ve paylaşım» altında, gerektiğinde kendiliğinden açılır. Tamamlanan adımlar işaretlenir, üretmek için neyin eksik olduğu söylenir ve indirdikten sonra kontrol çizelgesi ile çekiliş önerilir.
- **Üstte daha az kalabalık:** yorumlar ve sorun bildirme menüye taşındı; alt bilgide lisans bağlantısı var.
- Ana sayfa artık yapılabilecekleri dört kartta, avantajları ayrı olarak gösteriyor ve her aracı açıklıyor.
- Arama motorlarındaki başlık ve açıklamalar artık önce çekiliş oluşturucudan, daha az Canva’dan söz ediyor.

### Düzeltildi
- **Galeri biletleri seçilen dilde**: "No", "Ad:", "Tel.:" ve örnek metin hep Portekizce çıkıyordu. "Đ", "Ď" ve "ď" harfleri artık kare olarak basılmıyor. Tasarım seçicideki küçük resimler de dile göre değişir.
- **Daha güvenli bir site**: çok büyük dosya ve görseller, bozuk PDF'ler ve aşırı istekler için yeni sınırlar. IP adresleri artık sunucu günlüklerinde görünmüyor ve QR sayfası, kopyalanmış bir biletin aynı kodu gösterdiği konusunda uyarıyor.
- **Aynı anda iki çekiliş:** her sekmenin kendi işi var ve tasarımlar artık karışmıyor.
- **Sayfayı yenilemek:** ön ek, atlanacak numaralar, ad ve diğer tüm seçenekler korunur.
- **Ağ yarıda koparsa:** üretim uyarır ve kendiliğinden sürer; bir arıza artık siteyi boş bırakmaz ve yazılanları silmez.
- **İnternetsiz mesajlar:** araçlar neyin başarısız olduğunu söyler ve bağlantı dönünce önizlemeler geri gelir.
- **Oturum süresi doldu uyarısı:** yalnızca dosya kaybedenlere gösterilir, hiçbir şey üretmeyen sayfalarda hiç çıkmaz.
- **Galeri biletleri:** uzun başlık artık numaranın altında kalmıyor, tüm ödüller aynı yazıda ve 10 ödülle bile okunuyor.
- **Daha okunaklı afiş:** dernek adı ve serbest satırlar tüm tasarımlarda iyi okunur; başlık yoksa neyin eksik olduğu söylenir.
- **Etkinlik takvimi:** her gün hizalı tek bir satırdadır ve seçimler tema rengini kullanır.
- **Büyük yazı ve telefon:** iPhone'da bir alana dokunmak artık sayfayı büyütmez; yazı iki katken yana kaydırmak gerekmez.
- **Klavyeyle gezinme:** odak çerçevesi her temada üst bölümde iyi görünür ve üst bölüm artık iki satıra bölünmez.
- **Yedek:** "Kayıtlarım" kodlarını ve bağlantıyla paylaşılan tasarımları içerir.
- **Çekiliş bağlantısı:** alanları sonradan değiştirseniz bile her zaman ekranda görünen sonuca götürür.
- **Oturum dosyaları:** sayfa kullanılırken artık 30 dakika sonra kaybolmuyor.
- **Sunucu meşgulken şablon değiştirme:** ya her şey değişir ya da olduğu gibi kalır; ikisi artık karışmıyor.
- **“Kayıtlarım”:** her zaman ekranda olanı kaydeder ve QR kodu, imza ve kesim işaretleri dahil tüm seçenekleri geri getirir.
- **Fiyat listesi:** geçersiz bir fiyat olduğunda alanın yanında uyarır ve etkinlik türünü değiştirmek artık fiyatı veya fotoğrafı olan ürünleri silmiyor.
- **Paylaşılan fiyat listesi veya tasarım:** bağlantıyı açmak artık hazırlamakta olduğunuzu silmiyor; kendinizinkine dönebilirsiniz.
- **Kazanan kartı:** uzun ödül adları ve numaralar artık kesilmiyor.
- **Ekran okuyucular ve klavye:** çekilen numaralar seslendiriliyor ve fiyat listesindeki bir ürünün fotoğrafı fare olmadan eklenebiliyor.
- **Diğer dillerde düzenleyici:** başlangıç şablonu sitenin dilinde görünüyor.
- **Çözümlü örnek:** rehber, örneğin kurgu olduğunu söylüyor ve hesaplar doğru.
- **Destek sayfaları:** değişiklik günlüğü eski sürümleri katlıyor, “İletişim” her zaman çalışan bir yol gösteriyor ve “Sayfa bulunamadı” ana sayfaya ve rehberlere götürüyor.
- **Başka kelimeler arasındaki numara:** örnek numara başka kelimelerle aynı metin kutusundaysa onlar yerinde kalır ve numara artık üzerlerine basılmaz.
- **Hazır tasarımda rakamlar:** galeriyi kullananlara artık zorunlu olarak gösterilmez.
- **“0001” içeren metinler:** bir metin bilet numarasıyla karışıyorsa galeri neyi değiştireceğinizi açıklar.
- **Matbaa için sipariş formu:** biletler renkliyken artık “sadece siyah” demiyor; Rusça, Yunanca, Çince, Japonca ve Korece okunabiliyor.
- **Yedekler:** yıl geçişinde de 8 hafta sonra yenileriyle değiştirilir.
- **Eğitim:** tüm konular sayfada kalır, böylece tarayıcının araması onları bulur.
- **Videolar:** oynatılmadan önce beyaz görünenlerin artık bir kapak görseli var.
- **Tekil ve çoğul:** tek bilette artık “1 numara” ve “1 sayfa” yazıyor, dosya boyutu da dilinizin virgülünü veya noktasını kullanıyor.
- **Hesaplayıcıda para:** Portekiz'de “1500,00 €” yazılır ve kâr, hesaba katılan yüzdeyi gösteriyor.
- **Etkinlik takvimi:** bulunduğunuz yerdeki bugünün tarihinden başlıyor ve “Gün ekle” artık gün tekrarlamıyor.
- **Afiş başlığı:** hangi renkleri seçerseniz seçin okunuyor.
- **Bağlantılar ve kodlar:** kaydetmek veya açmak mümkün olmadığında ileti bunu açıkça söylüyor; bir tasarıma ait olmayan bağlantı da artık düzenleyicide beklenmedik hata vermiyor.
- **JavaScript olmadan:** uyarı sayfanın dilinde çıkıyor; Koşullar, Gizlilik ve değişiklik günlüğü bağlantıları da orada.
- **Gizlilik politikası:** kod istediğinizde bir kayda verdiğiniz adın da sunucuda kaldığını belirtiyor.
- **Brezilya'da izin:** Brezilya Portekizcesinde kılavuzlar, sık sorulan sorular ve oluşturucunun uyarısı belediye yerine Ministério da Fazenda'ya yönlendirir.
- **Oturum süresi doldu:** sayfa uyarır ve artık çalışmayan indirme düğmesini kaldırır.
- **Önizleme:** başlık, sayfadaki numaraları gösterir (atlamalar ve seriler olsa bile) ve sunucu meşgulken kendi kendine yeniden dener.
- **Sayfa başına çok bilet:** 24'ten fazlasında «PDF oluştur» her zaman onay ister.
- **90 derece döndürülmüş veya kırpılmış şablonlar:** numaralar doğru çıkar ya da sayfa PDF'nin neden uygun olmadığını söyler.
- **Benzer seriler:** «a-» ve «A-» artık birbirlerinin dosyalarını silmez; eğik çizgili bir önek de çalışır.
- **Çekiliş adı QR'da:** aksanlı harfler kaybolmak yerine aksansız olarak korunur.
- **Geçersiz değerler:** bazıları beklenmedik bir hata veriyordu; artık mesaj neyi düzeltmeniz gerektiğini söyler.
- **Çekiliş düzenleyicisi:** kenar çizgisi döndürülmüş metinleri takip eder ve «Çoğalt» resim sınırına uyar.
- **Örnek afiş:** seçtiğiniz biçimi, renkleri, logoyu ve arka planı korur.
- **Kayıpsız fiyat listesi:** bir fotoğraf hazırlanırken yazdıklarınız korunur; başlık ve menü kombinasyonları dile uyar.
- **Birden çok ödüllü çekiliş:** drand kodu doğru ödüle gider ve boş bir alan artık sıfır sayılmaz.
- **Tek bilet:** toplanacak tutarda «1 bilet» yazar ve uyarılarda artık «(s)» içeren kelimeler yok.
- **Windows uygulaması (sonraki sürüm):** temayı veya dili değiştirmek artık fiyat listesini, afişi, takvimi ya da düzenleyiciyi kapatmaz; değişikliklerle çıkmadan önce sorulur. Kaydedilen dosyalar aynen yeniden açılır.
- **Gizlilik politikası:** blogdaki bir YouTube videosunu izlediğinizde ne olduğunu açıklar.
- **Hazır tasarımlarda seriler:** önek («A-») numara kutusuna ve koçana sığar, «No» yazısını kapatmaz.
- **Oturum uyarısı:** «sona ermek üzere» uyarısı artık oluşturucuda yazarken çıkmaz.
- **Afiş ve düzenleyicideki görseller:** reddedilen görselin iletisi doğru sınırı söyler ve düzenleyici 5 görseli asla aşmaz.
- **Windows uygulamasında fiyat listesi (sonraki sürüm):** bir dosya açmak veya başka bir etkinlik seçmek artık çalışmanızı sormadan silmez.
- **Metinler:** Brezilya Portekizcesi, Rusça, Lehçe ve Ukraynaca teslim etiketleri ve kılavuzun taşma payı hakkında söylediği düzeltildi.
- **Erişilebilirlik ve görünüm:** bazı temalarda daha iyi kontrast, telefonda daha kolay dokunulan seçenekler, ekran okuyucu ve klavye için daha iyi destek; ayrıca sayfa artık yorumlardaki uzun adlarla veya Safari'de yana kaymıyor.
- **Oluşturucu ve QR:** hata iletileri doğru sınırı söylüyor, çekiliş adı QR sayfasında harf kaybedince uyarılıyorsunuz, değiştirilmiş bir kod artık onaylanmış gibi görünmüyor, galeri kaç PDF çıkacağını söylüyor ve bir şablonu yeniden yükleyince önizleme yenileniyor.
- **İndirilen dosyalar:** ad, sitenin dilinde geliyor.
- **Fiyat listesi, takvim ve düzenleyici:** iki boyutta artık hiçbir şey üst üste binmiyor, saatler ve etiketler daha okunaklı, Hintçede sayfalar hatasız açılıyor, yeni etkinlik sayılan bir günde başlıyor, her sekme kendi listesini tutuyor, değişiklikten sonra eski bağlantı görünmüyor ve düzenleyicide genişlik, yükseklik ve yazı boyutu yazılabiliyor.
- **Metinler:** Ukraynaca, Almanca ve İsveççede düğme adları düzeltildi, Brezilya Portekizcesinde Portekiz'den kalanlar temizlendi, Çince iletiler artık devlet piyangosundan söz etmiyor, «1 ürün» tekil yazılıyor ve kılavuzlardaki önekleri oluşturucu kabul ediyor.
- Windows uygulaması: düzenleyicide imkânsız bir ölçü, tasarımı dondurmak yerine hemen düzeltilir; takvimde yeni bir etkinlik sayılan ilk günde başlar ve “Sayılmaz” etiketi tam olarak okunur.
- Felemenkçe, İtalyanca, Rumence ve Katalancada metin artık arayüzde, eğitimlerde ve yardım sayfalarında okura her yerde aynı biçimde hitap ediyor.

## 3.104.0 — 2026-12-04

### Yeni
- **Yönetim panelinde hata sözlüğü** ("Erros" sekmesi): hata defterindeki her imza artık genellikle ne anlama geldiğine ve sahibin bunu görmezden gelebileceğine ya da kodu kontrol etmesi gerektiğine dair sade bir açıklama içeriyor, zaten gösterilen tür, rota, sınıf ve yerin yanında. Yeni veri yok: sadece panelin zaten sahip olduğunu yorumluyor.

## 3.103.0 — 2026-12-03

### İyileştirildi
- **İstatistiklerde daha fazla ülke ve adlandırılmış bot:** günlük rapor ve yönetim paneli artık her ülkenin adını gösteriyor (önceden sadece yaklaşık 20 ülkenin adı vardı) ve bot ziyaretlerinde bilinen botların adını (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot veya "Diğer bot"). Ham User-Agent asla saklanmaz: istatistiklere sadece kapalı bir listedeki bu ad ulaşır.

## 3.102.0 — 2026-12-03

### Yeni
- **Yeni «Sık sorulan sorular» sayfası** (`/perguntas-frequentes`, «Yardım» menüsünde): hizmetle ilgili 12 gerçek soru ve cevap — ücretsiz mi, hesaplar, yüklenen dosyalara ne olduğu, numara ve boyut sınırları, biletteki QR kodunun neyi kanıtladığı, çekilişin nasıl doğrulanabildiği, mobil ve uygulama olarak kurulum, diller, Windows uygulaması ve çekiliş için lisans. 23 dilin tamamında, `FAQPage` yapılandırılmış verileriyle.

## 3.101.0 — 2026-12-03

### Yeni
- **Çekiliş kârlılık hesaplayıcısı** (`/calculadora-de-rifa`): bilet fiyatını belirlemeden önce kazancı hesaplamak için tamamen tarayıcıda çalışan bir planlama aracı — ödül maliyetini, diğer giderleri, bilet fiyatını ve kaç bilet satmayı beklediğinizi girin, geliri, kazancı ve sadece giderleri karşılamak için kaç bilet satmanız gerektiğini görün.

## 3.100.0 — 2026-12-03

### Yeni
- **Yeni çekiliş terimleri sözlüğü** (`/glossario-de-rifas`): sitedeki ve oluşturucudaki terimleri sade bir dille açıklayan bir başvuru sayfası — seri ve önek, koçan, taşma payı, kontrol çizelgesi, doğrulanabilir çekiliş ve tohumu, tasarım galerisi, şablon, kesim işaretleri, doğrulama QR kodu, atlanacak numara, sayfa ve bilet, API toplu işi, fiyat listesi, fiş kuponu, rakamlar dosyası, teslim fişleri ve şablon düzenleyici. «Yardım» menüsünden ve «Nasıl yapılır» dizininden bağlantılı.

## 3.98.0 — 2026-11-28

### İyileştirildi
- **„Dernek için çekiliş nasıl yapılır” rehberi yeniden yazıldı**: kendi girişinde artık başka kitleleri (kulüpler, itfaiye) saymıyor; şimdi genel kurula hesap veren yönetim kurulundan, tüzükten, üye aidatlarından ve kurul öncesi hesapları kontrol eden saymandan bahsediyor.

## 3.97.0 — 2026-11-27

### İyileştirildi
- **"Okul için çekiliş nasıl yapılır" ve "…itfaiye için" kılavuzları yeniden yazıldı**: artık diğer hedef gruplar için kılavuzlarla aynı yapıyı ve cümleleri paylaşmıyor. Okul kılavuzu şimdi kimin karar verdiğinden (okul aile birliği veya okul kurulu), okul takviminden (veli toplantısı, dönem sonu) bahsediyor ve sadece bir ipucunda değil, metnin kendisinde, bilete asla bir öğrencinin adını veya başka bir kişisel bilgiyi yazmamayı vurguluyor. İtfaiye kılavuzu, birliğin kendi yönetim kurulundan veya komutanlığından, somut bir nedenden (bir araç, hortumlar, koruyucu ekipman), üniformayla ev ev satıştan ve her yıl tekrar satın alanların güvenini korumaya yardımcı olan doğrulama QR kodundan bahsediyor.

## 3.96.0 — 2026-11-27

### İyileştirildi
- **Kulüp ve mahalle şenliği kılavuzları artık kendine özgü içeriğe sahip**: `/rifas-para-clubes` ve `/rifas-para-festas`, diğer hedef kitle kılavuzlarıyla neredeyse aynı metni tekrar etmiyor; şimdi her birine özgü olanı anlatıyor — kulübün yönetim kurulu ve renkleri, sponsorlar; sakinler komitesi (veya sadece resmi bir dernek olmadan bir grup komşu) ve çekilişe kadar paradan kimin sorumlu olduğu.

## 3.95.0 — 2026-11-27

### Düzeltildi
- **Sayfa yüklendikten sonra ana sayfa başlığı**: JavaScript çalıştırmayanlara sunucunun zaten gönderdiği tam başlık yerine sadece “Gerador de Rifas” gösteriyordu; React artık doğru başlığı geri koyuyor.
- **Üst bilgide görsel kayma**: uygulama adının yanına ne sığdığını ölçmek, bir an için üst bilgiyi iki satıra geçirip sayfanın kalanını aşağı itebiliyordu; gerçek neden bulundu (reklamlar değildi) ve düzeltildi.

### İyileştirildi
- **Ana sayfa yüklendikten sonra açıklamayı ve kılavuzları kaybetmiyor**: “Nasıl çalışır”, öğretici, video, “Hakkımızda” ve “Nasıl yapılır” kılavuzları artık sadece “Yardım” menüsünde değil, sayfanın kendisinde de yer alıyor.
- **Diller paralel olarak yükleniyor**: arayüz metinlerini istemek, sadece sayfanın dilini belirlemek için dil listesini artık beklemiyor; bu, telefonlarda ve yavaş bağlantılarda ilk içeriği hızlandırıyor.
- **“Cemaat için çekiliş nasıl yapılır” kılavuzu kendi sesiyle**: cemaat konseyiyle karar, alıcıların güvenine yanıt olarak doğrulanabilir çekiliş ve artık belirli bir yerel makamdan bahsetmiyor (bölgeye göre değişir).

## 3.94.0 — 2026-11-26

### Düzeltildi
- **Galeri panelinde telefonda küçük yazı**: "Şablonunuz yok mu? Galeriden birini seçin" panelinde "Kaç ödül" listesi, tarih biçimi ve "tarihten önceki metin" alanı, önceki sürümde düzeltilen üç alan gibi 14 px olarak görünüyordu. Artık en az 16 px.
- **2. adım yalnızca gerçekten boşsa "(gerekli)" diyor**: galeriden bir şablon seçildiğinde (ki zaten rakamları hazır getirir), alan doluyken 2. adımın başlığı artık "(gerekli)" demiyor.

### İyileştirildi
- **Ana sayfa açıklaması artık Canva gerektirmiyor**: arama motorlarında görünen açıklama yalnızca Canva şablonundan bahsediyordu; artık Canva'ya gerek kalmadan galeriden hazır bir şablon da seçilebileceğini söylüyor.

## 3.93.0 — 2026-11-26

### Düzeltildi
- **Mobilde üç alanda küçük yazı**: dosya başına azami sayı, numara rengi ve dosya adı alanları 16 px'den küçük metin gösteriyordu; bu da iOS Safari'nin odaklanınca otomatik yakınlaştırmasına yol açıyordu. Artık yan alanlarla aynı boyuttalar.

### İyileştirildi
- **"Hakkında" artık Çekiliş Bileti Oluşturucu'yu kimin yaptığını söylüyor**: hizmet sorumlusu tanımlandığında (Şartlar ve Gizlilik ile aynı ayar), "Hakkında" sayfası artık onu kimin oluşturduğunu ve sürdürdüğünü, Windows uygulamasının önce geldiğini söylüyor.

## 3.92.0 — 2026-11-26

### Düzeltildi
- **Sitede 4. adımın («Hedef») metni**: eğitim ve ana sayfa «PDF'lerin kaydedileceği klasörü seçin» diyordu, bu yalnızca Windows uygulaması için doğru — sitede dosyalar tarayıcı tarafından otomatik olarak indirilir. Sitenin metni artık hiçbir klasörden söz etmiyor.

## 3.91.0 — 2026-11-26

### İyileştirildi
- **Şablon galerisi artık şablon yüklemeyle aynı görsel ağırlığa sahip**: ana sayfada, hazır bir tasarım seçmek (Canva'ya gerek kalmadan) artık PDF yüklemesinin altına gizlenmiş ikincil bir bağlantı değil — şimdi eşit ölçüde öne çıkan bir kutuda yer alıyor.
- **Sayfalar arasında daha fazla bağlantı**: çekiliş ve fiyat listesi kılavuzları artık bilet üretecine değil kendi aracına (`/sorteio`, `/precario`) bağlanıyor, ana sayfa da artık "Nasıl yapılır" kılavuz dizinine (`/como-fazer`) bağlanıyor.

## 3.90.0 — 2026-11-26

### Düzeltildi
- **Portekizce sayfa artık kendi kendine dil değiştirmiyor**: önekli olmayan bir adresi (`/`, `/tutorial`, …) tarayıcı Portekizce olduğunu bildirmeden ziyaret etmek — birçok arama motoru tarayıcısında ve bazı tarayıcılarda görülen durum — sitenin URL'yi ve tüm içeriği kendiliğinden İngilizceye çevirmesine yol açıyordu. Önek olmaması artık hep Portekizce anlamına geliyor, tasarlandığı gibi; önekli 21 dil eskisi gibi çalışıyor. `robots.txt` da artık `/api/linguas`, `/api/textos`, `/api/guia(s)` ve genel API belgelerini (`/api/v1/docs`) tamamen engellemiyor, böylece arama motorları siteyi doğru işleyip dizine ekleyebiliyor.

### İyileştirildi
- **Daha hızlı dil seçici**: seçicideki dillerin kendi adları (örneğin «Tiếng Việt» veya «Čeština») artık marka yazı tipi yerine sistem yazı tipini kullanıyor, böylece sayfanın bunları göstermek için ek karakter yüklemesi gerekmiyor — bu daha önce ana metni geciktiriyor ve bazen yerini kaydırıyordu.

## 3.89.0 — 2026-11-26

### İyileştirildi
- **Fiyat listesinde üç kontur görsel kütüphanesi daha: Tabler Icons, Lucide ve Material Symbols** (atıf gerektirmez): 100'den fazla ürün bu kütüphanelerden, ürünü gerçekten temsil etsin diye tek tek seçilmiş alternatifler kazandı (öncekilerin aksine bunları otomatik bulmanın bir yolu yok). Renkli görsellerin aksine bunlar anlık metin rengiyle boyanır — sitenin, Windows uygulamasının ya da PDF'de seçilen kağıdın rengiyle — böylece koyu bir temada ya da koyu bir kağıtta asla görünmez olmazlar.

## 3.88.0 — 2026-11-21

### İyileştirildi
- **Fiyat listesinde iki görsel kitaplığı daha: Twemoji ve OpenMoji**: Noto Emoji ve Fluent Emoji 3D'ye katılıyorlar, mevcut hiçbir görseli değiştirmeden — seçici artık görselleri kitaplığa göre gruplandırıyor, her birinin adıyla birlikte. Twemoji (CC BY 4.0) ve OpenMoji (CC BY-SA 4.0) yazarlara atıf gerektirir; bu atıf Gizlilik Politikası'nda ve bu görsellerden biri gerçekten kullanıldığında oluşturulan PDF ile teslim alma etiketlerinin alt bilgisinde görünür.

## 3.87.0 — 2026-11-21

### İyileştirildi
- **Fiyat listesinde seçilecek daha fazla görsel, Microsoft'un Fluent Emoji 3D'sinden (MIT lisansı, atıf gerektirmez)**: kataloğun 93 ürününün tümü, her zamanki Noto Emoji görsellerine ek olarak, o kod için varsa 3D tarzı bir alternatif kazandı — mevcut görsellerden hiçbiri değiştirilmedi.

## 3.86.0 — 2026-11-21

### İyileştirildi
- **Biletler arasında boşluk ve her biri arasında kesim işaretleri**: kesim işaretlerini açmak, önceden yalnızca kenar boşluğunu büyüten boşluğu artık biletler arasındaki boşluğa çeviriyor; işaretler de (önceden yalnızca sayfa kenarlarında) artık her bilet arasında da görünüyor.

## 3.85.0 — 2026-11-21

### Düzeltildi
- **Gerçek 404 sayfası**: hatalı bir bağlantı, 404 durumunun altında gizlenmiş oluşturucuyu gösteriyordu. Şimdi çevrilmiş gerçek bir "Sayfa bulunamadı" sayfası, geri dönüş bağlantısıyla görünüyor.
- **Yedek simge (favicon.ico)**: yalnızca o yolu kontrol eden eski araçlar için.

## 3.84.0 — 2026-11-21

### Yeni
- **Galeride ve fiyat listesinde «Doğum Günü» tasarımı**: pembe, turkuaz ve sarı renkte balonlar, flamalar ve konfetiler — mevcutlara katılan 25. tasarım, böylece doğum günü partisi biletlerde, fiyat listesinde ve jetonlarda kendi stiline kavuşuyor.

## 3.83.0 — 2026-11-21

### İyileştirildi
- **Fiyat listesi ürünü için daha fazla resim seçeneği**: kataloğun her ürünü artık en fazla 8 resme sahip olabilir (önceden 5) — 93 ürünün hepsi uygun yeni bir alternatif kazandı (su bir dalga, kahve bir mate, pasta konfeti…).

## 3.82.0 — 2026-11-20

### Düzeltildi
- **Sığandan az bilet ile sayfayı doldururken eşit olmayan kenar boşlukları**: sayfa başına maksimumdan daha az bilet istemek onları sol üste yapıştırıyor, tüm boşluk sağ altta kalıyordu — düz bir giyotin kesimi artık doğru ayırmıyordu. Şimdi her zaman ortalanıyorlar, dört kenarda da aynı boşlukla.

## 3.81.0 — 2026-11-20

### Yeni
- **Teslim etiketleri**: bir yerde ödeyip başka yerde mi teslim alınıyor? Fiyat listesi sayfasında her ürün; resmi, adı, fiyatı (isterseniz) ve teslim bölgesi (bar, mutfak…) olan bir etikete dönüşür; seçtiğiniz kopya sayısıyla, A4 sayfada 24 adet, kesim çizgileri ve bölge başına bir renkle. Bir kombo ürün başına bir etiket verir, her biri kendi bölümünün bölgesinde (site ve Windows uygulaması; rehber ve videolarla).

## 3.80.0 — 2026-11-20

### Yeni
- **Fiyat listesinde bölümler arası kombolar**: katalogdan 2 ile 4 ürünü, farklı bölümlerden olsalar bile (örneğin bir sandviç ve bir içecek), tek bir fiyatta birleştirin. Kombo, ürünlerin resimleri yan yana olacak şekilde yeni «Kombolar ve menüler» bölümünde görünür ve kendi adı olabilir (site ve Windows uygulaması).

## 3.79.0 — 2026-11-20

### Yeni
- **Fiyat listesinde renkler ve logo**: tasarımın ana, vurgu ve kâğıt renklerini değiştirebilir (fiyatlar her zaman okunsun diye kendini ayarlar) ve derneğinizin logosunu (PNG veya JPG) başlığa, sola ya da sağa, veya altbilgiye koyabilirsiniz (site ve Windows uygulaması). Renkler ve yer fiyat listesi dosyasında ve paylaşılan bağlantıda kalır; logo yalnızca önizlemeyi ve PDF'yi çizmek için kullanılır ve hiçbir zaman saklanmaz.

## 3.78.0 — 2026-11-20

### Yeni
- **Her ürün için en fazla 5 resim seçeneği**: fiyat listesinde katalogdaki bir ürünün resmine basın ve en fazla 5 resim arasından en çok beğendiğinizi seçin (su bir damla, bir musluk, buz ya da bir bardak olabilir…). Seçiminiz PDF'de görünür ve fiyat listesi dosyasında ile paylaşılan bağlantıda saklanır (site ve Windows uygulaması).

## 3.77.0 — 2026-11-20

### İyileştirildi
- **Daha derli toplu listeler ve fiyat listesi satırları**: sitedeki tüm açılır listeler artık diğer alanlar gibi görünüyor; oku temaya uyuyor (açık ve koyu). Fiyat listesinde bir ürünü çıkaran × ve fotoğraf düğmesi çok daha az yer kaplıyor, fiyatlar artık ikinci satıra kaymıyor ve telefonda ad üstte, alanlar altta duruyor.

## 3.76.0 — 2026-11-20

### Yeni
- **Fiyat listesinde kendi fotoğraflarınız**: her ürünün yanında «Fotoğraf»a basıp simgenin yerine kendi görselinizi (PNG veya JPG) koyabilirsiniz (fiyat listesi başına en fazla 20; site ve Windows uygulaması). Fotoğraf bilgisayarınızda küçültülür ve yalnızca önizlemeyi ve PDF'yi çizmek için kullanılır: sunucuda, fiyat listesi dosyasında veya paylaşılan bağlantıda saklanmaz.

## 3.75.0 — 2026-11-20

### Yeni
- **Fiyat listesini bağlantıyla paylaşma** (sitede, hizmetin veri tabanı olduğunda): fiyat listesi sayfasındaki «Bağlantıyla paylaş», herkesin açıp fiyat listenizi (metinler, ürünler, fiyatlar ve tasarım) görüp sürdürebileceği bir bağlantı oluşturur. Son erişimden 90 gün sonrasına kadar saklanır, paylaşan kişiyle ilgili hiçbir şey tutulmaz; Gizlilik politikası güncellendi.

## 3.74.0 — 2026-11-20

### Yeni
- **Fiyat listesinde iki boy**: her ürüne iki fiyat yazmak için «İki boy (ürün başına iki fiyat)» seçeneğini açın (site ve Windows uygulaması), örneğin küçük ve büyük ya da ürün ve menü. İki sütun hizalı çıkar, üstlerinde seçtiğiniz adlarla (varsayılan «Küçük» ve «Büyük») ve fiyat listesi dosyasına kaydedilir.

## 3.73.0 — 2026-11-20

### Yeni
- **Masa kartları**: fiyat listesinin biçiminde «Masa kartları (A4 sayfada 4)» seçin (site ve Windows uygulaması); fiyat listesi, bir A4 sayfada dört adet, kesik çizgili kesim kılavuzlarıyla A6 kartlar olarak çıkar; masalar için yazdırıp kesmeye hazırdır (en fazla 12 ürün).

## 3.72.0 — 2026-11-20

### Yeni
- **«Kara tahta» fiyat listesi**: «Etkinlik ve tema» listesinde (ve Windows uygulamasında) yeni bir tasarım: koyu yeşil okul tahtası zemini, ahşap çerçeve ve tebeşir yazısı (beyaz ve sarı); tezgâh, teras ya da sınıf için ideal.

## 3.71.0 — 2026-11-20

### Yeni
- **Numaralı jeton kuponları** (fiyat listesinde, uydurma para birimiyle; ve Windows uygulamasında «Extras → Fiyat listesi… → Numaralı kuponlar…»): her kuponun kaç jeton değerinde olduğunu, başlığı ve bir notu seçin, kuponu fiyat listesinin tasarımıyla görün ve oluşturun. Çekiliş oluşturucuda devam eder; kuponları serilerle, doğrulama QR kodlarıyla ve yazdırmaya hazır sayfalarla numaralandırır.

## 3.70.0 — 2026-11-20

### Yeni
- **Etkinlikler için fiyat listesi oluşturucu** (`/precario` ve Windows uygulamasında «Extras → Fiyat listesi…»): etkinliği seçin (yılın bu dönemine uygun olan önerilir) ve resimli katalogdan ürünleri seçin, fiyatları ülkenizin para biriminde ya da uydurma bir birimde (jeton…) yazın, yazdırmaya hazır PDF'yi (veya resmi) indirin; A5, A4 ya da A3 ve galerinin 24 tasarımıyla. Yeni bir rehber de var: «Bir etkinlik için fiyat listesi nasıl yapılır».

## 3.69.0 — 2026-11-19

### Yeni
- **Brezilya Portekizcesi** (`/pt-br`): site, rehberler ve hukuki sayfalar artık Brezilya Portekizcesiyle de var; kendi sözcük dağarcığı, Brezilya LGPD'sine uyarlanmış gizlilik politikası ve tarayıcı pt-BR ise otomatik dil seçimi ile. Portekiz Portekizcesi aynı kalır, adreste önek yoktur.

## 3.68.0 — 2026-11-19

### Yeni
- **Konuya göre üç yeni rehber** (hedef kitleye göre değil): biletler nasıl numaralandırılır, doğrulanabilir çekiliş nasıl yapılır («Çekiliş» sayfasına bağlanır) ve kaç bilet hangi fiyata. «Tüm rehberler» içinde (`/como-fazer`), 22 dilde.

## 3.67.0 — 2026-11-19

### Yeni
- **«Nasıl yapılır» rehberleri dizini** (`/como-fazer`): tüm rehberleri kısa birer özetle listeleyen bir sayfa; her rehber diğerlerine bağlantılarla biter. «Yardım» menüsünde de («Tüm rehberler»).
- Rehberler ve dizin, Google'a bulundukları yolu (Ana sayfa › Nasıl yapılır › rehber) bildirir; böylece arama sonuçlarında görünebilir.

## 3.66.0 — 2026-11-19

### Yeni
- **Yorum bırakma daveti:** biletleri indirdikten sonra (cihaz başına bir kez) isterseniz anonim bir yorum bırakmaya davet eden sade bir bildirim çıkar. “Şimdi değil” ile kapatabilirsiniz.

## 3.65.0 — 2026-11-19

### İyileştirildi
- **Daha hafif ve daha güvenli bir site:** yalnızca çekiliş bileti üretiyorsanız %24 daha az kod indirirsiniz (yönetim paneli, şablon düzenleyici ve çekiliş sayfası yalnızca açtığınızda yüklenir). Site artık güvenlik başlıkları da gönderiyor ve bağlantı denetleyicilerine ve paylaşım önizlemelerine yanıt veriyor.

## 3.64.0 — 2026-11-19

### Yeni
- **Yönetim paneli verilerinin haftalık yedeği:** her pazartesi hizmet, veritabanıyla aynı sağlayıcının depolamasına geçmişin, hedeflerin, işlem günlüğünün, yorumların ve SEO metinlerinin bir kopyasını kaydeder (son 8 hafta); geri yüklemek için bir betik vardır.

## 3.63.0 — 2026-11-19

### Yeni
- **İstatistiklerde sitenin gerçek performansı:** yönetim paneli, ziyaretçilerin tarayıcılarında (mobil ve bilgisayar) ölçülen sayfanın görünme süresini, içeriğin ne kadar kaydığını ve bir tıklamaya yanıt süresini günlük gösterir. Ziyaret başına yalnızca üç anonim sayı; Gizlilik politikası güncellendi.

## 3.62.0 — 2026-11-19

### Yeni
- **İstatistiklerde ziyaret kaynağı:** yönetim paneli artık ziyaretlerin nereden geldiğini genel kategorilerle (arama, sosyal ağlar, e-posta, diğer siteler veya doğrudan) ve kampanyaya (utm_source) göre gösterir; böylece bir tanıtım ölçülebilir. Kaynak sayfanın adresi ve IP asla saklanmaz; Gizlilik politikası güncellendi.

## 3.61.0 — 2026-11-19

### Yeni
- **Yönetim panelinde işlem günlüğü:** panelde kimin neyi ne zaman yaptığı 400 gün saklanır (girişler, silinen veya gizlenen yorumlar, API anahtarları, SEO metinleri, hedefler); ziyaretçi verisi veya parola içermez.

## 3.60.0 — 2026-11-19

### Yeni
- **Yönetim panelinde günlük hedefler:** sorumlu gün başına bir hedef belirler (oturumlar, üretimler, üretilen numaralar, indirmeler…) ve son günün hedefi tutturup tutturmadığını, 7 günlük ortalamayı ve kaç günde tutturulduğunu görür; günlük e-posta raporu aynı bölümü içerir.

## 3.59.0 — 2026-11-19

### Yeni
- **Yönetim panelinde yorum durumları:** sorumlu her yorumu okundu, favori veya gizli olarak işaretleyebilir (gizli yorum herkese açık sayfadan kalkar ama kaybolmaz), duruma göre süzebilir ve kaç tanesinin okunmadığını görebilir.

## 3.58.0 — 2026-11-19

### Yeni
- **Yönetim panelinde ücretsiz barındırma kotaları:** hizmetin Render'ın aylık 750 saatinden kaçını kullandığı (ay sonuna kadar projeksiyonla) ve veritabanının Neon'un ücretsiz planında ne kadar yer kapladığı görülür; kotalar bitmeden önce günlük e-posta raporunda uyarı gelir.

## 3.57.0 — 2026-11-19

### Yeni
- **Yönetim paneli grafiklerinde sürüm işaretleri:** her günlük grafik, uygulamanın yeni bir sürümünün geldiği günü işaretler (günlük rapor da hangisi olduğunu söyler); böylece hata veya yanıt süresindeki artış, buna yol açan güncellemeyle ilişkilendirilebilir.

## 3.56.0 — 2026-11-19

### Yeni
- **Site sorumlusu için haftalık ve aylık e-posta özeti:** pazartesi günleri haftanın, ayın 1'inde ayın özeti gelir; toplamlar önceki dönemle karşılaştırılır ve her günün küçük bir grafiği bulunur. Kalıcı geçmişten okurlar. Yalnızca sayımlar.

## 3.55.0 — 2026-11-19

### Yeni
- **Site sorumlusu için anlık e-posta uyarıları:** sunucu hataları dizisi, motor yeniden başlatmaları, sınıra yakın bellek veya yanıt vermeyen veritabanı olursa uyarı hemen gelir (günlük raporu beklemeden ve 6 saat tekrar etmeden). Yalnızca sayımlar.

## 3.54.0 — 2026-11-19

### Yeni
- **Yönetim panelinde kalıcı geçmiş:** gece yarısından sonra her günün özeti kaydedilir; böylece günlük gelişim artık aylarca ve 2 yıla kadar gösterilir (önceden yalnızca 90 gün). Panelin geri kalanı gibi yalnızca sayımlar.

## 3.53.0 — 2026-11-19

### Yeni
- **Site sorumlusu için günlük e-posta raporu:** her gün gece yarısından hemen sonra, yeni biten günde kaydedilen her şeyi (kullanım, kitle, hatalar ve sunucu kaynakları) önceki 7 günün ortalamasıyla karşılaştıran bir e-posta gelir; böylece paneli açmadan uygulama izlenebilir. Yalnızca sayımlar: ziyaretçi verileri asla.

## 3.52.0 — 2026-11-19

### İyileştirildi
- **IP adresi olmayan yorumlar:** IP yerine yalnızca yorumun gönderildiği ülke saklanır (yalnızca site sorumlusu görür). IP adresi artık saklanmıyor: önceki yorumlardakiler silindi ve Gizlilik politikası güncellendi.

## 3.51.0 — 2026-11-19

### Yeni
- **Yorumlar:** herkesin diğer kişilerin oluşturucu hakkında ne düşündüğünü gördüğü bir «Yorumlar» sayfası ve kendi yorumunuzu bırakacağınız bir sayfa: anonim kalabilir veya ad gösterebilirsiniz (adsız «Ziyaretçi no. …» görünür). IP adresi yalnızca site sorumlusu için, kötüye kullanımı önlemek amacıyla saklanır, asla gösterilmez ve 90 gün sonra silinir.
- **Sorun bildir:** bir hatayı anlattığınız yeni sayfa; «Aç»a basınca hesap gerekmeden doğrudan projenin GitHub sayfasında oluşturulur (IP adresiniz gönderilmez, tarayıcının teknik bilgileri yalnızca eklerseniz gönderilir).
- İki sayfa ve «Yorumlar» ile «Sorun bildir» düğmeleri üst bilgide, menüde ve alt bilgide göz önündedir; Gizlilik politikası (22 dil) nelerin saklandığını açıklar.

## 3.50.0 — 2026-11-18

### İyileştirildi
- **Ekrana uyum sağlayan üst bilgi:** tüm seçenekler sağa yaslı, tek satırda ve boşluksuz durur; ekran küçüldükçe tek tek bir «hamburger» menüsüne geçer (önce açık/koyu mod ve görünüm, en son bağış). Telefonlarda yalnızca uygulamanın adı ve menü düğmesi kalır; menü sayfaları, yardımı, paylaşmayı ve ayarları açar.

## 3.49.0 — 2026-11-18

### Yeni
- **Gün gün gelişimi gösteren panel:** yeni «Günlük gelişim» görünümü, en fazla 90 gün boyunca sunucunun veritabanında sakladığı her şeyi (oturumlar, oluşturmalar, oluşturulan numaralar, diller, ülkeler, görünümler, galeri, düzenleyici, API, istekler, yanıt süreleri, CPU ve bellek…) her göstergenin eğilimiyle ve hepsinin CSV olarak indirilmesiyle gösterir. Bu, sahibin panelinin bir özelliğidir: ziyaretçiler bir fark görmez.

## 3.48.0 — 2026-11-18

### İyileştirildi
- **Üst bilgide «Yardım» menüsü:** öğretici, video ve «Nasıl yapılır» rehberleri artık tek bir sekmede, «Yardım». Üst bilgi kısaldı ve uygulamanın adı her dilde ve her ekran boyutunda her zaman tam ve tek satırda görünür.

## 3.47.0 — 2026-11-15

### İyileştirildi
- **Şablon galerisi:** tasarım listesi bazı temalarda artık kesilmiyor ya da yanlış yerde durmuyor; her ödülün kendi numarası var; her metin kutusu karakter sınırını gösteriyor (örneğin 12/50); ve «Bu şablonu kullan» düğmesi artık son kutuya yapışık durmuyor.
- **Çekiliş tarihi kendi takviminde:** tarayıcının alanı yerine (sitenin dilinden farklı bir dilde «gg.aa.yyyy» ve bir seçici gösteriyordu) 22 dilde bir takvim var; aylar ve haftanın günleri seçilen dilde, tarih o dilin yazdığı gibi yazılıyor, haftanın ilk günü doğru ve «Bugün» ile «Temizle» düğmeleri var. Klavyeyle çalışır (oklar, Page Up/Down, Home/End, Enter ve Esc).
- **Daha kapsamlı «Hakkında»:** metin 22 dilde yeniden yazıldı ve oluşturucunun kimler için olduğunu, ne yaptığını, baskıdan sonra ne yapılacağını, gizliliği nasıl koruduğunu ve nerede kullanılabileceğini anlatıyor.

## 3.46.0 — 2026-11-15

### İyileştirildi
- **Bağış düğmesi daha görünür:** hizmetin bir bağış bağlantısı varsa düğme artık üst bilgide («Paylaş» yanında) ve dosyalar oluşturulduktan sonra kısa bir davetle görünür. Alt bilgide de duruyor.

## 3.45.0 — 2026-11-14

### İyileştirildi
- **Şablon galerisi tek satırda:** 24 tasarım artık uzun bir düğme listesi yerine, her seçeneğin şablonun küçük bir resmini gösterdiği tek satırlık bir kutudan seçilir. Fare, dokunma ve klavyeyle (oklar, Home/End, bir harf, Enter ve Esc) çalışır.

## 3.44.0 — 2026-11-14

### İyileştirildi
- **Gizlilik:** kullanım sayımlarına artık ziyaretin ülkesi de dahil (yalnızca kod, barındırma ağı tarafından çıkarılır; IP adresi hâlâ saklanmaz). Gizlilik politikası bunu 22 dilde açıklar.

## 3.43.1 — 2026-11-14

### İyileştirildi
- **Daha sade alt bilgi:** «Nasıl yapılır» rehberleri artık yalnızca üst bilgideki grupta görünür; sayfanın altında tekrarlanmaz.

## 3.43.0 — 2026-11-14

### İyileştirildi
- **Takvimde çekiliş tarihi:** şablon galerisinde tarihi takvimden seçer, sonra biletteki görünümünü seçersiniz (31.12.2026, 31 Ara 2026, 31 Aralık 2026 veya hafta günüyle), sitenin dilinde yazılır. Elle de yazabilirsiniz, artık 60 karaktere kadar.
- **Daha geniş metinler:** metin sayfaları (rehberler, öğretici, şartlar…) artık sayfanın tüm genişliğini kullanır; daha az satır ve paragraf olur.

## 3.42.0 — 2026-11-14

### İyileştirildi
- **Üst bilgi:** öğreticinin yanındaki yeni «Nasıl yapılır» grubu rehberleri (okullar, dernekler, kulüpler, itfaiyeciler, mahalle şenlikleri ve cemaatler) bir araya getirir. «Paylaş» düğmesi alt bilgiden üst bilgiye taşındı, öne çıkarıldı; listesinde WhatsApp, Telegram, Facebook, e-posta ve «Bağlantıyı kopyala» simgeleri görünür.

## 3.41.0 — 2026-11-14

### İyileştirildi
- **Otomatik önizleme:** şablonu, rakamları, logoyu veya son sayfayı etkileyen herhangi bir alanı (numaralar, rakamlar, sayfa, seriler, renkler, QR…) değiştirdiğinizde gerçek numaralı önizleme «Önizle»ye basmadan kendiliğinden yenilenir. Bir sorun olursa nedeni, açılır pencere olmadan görüntüleyicinin yanında görünür.

## 3.40.0 — 2026-11-14

### Yeni
- **Galeride 3 ile 10 arası ödül:** galerideki 24 tasarımın hepsinde biletin kaç ödülü olacağını seçersiniz (3 ile 10; önceden en çok 3). 6'dan sonrası iki sütuna geçer. Windows uygulamasında da.

## 3.39.0 — 2026-11-13

### Yeni
- **Windows uygulaması 2.7:** galeri ve şablon düzenleyici artık genişletilmiş Latin, Vietnamca, Yunanca, Kiril, Çince, Japonca ve Korece kabul ediyor; site 3.37'den beri böyle (Hintçe, Arapça ve İbranice henüz yok). Changelog sayfasından indirilir.

## 3.38.0 — 2026-11-13

### Yeni
- **«Paylaş» düğmesi:** altbilgide ve dosyalar oluşturulduktan sonra teslim kartında. Kısa bir liste açar (telefonun veya bilgisayarın paylaşım menüsü, WhatsApp, Telegram, Facebook, e-posta ve «Bağlantıyı kopyala»); böylece diğer dernekler, okullar ve şenlik komiteleri oluşturucuyu öğrenir. Bağlantılar yalnızca sitenin kullandığınız dildeki adresini taşır: izleme yok, hiçbir şey saklanmaz. Eğitimde bir konusu ve videosu var.

## 3.37.0 — 2026-11-13

### Yeni
- **Galeride ve şablon düzenleyicide daha fazla harf:** metinlerde artık genişletilmiş Latin (Lehçe, Çekçe, Rumence, Türkçe…), **Vietnamca, Yunanca, Kiril (Rusça, Ukraynaca)**, **Çince, Japonca ve Korece** kullanılabilir. Hintçe, Arapça ve İbranice henüz yok (PDF üreticisinde olmayan bir yazı teknolojisi gerektiriyorlar) ve bozuk bir görüntü yerine uyarı gösterirler. PDF'lerde yalnızca yazılan metin değişir; zaten aynı çıkan aynı kalır.

## 3.36.0 — 2026-11-13

### Yeni
- **Cemaatler için «Nasıl yapılır» rehberi:** «Cemaatler için» (altbilgide bağlantı), cemaat çekilişinin adım adım nasıl yapılacağını anlatır: şenlikler, bazarlar, onarımlar, yılbaşı paketleri ve eğitim. 22 dilin hepsinde var ve çekilişin izin gerektirip gerektirmediğini belediyeye sormayı hatırlatır.

## 3.35.0 — 2026-11-13

### Yeni
- **Windows uygulaması 2.6:** «Extras» menüsüne «Talebi kaydet…» ve «Talebi aç…» geldi (numaraları, adı, serileri, renkleri ve kesim işaretlerini içeren, şablon ve yol içermeyen bir .rifas dosyası), şablon düzenleyici resim (PNG veya JPG) ekleyebiliyor ve «Görünüm → Görsel» 2 temadan sitenin 14 temasına çıkıyor (yalnızca renkler). 2.4'ten beri gelenleri de getiriyor: düzenleyici, galerinin 24 tasarımı ve 22 dil.

## 3.34.0 — 2026-11-13

### Yeni
- **Üç yeni «Nasıl yapılır» rehberi:** «Kulüpler için», «İtfaiye için» ve «Mahalle şenlikleri için» (altbilgide bağlantılar), her durumda çekilişin adım adım nasıl yapılacağını anlatır. 22 dilin hepsinde var ve çekilişin izin gerektirip gerektirmediğini belediyeye sormayı hatırlatır.

## 3.33.0 — 2026-11-13

### Yeni
- **Toplu işler için herkese açık API** (`/api/v1`, Swagger `/api/v1/docs` adresinde): diğer programların tek bir şablondan birden fazla bilet işi oluşturmasını sağlar; anahtar, günlük kotalar ve sınırlar vardır. Siteyi kullananlar her zaman önce gelir.
- **Dört yeni dil:** Katalanca, Ukraynaca, Endonezce ve Vietnamca. Site ve Windows uygulaması artık 22 dilde, eğitim, koşullar, gizlilik, nasıl yapılır kılavuzları ve ekran görüntüleriyle.
- **Arama motorları için diller başına düzenlenebilir metinler:** sahibi, yönetim panelinde her dilin başlıklarını, açıklamalarını ve kılavuzlarını düzenler; veritabanında saklanır ve yeni dağıtım gerekmez.

## 3.32.0 — 2026-11-13

### Yeni
- **Galeride 20 yeni şablon (toplam 24):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Hepsi bu proje için sıfırdan çizildi, koçanlı, sitede ve Windows uygulamasında (burada galeri açılır listeye dönüşür).

## 3.31.0 — 2026-11-13

### Yeni
- **Şablon düzenleyici v2:** geri al ve yinele (Ctrl+Z, Ctrl+Y), çoğalt (Ctrl+D), çizim sırasını değiştir, logo ekle (PNG veya JPG) ve **tasarımı bağlantıyla paylaş**: son erişimden sonra 90 gün saklanır, görseller olmadan ve paylaşan kişiyle ilgili veri olmadan (yalnızca hizmetin veritabanı varsa görünür). Gizlilik Politikası bunu belirtir.
- **Windows uygulaması 2.5:** şablon düzenleyiciyi kazanır (Ekstralar menüsü) ve Python 3.15'e geçer.

### İyileştirildi
- Changelog'da Windows uygulamasını indirmek için bir bağlantı var.

## 3.30.0 — 2026-11-12

### Yeni
- **„Nasıl yapılır” sayfaları:** iki yazılı rehber, „Okullar için” ve „Dernekler için” (alt bilgideki bağlantılar), bir çekilişin adım adım anlatımıyla: bileti tasarlama, sınıf veya satıcı başına bir seri, kesim işaretleriyle yazdırma, satışları izleme ve doğrulanabilir çekiliş. 18 dilin hepsinde var ve çekilişin izin gerektirip gerektirmediğini belediyeden öğrenmenizi hatırlatır.

## 3.29.0 — 2026-11-12

### İyileştirildi
- **Yanlarda reklamlar:** reklamlar açıkken (şimdilik kapalı), geniş ekranlarda içeriğin iki yanında, her yanda bir tane, sabit olarak ve sayfayı kaydırmadan görünür; diğer ekranlarda sayfanın sonunda tek bir blok bulunur. Düzenleyicide, oluşturulan dosyalarda ve Windows uygulamasında yine hiç görünmez.

## 3.28.0 — 2026-11-12

### Yeni
- **Google reklamları (hazır, kapalı):** site; ana sayfanın, öğreticinin, “Hakkında”nın, çekilişin ve değişiklik günlüğünün sonunda bir Google reklam bloğu (AdSense) gösterebilir. Reklamlar düzenleyicide, oluşturulan dosyalarda, bilet doğrulamada, panelde veya Windows uygulamasında asla görünmez; Avrupa Ekonomik Alanı ve Birleşik Krallık'ta ise yalnızca Google'ın onay mesajında seçim yaptıktan sonra görünür. Gizlilik Politikası, reklamlar açıkken bunu 18 dilde de belirtir; şimdilik hizmet sahibi yapılandırana kadar kapalıdır.

## 3.27.0 — 2026-11-12

### Yeni
- **Şablon düzenleyici:** Canva şablonu yerine bileti sitede tasarlayın (1. adımdan bağlantılı “Şablon düzenleyici” sayfası): metin, dikdörtgen, çizgi ve 0001 numarasını ekleyin (bir kez, koçanlıysa iki kez), her öğeyi fare veya ok tuşlarıyla yerine sürükleyin, renkleri, boyutları ve arka planı değiştirin ve “Bu şablonu kullan”a basın. Ekran PDF ile aynı Vera yazı tipini kullanır; gördüğünüz neyse çıktı odur; taslak yalnızca tarayıcıda kalır. Metinler 0123 gibi diziler içeremez; program bunları bilet numarası sanırdı (ekran ve sunucu uyarır).

## 3.26.0 — 2026-11-12

### Yeni
- **Beş yeni tema:** Cadılar Bayramı, Plaj, Eski gazete, Yeşil terminal ve Sirk afişi; her biri açık ve koyu modda. Sitede artık 14 tema var; yerleşim hepsinde aynıdır (yalnızca renkler ve görünüm değişir).

## 3.25.0 — 2026-11-08

### Yeni
- **Arama motorları için dil başına bir adres:** her dilin kendi adresi (/en, /ja/tutorial…) ve o dilde başlık, açıklama ve metni var; site Google'a hangi sürümlerin eşdeğer olduğunu bildirir (hreflang). Portekizce / adresinde kalır. Seçilen dil artık adres çubuğunda görünür.

## 3.24.1 — 2026-11-08

### İyileştirildi
- **Onay kutuları hizalandı:** «Seri başına bir renk» ve diğer kutular artık kartın öbür ucunda değil, metinlerinin yanında.

## 3.24.0 — 2026-11-08

### İyileştirildi
- **Siteden ekran görüntüleriyle eğitim:** eğitimin temel konuları artık Windows uygulaması yerine sitenin kendisini, 18 dilin hepsinde gösteriyor.

## 3.23.0 — 2026-11-08

### Yeni
- **Her özellik için eğitim ve video:** eğitimde her özellik için bir konu var (seriler, liste ve kontrol çizelgesi, kesim işaretleri, galeri, kendi markanız, QR, çekiliş, kaydetme ve paylaşma, uygulama olarak yükleme, temalar); her birinin arayüzün kendisinde kaydedilmiş kısa bir videosu var, Portekizce ve İngilizce.
- **Changelog, Koşullar, Gizlilik ve İletişim 18 dilde:** metin seçilen dilde görünür. Changelog'da her sürümün çevrilmiş bir özeti var (tamamı Portekizce); hukuki metinler anadili konuşanlarca denetlenmemiş çevirilerdir ve fark olursa Portekizce sürüm geçerlidir.
- **Windows uygulaması 2.4:** sitenin 3.10'dan beri kazandıklarıyla — seriler, önekler ve seri başına renk, atlanan numaralar, numara rengi, logo, kesim işaretleri, şablon galerisi, doğrulanabilir çekiliş ve listenin (CSV) ve kontrol çizelgesinin dışa aktarılması içeren «Ekstralar» menüsü; ayrıca Aralık'ta otomatik Noel görünümü. Doğrulama QR'ı ve uygulama olarak yükleme yalnızca sitede kalır.

## 3.22.0 — 2026-11-08

### İyileştirildi
- **9 temanın kontrastı gerçekten ölçüldü:** bir tarayıcı testi metni gerçek arka plan piksellerine karşı, açık ve koyu modda ölçer (WCAG AA); geçmeyenler düzeltildi.
- Adımların büyük süs numaraları artık ekran okuyucularca okunmuyor.

## 3.21.0 — 2026-11-08

### Yeni
- **Doğrulanabilir çekiliş** («Çekiliş» sayfası): herkesin tekrarlayıp aynı sonucu bulabileceği şekilde, herkese açık bir tohumla, bir aralıktan (atlanacak numaralarla) numara çeker. Hepsi tarayıcıda olur ve «Bağlantıyı kopyala» aynı çekilişi paylaşır.
- Yöntem adım adım belgelenmiştir; site ile aynı numaraları veren bir referans uygulaması vardır.

## 3.20.0 — 2026-11-08

### Yeni
- **Her bilette QR:** her biletin bir köşesinde doğrulama QR kodu (tek biletli şablonlar), köşe ve boyut seçimiyle. Okutunca, bu hizmetin kodu o bilet için verdiğini doğrulayan bir sayfa açılır. Yalnızca sunucuda bulunan bir anahtarla imzalanır; veritabanı yoktur. Ödemeyi ya da kazanmayı kanıtlamaz.
- Yalnızca hizmet sahibi anahtarı ayarlayınca görünür. QR'lı isteklerde üst sınır 10.000 numaradır.

## 3.19.0 — 2026-11-08

### Yeni
- **Kendi markanız:** numaraların rengi (her şablon; seri rengi önceliklidir) ve derneğin **logosu** her biletin üzerinde (2 MB'a kadar PNG veya JPG, tek biletli şablonlar), köşe ve boyutla (%10–40). PNG saydamlığını korur.
- Logo yalnızca oturumda kalır (oturumla ve «Hepsini temizle» ile silinir) ve önizlemede görünür.

## 3.18.0 — 2026-11-08

### Yeni
- **Şablon galerisi:** dört tasarımdan birini seçin (Bosque, Quermesse, Natal ve Gala), başlığı, kuruluşu, en çok üç ödülü ve tarihi yazın, önizlemeye bakın ve «Bu şablonu kullan»a basın: şablon ve rakamlar hazırdır. Her tasarım koçanlı bir bilettir.
- Tasarımlar bu projeye özgüdür, özgür Vera yazı tipiyle. Yazı tipinde yalnızca Latin alfabesi vardır: başka harflerde uyarı çıkar.

## 3.17.0 — 2026-11-08

### Yeni
- **Kesim işaretleri:** sayfa panelindeki bir kutu (tek biletli şablonlar), her kesim çizgisini uzatan kısa çizgileri kenar boşluklarına çizer. En az 3 mm kenar boşluğu ister.
- **Koçan** (her biletteki numaranın iki kez yazılması) zaten çalışıyordu: artık test edildi ve belgelendi.
- **Taşma payı** zaten dikkate alınıyor: Canva PDF'sinin TrimBox'ı sayfadan küçükse bilet yalnızca içinde kalan kısımdır.

## 3.16.0 — 2026-11-08

### Yeni
- **Bilet listesini dışa aktarma (CSV):** Excel veya Calc için bir dosya, satır başına bir bilet (seri, numara ve boş Ad, İletişim, Ödendi sütunları); önekleri, serileri ve atlanan numaraları gözetir.
- **Satış kontrol çizelgesi (PDF):** yazdırılıp elle doldurulacak bir A4 tablo (sayfada 36 bilet, «ödendi» kutusuyla). PDF'in harflerini yazamadığı dillerde başlıklar İngilizce çıkar.
- Sunucuda hiçbir şey saklanmaz: liste yalnızca formdan çıkar.

## 3.15.0 — 2026-11-08

### Yeni
- **Seriler ve önekler:** rakamların önüne metin (A- ile A-0001). Virgülle ayrılmış birden çok seride her biri aralığı yineler ve kendi PDF'lerini alır. Önek harf, boşluk, nokta, tire ve eğik çizgi kabul eder (en çok 6 karakter, rakam yok).
- **Numara atlama:** 13, 100-110 bu numaraları diziden çıkarır (özet, dosyalar ve doğrulama yalnızca basılanı sayar).
- **Her seri için bir renk.**
- Bunların hepsi «Bağlantıyı kopyala»ya ve önizlemeye de girer.

## 3.14.0 — 2026-11-08

### Yeni
- **Uygulama olarak yükleme (PWA):** siteyi telefona veya bilgisayara yükleyin; uygulama kabuğu çevrimdışıyken de açılır (üretim hâlâ sunucuyu ister). Basit bir service worker yalnızca sayfayı, uygulama dosyalarını ve arayüz metinlerini saklar; dosyalarınıza ve üretim isteklerine asla dokunmaz.

## 3.13.0 — 2026-11-08

### Yeni
- **Rakam dosyasını hatırlama:** gelecek yıl dönen onu yinelemez. Yalnızca tarayıcınızda kalır (asla sunucuda) ve yeni şablonla yeniden kullanılır; başkasını seçmek onu değiştirir, «Hepsini temizle» siler.
- **Bağlantıyı kopyala:** form değerlerini (başlangıç, bitiş, mod, dosya başına en çok, kâğıt, kenar boşluğu ve ad) içeren bir bağlantıyı kopyalayan düğme. Açan aynı değerleri görür; dosyalar asla bağlantıya girmez.

## 3.12.0 — 2026-11-08

### Yeni
- Alt bilgide bağlantılı **Kullanım koşulları**, **Gizlilik politikası** ve **İletişim** sayfaları. Hizmet ücret almadan önce hukuki destekle gözden geçirilmesi gereken geçici sürümlerdir.
- Alt bilgide **bağış düğmesi**: yalnızca sahibi bağlantıyı ayarlayınca görünür. İletişim e-postası ve sorumlunun adı da koddan değil, sunucu yapılandırmasından gelir.

## 3.11.0 — 2026-11-08

### Yeni
- Yönetim panelinde **kullanım hunisi**: her aşamada kaç olay var (oturum, şablon, rakamlar, önizleme, üretim, indirme) ve önceki aşamanın ne kadarı sonrakine ulaştı. İnsanların nerede bıraktığını gösterir. Kişileri değil, olayları sayar.

## 3.10.0 — 2026-11-08

### Yeni
- Bu sayfa: değişen her şeyin sürüm sürüm yer aldığı **Changelog**.
- **Aralık** ayında otomatik görsel tema **Noel**'dir (hiç tema seçmemiş olanlar için). Başka tema seçmek yine hatırlanır.

### İyileştirildi
- Sunucuda bir bağımlılık daha az (`python-multipart` artık kullanılmıyordu: dosyalar ham gövde olarak gelir).

## 3.9.0 — 2026-11-08

### Yeni
- **Büyük ekranlar** (4K, ultra geniş) ve **yeni telefonlar** için düzen: kompakt başlık ve 44 px düğmeler.
- Tarayıcı sayfa içinde PDF gösteremediğinde önizleme bir görüntü gösterir (Android'de Chrome).
- Yönetim paneli kişisel hiçbir şey saklamadan **ekran türünü** (sınıf, boyut, aile) kaydeder.
- Hizmet uyumasın diye kendini her 10 dakikada bir çağırır.

## 3.8.0 — 2026-11-08

### Yeni
- **Yönetim paneli** (yalnızca sahibi için, parolalı): sistem ve kullanıma ilişkin grafikler ve açıklamalar; yalnızca toplamlar, asla kişisel veri.

## 3.7.0 — 2026-11-08

### Yeni
- **SEO**: sayfa başına başlık, açıklama ve metin, `robots.txt`, `sitemap.xml` ve var olmayan sayfalar için gerçek 404.

## 3.6.0 — 2026-11-08

### İyileştirildi
- Site **tek bir JavaScript dosyası** sunar, karartılmış ve önceden sıkıştırılmış: iletilen miktar eskisinden çok daha küçük.

## 3.5.0 — 2026-11-08

### Yeni
- **Matrix Gamer** görsel teması: yağan yeşil karakterler ve neon parıltı.

## 3.4.0 — 2026-11-08

### İyileştirildi
- Stiller **Sass**'a geçti ve **tek bir CSS** olarak çıkıyor. Sayfa yapısı her temada aynıdır: tema yalnızca renkleri ve biçimlendirmeyi değiştirir.

## 3.3.0 — 2026-11-07

### Yeni
- **Görsel temalar**: Premiado (yeni varsayılan görünüm) ve yedi tane daha (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala ve Natal), her biri açık ve koyu.
- Yeni uygulama simgesi.
