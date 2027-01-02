ARTIGOS = {
    "passos": {
        "titulo": "Numaralı çekiliş biletlerini 4 adımda hazırlayın",
        "resumo": "Jeneratörün tam rehberi: şablonu yükleyin, numaraları seçin, PDF oluşturun, satışları takip edin ve kazananı belirleyin. Hesap açmanıza gerek yok.",
        "seccoes": [
            {"titulo": "Başlamadan önce", "paragrafos": [
                "Bir çekiliş üç işten oluşur: biletleri hazırlamak, her numarayı kimin aldığını bilmek ve kazananı tartışma çıkmadan çekmek. Bu yazı bu sırayı izler ve kopyalayabileceğiniz bir örnek kullanır: yaz festivali için 1000 bilet isteyen bir dernek.",
                "Tarayıcılı bir bilgisayara ya da telefona ihtiyacınız var. Hesap gerekmez. Birçok yerde çekiliş için izin ya da kayıt gerekir ve kurallar ülkeden ülkeye değişir. İlk bileti satmadan önce yerel makamlara danışın.",
                "Kendi tasarımınızı kullanacaksanız iki dosya hazırlayın: PDF biçiminde bilet şablonu ve 0’dan 9’a kadar rakamları aynı yazı tipiyle içeren ikinci bir dosya. Hiç tasarımınız yoksa sitede {desenhos} hazır tasarım var.",
            ]},
            {"titulo": "Adım 1: bilet şablonu", "paragrafos": [
                "{criar:Biletlerimi oluştur} sayfasını açın. Canva’da ya da başka bir programda, biletin koçanına ve ana kısmına örnek numara 0001 yazın ve PDF olarak indirin. Numara resim değil, metin olmalıdır. Yalnızca ilk sayfa kullanılır.",
                "Tek bir bilet ya da 0001, 0002, 0003 gibi numaralar yazılmış hazır bir sayfa yükleyebilirsiniz. Tek bilet varsa jeneratör sayfayı sığabildiği kadar kopyayla doldurur ve {t:lay_papel}, {t:lay_margem} ve {t:lay_por_folha} alanlarını gösterir. 24’ten fazla sığarsa biletlerin küçük olacağını ve kesmenin zorlaşacağını uyarır.",
                "Tasarımınız yoksa aynı adımda iki seçenek var: {modelos:hazır şablonlar} galerisi ya da {editor}. İkisi de rakamları sizin yerinize hazırlar, bu yüzden 2. adım atlanır.",
            ]},
            {"titulo": "Adım 2: numaraların yazı tipi", "paragrafos": [
                "Jeneratör numaraları tasarımınızdaki yazı tipiyle yazar, bu yüzden on rakamın hepsini görmesi gerekir. En iyisi, aynı yazı tipi ve kalınlıkta 0123456789 metnini içeren bir PDF’dir; her boyutta keskin kalır. PNG ya da JPG de kabul edilir: rakamlar tek satırda ve aralarında küçük bir boşluk olmalı. Her dosya en fazla {upload_mb} MB olabilir.",
                "İki dosyayı yükledikten sonra analiz, sayfada kaç bilet bulduğunu ve hangi örnek numaraları okuduğunu gösterir. 0001’i bulamazsa tasarıma dönün ve numaranın metin olduğundan emin olun.",
            ]},
            {"titulo": "Adım 3: numaralar", "paragrafos": [
                "Dernek örneğinde {t:de} alanına 1, {t:ate} alanına 1000 yazın. {t:algarismos} alanı kaç haneyle yazılacağını belirler: 4 ile ilk bilet 0001 olur. Farklı defterler satmak istiyorsanız {t:web_prefixos} alanına bir önek yazın: A- yazarsanız A-0001 olur. A- ve B- ile her seri aynı aralığı tekrarlar ve kendi PDF’lerine sahip olur. {t:web_saltar} alanıyla numara çıkarabilirsiniz, örneğin 13, 100-110.",
                "Giyotin kullanacaksanız {t:web_marcas} seçeneğini açın. {t:web_preco_cada} alanına bir bilet fiyatı yazarsanız site, hepsi satılırsa çekilişin ne kazandıracağını gösterir. 1000 bileti 100 TL’den satmak, maliyetlerden önce 100000 TL demektir.",
                "Sonucu iki şekilde alabilirsiniz. {t:modo_varios} işi en fazla belli sayıda numara içeren dosyalara böler; bu sayı sayfa başına bilet sayısının katı olmalıdır. {t:modo_unico} her şeyi tek dosyada toplar.",
            ]},
            {"titulo": "Adım 4: oluşturma ve yazdırma", "paragrafos": [
                "{t:nome_ficheiros} alanını doldurun, zorunludur. Gerçek numaralarla ilk sayfayı görmek ve yazı tipini, boyutu ve konumu kontrol etmek için {t:previa} düğmesine basın. Sonra {t:gerar} düğmesine basın. Her PDF sonunda kontrol edilir: sayfalar ve numaralar.",
                "Tek dosya varsa bir PDF indirilir; birden fazlaysa hepsi tek bir ZIP olarak iner. Adlar yazdığınız metni ve aralığı izler, örneğin “Yaz şenliği - 0001 - 0300.pdf”. Yazdırırken “Gerçek boyut” ya da %100 seçin, asla “Sayfaya sığdır” seçmeyin; yoksa biletler boyut değiştirir.",
            ]},
            {"titulo": "Satışları takip etmek", "paragrafos": [
                "Numaralandırmak işin yarısıdır. {t:web_exportar_csv} Excel ya da Calc’ta açılan bir dosya verir: her bilet bir satırda, ad, iletişim ve ödeme için boş sütunlar. {t:web_folha_controlo} aynısını PDF olarak verir; bilgisayarı olmayan bir tezgâhta yazdırıp kalemle doldurmak için uygundur.",
                "{t:web_copiar_ligacao} seçtiğiniz numaraları ve seçenekleri içeren bir adres kopyalar. Şablonunuzu ya da rakamlarınızı taşımaz: adresi açan kişinin dosyaları yüklemesi gerekir. Ayarları bir arkadaşınıza iletmek ya da bir daha yazmamak için kullanışlıdır.",
            ]},
            {"titulo": "Çekiliş ve diğer araçlar", "paragrafos": [
                "Satışlar bittikten sonra {sorteio:çekiliş sayfasını} kullanın. İlk ve son numarayı yazın, satılmayanları çıkarın ve kimsenin kontrol etmediği, herkese açık bir kod kullanın. Herkes hesabı tekrarlayıp sonucu doğrulayabilir.",
                "Çekilişin çevresinde başka araçlar da var: fiyat seçmek için {calculadora}, duyurmak için {cartaz}, yiyecek standı için {precario} ve {calendario}. Site {n_linguas} dilde. Resimlerle öğrenmeyi tercih ederseniz {tutorial:adım adım öğreticiye} bakın.",
            ]},
            {"titulo": "Yazdırma günü için liste", "paragrafos": ["Her şeyi yazıcıya göndermeden önce şunlara beş dakika ayırın:"], "lista": [
                "Gerekiyorsa izin ya da bildirim onaylanmış.",
                "Çekiliş tarihi, ödüller ve bir iletişim bilgisi biletin üzerinde görünür.",
                "Önizleme görüldü, rakamlar doğru yazı tipinde.",
                "%100 basılmış ve cetvelle ölçülmüş bir deneme sayfası.",
                "CSV listesi ya da kontrol sayfası indirilmiş.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Yazılım kurmadan çekiliş bileti tasarlayın",
        "resumo": "Canva’nız yok mu? Bileti sitenin düzenleyicisinde metin, şekil, koçan ve numarayla çizin. Boş başlayın ya da bir örnekten, sonra PDF’i oluşturun.",
        "seccoes": [
            {"titulo": "Düzenleyici ne zaman en iyi seçimdir", "paragrafos": [
                "{editor}, birkaç gün içinde bir bilete ihtiyacı olup tasarım programı öğrenmek istemeyen kişiler için tasarlandı. Tarayıcıda fare ya da parmakla çizersiniz ve sonuç doğrudan jeneratöre şablon olarak gider.",
                "Beğendiğiniz bir Canva tasarımınız varsa düzenleyiciye gerek yok: PDF olarak dışa aktarıp yükleyin. Yalnızca hazır bir düzende başlık ve ödülleri yazmak istiyorsanız {modelos:hazır şablonlar} daha hızlıdır. Düzenleyici ikisinin arasındadır: her parçayı istediğiniz yere koyma özgürlüğü, kurulum olmadan.",
            ]},
            {"titulo": "Boş başlamak ya da bir örnekten", "paragrafos": [
                "{t:web_editor_modelo} ekrana eksiksiz bir bilet koyar: derneğin adı ve yeri, başlık, iki ödül, çekiliş tarihi, yerindeki numara ve satıcı için bir koçan. Metinler değiştirilmek üzere örnektir. Çoğu çekiliş için bunu değiştirmek, sıfırdan başlamaktan daha kolaydır.",
                "Boş bir tuvalle başlamayı tercih ederseniz birkaç parça vardır ve yeterlidir:",
            ], "lista": [
                "{t:web_editor_texto}: boyut, renk, kalın ve hizalama ile.",
                "{t:web_editor_retangulo}: çerçeveler ve renkli şeritler için.",
                "{t:web_editor_linha}: örneğin koçanın nerede ayrılacağını göstermek için.",
                "{t:web_editor_numero}: jeneratörün değiştireceği örnek numara.",
                "{t:web_editor_imagem}: logo için, PNG ya da JPG, en fazla 1 MB.",
            ]},
            {"titulo": "Numara ve koçan", "paragrafos": [
                "Bir kural önemlidir. 0001 numarası bir kez görünür; koçan varsa iki kez. Koçanlı biletlerde aynı numara iki yüzde de basılır: biri satıcıda kalır, öteki alıcıya gider. Çekiliş günü tartışmaları çözen de budur.",
                "Diğer metinlerde 0123 gibi ardışık diziler olmamalıdır, çünkü jeneratör bunları bilet numarası sanır. Tarihler sorun değildir. Telefon numarasında sıfırla başlayan ayrı bir grup, örneğin «0532 000 12 34» içindeki 000, reddedilir: numarayı boşluksuz yazın.",
            ]},
            {"titulo": "Parçaları düzenlemek", "paragrafos": [
                "Her öğeyi sürükleyip yerine koyun. Bir dikdörtgenin arkasında kalan bir şey varsa {t:web_editor_frente} kullanın. Bir ödül satırını tekrarlamak için {t:web_editor_duplicar} düğmesine basın ve yalnızca metni değiştirin. Yanlış yaptıysanız {t:web_editor_desfazer} ve {t:web_editor_refazer} var. Ayrıca arka plan rengini seçebilir, bir metni 90 derece çevirebilir (koçanda işe yarar) ve bilet boyutunu değiştirebilirsiniz.",
                "Pratik bir öneri: az renk, büyük yazı. Çekiliş bileti genellikle elde ve acele içinde okunur. Ana ödülü öne çıkarın, tarihi kolayca görülür yapın ve numaranın etrafında boşluk bırakın.",
            ]},
            {"titulo": "Jeneratöre geçmek", "paragrafos": [
                "Hazır olduğunuzda {t:web_galeria_usar} düğmesine basın. Düzeniniz şablonunuz olur, rakamlar hazır olur ve geriye {criar:numaraları seçmek} kalır. Bundan sonra her çekilişteki gibi devam edersiniz: aralık, isterseniz önek, kesim işaretleri, önizleme ve PDF.",
                "Örneğin bir sınıf 200 bilet istiyor. Koçanlı bir bilet tasarlar, 1’den 200’e kadar seçer, önizlemede sayfayı kontrol eder ve oluşturur. Sayfada 5 bilet sığarsa 40 sayfa, 8 sığarsa 25 sayfa basılır.",
                "Hepsini basmadan önce ilk sayfayı %100 yazdırın, bir bileti kesin ve boyutun hoşunuza gidip gitmediğini, küçük yazının okunup okunmadığını görün. Bu, 40 sayfayı kestikten sonra değil, tam bu anda düzenleyiciye dönmek için doğru andır.",
            ]},
            {"titulo": "Bilete ne yazmalı", "paragrafos": [
                "Düzenleyici sizi bir şeye zorlamaz, bu yüzden tasarlarken yanınızda bir liste bulundurmak faydalıdır. Alıcının alacağı kısımda düzenleyenin adı, çekilişin başlığı, fiyat, ödüller, çekilişin tarihi, saati ve yeri ile numara bulunsun. Bir izin numarası varsa onu da yazın; bunu veren kuruma sorun ve biletin neyi göstermesi gerektiğini öğrenin.",
                "Koçanda önemli olan numara ve alıcının adını ve iletişim bilgisini elle yazmak için boş bir alandır. Bunun için iki uzun çizgi çizin. Metinlerle kenar arasında bir boşluk bırakın; hafif eğri bir kesim harfleri götürmesin.",
            ]},
            {"titulo": "Tasarımı başka zamana saklamak", "paragrafos": [
                "Hizmet izin verdiğinde {t:web_editor_partilhar} düğmesi tasarımın bağlantısını kopyalar. Görüntüler olmadan 90 gün saklanır ve bağlantıyı bilen herkes açabilir; bu yüzden içine kişisel bilgi yazmayın. Metinleri bir arkadaşınıza kontrol ettirmek için iyi bir yoldur.",
                "Bilet sayısı çoksa ve basımı bir matbaaya bırakacaksanız, kenar boşluklarına ve kesime dikkat etmek yeniden basımı önleyebilir: {graficas:matbaalar için basım rehberine} bakın.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Canva kullanmadan hazır çekiliş bileti şablonları",
        "resumo": "Jeneratörde koçanlı {desenhos} çekiliş tasarımı var. Birini seçin, başlık, ödül ve tarihi yazın; basmaya hazır numaralı PDF’i alın. Canva gerekmez.",
        "seccoes": [
            {"titulo": "Hiçbir şey dışa aktarmadan hazır bir tasarım", "paragrafos": [
                "Sıfırdan bilet yapmak zaman alır, koçanı doğru ayarlamak daha da uzun sürer. Bu yüzden jeneratör, koçanı ve numarası yerinde olan {desenhos} özgün tasarım içerir. Canva’ya, dışa aktarılmış PDF’lere ya da rakam dosyasına ihtiyacınız yok: galeri bunların hepsini halleder.",
                "Yılbaşı ve Noel, Paskalya, karnaval, yaz şenlikleri ve hasat bayramları için tasarımlar; okul, itfaiye ve futbol temalı tasarımlar; Gala ya da Minimalista gibi daha sade tasarımlar var. Hepsini {modelos:çekiliş bileti şablonları} sayfasında görebilirsiniz.",
            ]},
            {"titulo": "Galeriyi açın ve seçin", "paragrafos": [
                "{criar:Biletlerimi oluştur} sayfasında {t:web_galeria} düğmesine basın. Tasarımlara göz atın ve etkinliğe uyanı seçin. Yazıcınızı da düşünün: açık zeminler daha az mürekkep harcar; siyah-beyaz basacaksanız kontrastlı bir tasarım daha iyi dayanır.",
            ]},
            {"titulo": "Bilgilerinizi doldurun", "paragrafos": ["Her tasarım yalnızca birkaç şey ister:"], "lista": [
                "{t:web_galeria_titulo}: örneğin «Yılbaşı çekilişi».",
                "{t:web_galeria_organizacao}: dernek, sınıf ya da cemaat.",
                "{t:web_galeria_premios}: {t:web_galeria_n_premios} seçiminize göre 3 ila 10 kutu.",
                "{t:web_galeria_data}: takvimden seçilen ya da elle yazılan.",
                "Bilet fiyatı ve yazdırılmasını istiyorsanız izin numarası.",
            ]},
            {"titulo": "Tarih, ödüller ve yazı", "paragrafos": [
                "Tarih, dilinizin biçiminde ve önüne «Çekiliş:» gibi bir metin koyularak yazılabilir. Ödüller aynı yazı boyutunu paylaşır; çok veya uzun olunca küçülür, bu yüzden kısa yazın: «Yılbaşı sepeti» bir cümleden daha iyi okunur. Metinler Latin, Yunan ve Kiril alfabesinde yazılabilir; Çince, Japonca ve Korece de yazılabilir. Hintçe, Arapça ve İbranice için uyarı çıkar, çünkü tasarımlarda bu harfler yoktur.",
                "İzin numarası isteğe bağlıdır ve küçük yazılır. Site bunu doğrulamaz: izni veren kurumdan biletin neyi göstermesi gerektiğini sorun.",
            ]},
            {"titulo": "Sayfa başına kaç bilet", "paragrafos": [
                "{t:web_galeria_tamanho} üç seçenek sunar. A4 sayfa başına 5 bilet olursa her bilet yaklaşık 189 x 54 mm olur; bilete bir isim ve telefon yazmak için rahattır. 8 olursa yaklaşık 98 x 70 mm, 10 olursa yaklaşık 98 x 56 mm olur ve kağıttan tasarruf edersiniz.",
                "500 bilet için hesap: sayfada 5 ise 100 sayfa, 8 ise 63, 10 ise 50. Küçük çekilişte fark azdır; büyük olanda düşünmeye değer.",
                "8 bilet seçerseniz bir ayrıntı var: dosya başına en fazla numara 8’in katı olmalıdır, alışılmış değer olan 300 ise katı değildir. Site uyarır ve 296 önerir.",
            ]},
            {"titulo": "Tasarımdan PDF’e", "paragrafos": [
                "Önizlemeye bakın, doğruysa {t:web_galeria_usar} düğmesine basın. Tasarım, kendi yüklediğiniz bir PDF gibi şablon olur. Sonra {t:de} ve {t:ate} seçersiniz; satışları defterlerle yapıyorsanız bir önek, kesim yapacaksanız {t:web_marcas}, dosya adı ve {t:gerar}.",
                "Metin alanlarını boş bırakırsanız site örnek metni kullanıp kullanmayacağınızı sorar. Bu soruyu dikkatle okuyun: kimse uydurma ödüllerle 500 bilet basmak istemez.",
                "Yazdırırken “Gerçek boyut” ya da %100 seçin. Cebe girecek biletler için 160 g/m² kağıt, normal kağıttan daha dayanıklıdır; yazıcınızın kabul ettiğini kontrol edin.",
            ]},
            {"titulo": "Baştan sona bir örnek", "paragrafos": [
                "Bir mahalle şenliğinin komitesi 400 bileti 50 TL’den satmak istiyor; ödüller bir sepet, bir kutu lokum ve bir paket kahve. Galeriyi açar, Arraial’ı seçer, başlığı ve komitenin adını, üç ödülü, şenliğin son gününün tarihini ve fiyatı yazar. Sayfada 5 bilet olur.",
                "Tasarımı kullanan düğmeye basınca 1’den 400’e kadar numara ister, kesim işaretlerini açar ve dosyalara «Arraial» adını verir. 80 sayfa çıkar, iki PDF olarak: birincisi 300 numaralı, ikincisi 100 numaralı; bir ZIP içinde. Yazdırır, bir seferde bir sayfa keser ve her satıcıya 20 biletlik bir defter verir; kontrol sayfasına kimin hangisini aldığını not eder.",
            ]},
            {"titulo": "Galeri yetmezse", "paragrafos": [
                "Hazır tasarımlar metni, numaraların rengini değiştirmenize ve logo eklemenize izin verir; ama parçaları taşıyamazsınız. Bunu istiyorsanız {editor} ile kendi biletinizi çizin ya da sevdiğiniz programda yapıp PDF’ini yükleyin.",
                "Biletler hazır olunca aynı ödüller ve tarihle hazırlanmış bir {cartaz}, satışları artırmaya yardımcı olur.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "5000 çekiliş biletini kopyalamadan numaralandırmak",
        "resumo": "5000 bilet ya da daha fazlasını nasıl numaralandırırsınız: ayrı dosyalar, sayfa hesabı, satıcılar için seriler, kesim, satış takibi ve baskı.",
        "seccoes": [
            {"titulo": "Büyük çekilişlerin sorunu", "paragrafos": [
                "Elli biletle numaraları elle yazmak hâlâ mümkün. 5000 biletle, bir tasarım programında sayfaları çoğaltıp numarayı tek tek değiştirmek saatler sürer ve tek bir dikkatsizlik iki aynı bilet demektir. Çekiliş günü aynı numarada iki sahip çıkması, olabilecek en kötü şeydir.",
                "Jeneratör işi tersten yapar: bilet bir kez çizilir ve her numara yerine yazılır. Bir istekte en fazla {max_numeros} numara kabul eder.",
            ]},
            {"titulo": "İsteği hazırlamak", "paragrafos": [
                "{criar:Biletlerimi oluştur} sayfasında şablonunuzu PDF olarak ve rakam dosyanızı yükleyin ya da galeriden bir tasarım seçin. Sonra {t:de} alanına 1, {t:ate} alanına 5000 yazın. {t:algarismos} alanını kontrol edin: 4 ile ilk bilet 0001, son bilet 5000 olur. Her biletin beş haneli olmasını istiyorsanız 5 yazın.",
                "Alanların altındaki özet, kaç numara, kaç PDF ve kaç sayfa çıkacağını gösterir. Fazladan bir sıfırı yakalamak için en doğru yer burasıdır.",
            ]},
            {"titulo": "Kaç sayfa, kaç dosya", "paragrafos": [
                "Sayfa sayısı her sayfaya kaç biletin sığdığına bağlıdır. 5000 bilet için:",
            ], "lista": [
                "Sayfada 5: 1000 sayfa.",
                "Sayfada 8: 625 sayfa.",
                "Sayfada 10: 500 sayfa.",
            ]},
            {"titulo": "Neden birden fazla PDF çıkar", "paragrafos": [
                "Varsayılan olarak {t:modo_varios} seçilidir ve dosya başına en fazla 300 numara vardır. 5000 bilet ve sayfada 5 ile 17 dosya çıkar: on altısı 300 numaralı, sonuncusu son 200 numarayla, 4801’den 5000’e kadar. Numaralandırma dosyadan dosyaya devam eder ve hepsi bir ZIP olarak iner.",
                "Küçük dosyalar işe yarar: her gönüllüye birini verirsiniz, yalnızca yazıcıda sıkışanı yeniden basarsınız ve hiçbirini açmak için beklemezsiniz. Matbaa tek bir belge tercih ederse {t:modo_unico} seçin. Dosya başına en fazla numara, sayfa başına bilet sayısının katı olmalıdır; değilse site bunu söyler ve bir değer önerir.",
                "Süreye gelince: mevcut barındırmada yaptığımız ölçümlerde 5000 numara yaklaşık on saniyede hazır oldu. Sunucu aynı anda bir işi yaptığı ve önünüzde biri olabileceği için daha uzun sürebilir.",
            ]},
            {"titulo": "Birden çok satıcı için seriler", "paragrafos": [
                "{t:web_prefixos} alanına örneğin A-, B-, C- yazın. Her seri aralığı tekrarlar ve kendi PDF’lerine sahip olur: A-0001, B-0001, C-0001. Hesaba dikkat edin: 1’den 1000’e üç seri 3000 bilet eder. Önek harf, boşluk, nokta, kısa çizgi ve eğik çizgi içerebilir, en fazla 6 karakter, rakam olmadan.",
                "Tek kesintisiz numaralandırma tercih ederseniz öneki boş bırakın ve aralıkları dağıtın: bir kişiye 1–100, diğerine 101–200. Sonra çekilişi yapmak daha kolay olur.",
            ]},
            {"titulo": "Karıştırmadan kesmek", "paragrafos": [
                "Modeliniz tek bilet ise {t:web_marcas} seçeneğini açın: jeneratör biletleri birbirinden ayırır ve giyotin için kenar boşluklarına kısa çizgiler çizer. En az 3 mm kenar boşluğu gerekir.",
                "Numaralar her sayfanın okuma sırasını izler: birinci sayfada 0001’den 0005’e, ikincisinde 0006’dan 0010’a. Bütün bir destesini bir seferde keserseniz her yığın beşerli numaralar içerir. Ardışık defterler için bir seferde bir sayfa kesin ya da yığınları sırasına göre birleştirmek için zaman ayırın.",
            ]},
            {"titulo": "Bir deneme sayfası bir rimi kurtarır", "paragrafos": [
                "Yüzlerce sayfa basmadan önce ilkini ve sonuncusunu basın. Bir bileti ölçün, kesin, koçandaki ve ana kısımdaki numarayı okuyun ve yazıcının kenara yakın bir şeyi kesmediğine bakın. Son dosyanın istediğiniz numarada bittiğini de kontrol edin.",
                "ZIP’i çekilişe kadar saklayın. Bir paket ıslanır ya da kaybolursa, o aralığın dosyasını yeniden basarsınız; her şeyi yeniden oluşturmadan ve yinelenen numara üretmeden.",
            ]},
            {"titulo": "Satışları takip etmek ve matbaaya göndermek", "paragrafos": [
                "Listeyi {t:web_exportar_csv} ile ve sayfada 36 bilet olan {t:web_folha_controlo} ile indirin. Seriler ve atlanan numaralar ikisine de aynen geçer.",
                "Bir matbaaya gönderecekseniz {t:web_ficha_descarregar} düğmesi, PDF’lerle birlikte doldurulup gönderilecek bir sipariş özeti oluşturur. Numaralandırma zaten dahildir: bir daha numaralandırmamalarını belirtin. Bir deneme baskısı isteyin ve %100 basıp basmadıklarını kontrol edin.",
                "Kendi programınızdan çok sayıda küme üretiyorsanız {api:herkese açık API}yi kullanabilirsiniz.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Kulübünüzün logosu ve renkleri her biletin üzerinde",
        "resumo": "Her çekiliş biletine logo koyun, numaraların rengini değiştirin ve serileri renkle ayırın. Canva, galeri ya da düzenleyici tasarımlarıyla çalışır.",
        "seccoes": [
            {"titulo": "Neden değer", "paragrafos": [
                "Küçük bir kasabada aynı hafta üç çekiliş dolaşıyor olabilir. Kulübün amblemi ve evin renkleri olan bir bilet, numarayı okumadan tanınır ve alıcıya daha fazla güven verir.",
                "Bunun için tasarımı yeniden yapmanız gerekmez. Jeneratör rengi ve logoyu zaten sahip olduğunuz biletin üstüne koyar, numaraların yerini değiştirmez. Tasarım Canva’dan, galeriden ya da {editor} üzerinden gelebilir.",
            ]},
            {"titulo": "Numaraların rengi", "paragrafos": [
                "Numara adımında {t:web_cor_numeros} alanı vardır. Bir renk seçin, bütün numaralar orijinal yerine bu renkte basılır. Herhangi bir tasarımla çalışır, hazır bir sayfayla da.",
                "Koyu bir ton seçin. Beyaz zemin üzerinde sarı ya da açık turuncu zor okunur, özellikle akşam bir etkinlikte. Kulübünüzün rengi açıksa onu tasarımda kullanın ve numaraları koyu tutun.",
            ]},
            {"titulo": "Logo", "paragrafos": [
                "{t:web_logotipo} alanı, tasarımınız sayfada tekrarlanan tek bir bilet olduğunda görünür. Galeri tasarımları, düzenleyici ve birçok Canva dosyası buna girer. PNG ya da JPG kabul eder, en fazla 2 MB; PNG saydamlığı korur, bu yüzden arka planı olmayan bir amblem daha iyi görünür.",
                "{t:web_logo_posicao} altında {t:web_precario_auto} seçeneği, amblemin numarayı kapatmadığı bir yer arar; isterseniz bir köşe seçin. {t:web_logo_tamanho} altında boyutu biletin yüksekliğinin %10 ile %40’ı arasında ayarlayın. Logo yalnızca ilk bilette değil, her bilette basılır.",
                "PDF’iniz sayfada zaten birden fazla bilet içeriyorsa alan görünmez. Bu durumda amblemi dışa aktarmadan önce tasarıma koyun ya da tek bir bilet dışa aktarıp sayfayı jeneratöre bırakın.",
            ]},
            {"titulo": "Seri başına renk", "paragrafos": [
                "Farklı defterler satıyorsanız önekleri {t:web_prefixos} alanına yazın, örneğin A- ve B-, ve {t:web_cor_serie} seçeneğini açın. Her seri, önekte ve rakamlarda kendi rengini alır. Bu durumda seri rengi, numaraların rengine üstün gelir.",
                "Yetişkin ve çocuk biletlerini, kulübün iki bölümünü ya da aynı gün iki çekilişi ayırmak için yararlıdır. Tezgâhtaki kişi, elindeki koçanın hangi seriye ait olduğunu hemen görür.",
            ]},
            {"titulo": "Yazdırmadan önce görün", "paragrafos": [
                "Her değişiklikten sonra {t:previa} düğmesine basın. Amblemin numarayı, fiyatı ya da tarihi kapatmadığından emin olun. Bir numarayı kapatırsa site uyarır; köşeyi değiştirin ya da boyutu küçültün. Küçük bir görüntü kâğıtta büyütülünce bulanık çıkar, bu yüzden orijinal dosyayı kullanın, bir sosyal medya ekran görüntüsünü değil.",
                "Siyah-beyaz basacaksanız sonucu hayal edin: iki farklı renk aynı griye dönüşebilir. Bu durumda seriyi ayırt etmek için renge değil öneke güvenin.",
            ]},
            {"titulo": "Üç örnek", "paragrafos": [
                "Mavi formalı bir futbol kulübü, galeriden açık bir tasarım, koyu mavi numaralar ve sağ üst köşede amblem seçer. Bu 800 bilet eder, sayfada 5 ile 160 sayfa; hepsi aynı görünümde.",
                "Bir okul, şenlik ve mezuniyet gezisi için bilet satar. Aynı tasarımı kullanır, F- ve P- önekleri, her seri için bir renk ve veli derneğinin logosunu koyar. Tezgâhta kimse defterleri karıştırmaz ve her paranın sayımı ayrı yapılır.",
                "Bir cemaatin Canva’da yaptırdığı, kilise vitrayını gösteren bir tasarımı vardır. Tasarımda hiçbir şey değiştirmek istemezler: yalnızca numaralar için başlıkla aynı koyu kırmızıyı seçer ve oluştururlar.",
            ]},
            {"titulo": "Ne saklanır", "paragrafos": [
                "Logo, üretim için kullanılır ve oturumun diğer dosyalarının kurallarına uyar: {t:limpar} düğmesine bastığınızda ya da {min} dakika hareketsiz kaldığında sunucudan çıkar. Kopyalanan bağlantı seçtiğiniz rengi taşır, ama logoyu asla taşımaz.",
                "Bir de isteğe bağlı bir kutu var, {t:web_assinatura}; varsayılan olarak kapalıdır. Biletin yalnızca kulübünüzün adını göstermesini istiyorsanız böyle bırakın.",
                "Çekilişi aynı görünümle duyurmak için bir {cartaz} yapın ve amblemi orada da kullanın, böylece insanlar onu hemen tanır. Sonra {criar:biletlerinizi oluşturun}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Çekiliş biletine ne fiyat koymalı? Önce hesabı yapın",
        "resumo": "Yazdırmadan önce gelirinizi, kârınızı ve giderleri karşılamak için gereken bilet sayısını hesaplayın; örnekler ve satılmayanlar için pay bırakın.",
        "seccoes": [
            {"titulo": "Atlanan soru", "paragrafos": [
                "Bir ödül seçilir, «biletleri 100 TL’den satalım» denir ve biletler basılır. Ancak sonunda ödülü ödemek için neredeyse hepsinin satılması gerektiği ortaya çıkar. {calculadora} bunu önceden söyler: zarar etmemek için kaç bilet satmanız gerektiğini ve her şey yolunda giderse ne kalacağını gösterir.",
                "Her şey tarayıcınızda hesaplanır. Bu değerlerin hiçbiri sunucuya gönderilmez ve para birimini seçebilirsiniz.",
            ]},
            {"titulo": "Neleri doldurmalısınız", "paragrafos": [
                "Beş alan vardır:",
            ], "lista": [
                "{t:web_calc_custo_premios}: ödüller için ödeyeceğiniz tutar. Bağışlanan ödüller sıfır sayılır.",
                "{t:web_calc_outros_custos}: baskı, kâğıt, izin, tezgâh kirası.",
                "{t:web_calc_preco_bilhete}: aklınızdaki bilet fiyatı.",
                "{t:web_calc_n_bilhetes}: satışa çıkaracağınız bilet sayısı.",
                "{t:web_calc_percentagem}: satabileceğinizi düşündüğünüz pay.",
            ]},
            {"titulo": "Rakamlarla bir örnek", "paragrafos": [
                "Bir dernek ödüller için 12500 TL, baskı ve izin için 2500 TL harcıyor. 500 bileti 100 TL’den planlıyor. Giderler 15000 TL. Hepsi satılırsa gelir 50000 TL, kâr 35000 TL olur. Giderleri karşılamak için 150 bilet yeter.",
                "Şimdi temkinli versiyon. %70’i satılırsa 350 bilet eder: 35000 TL gelir ve 20000 TL kâr. Yeni forma ya da gezi gibi bir şey vaat ederken bu rakamı kullanın. Bunun üstü bonustur.",
            ]},
            {"titulo": "Hesap tutmadığında", "paragrafos": [
                "Başka bir fikir: 30000 TL ödül, 2500 TL diğer giderler ve 50 TL’den 500 bilet. Hepsi satılırsa 25000 TL girer, 32500 TL çıkar. Hesaplayıcı zararı açıkça gösterir; eksi bir sayının gözden kaçmasına izin vermez. Giderleri karşılamak için 650 bilet gerekir, ama mevcut olan bundan azdır.",
                "Üç çıkış yolu var: fiyatı 100 TL’ye çıkarmak (325 bilet yeter), ödüllerin maliyetini düşürmek ya da yerel esnafa bunları bağışlamalarını istemek. Her birini deneyin; yazdıkça sonuçlar değişir.",
            ]},
            {"titulo": "Fiyatı seçmek", "paragrafos": [
                "Doğru fiyat, insanların o yerde fazla düşünmeden ödeyeceği fiyattır. 50 TL çabuk satılır ama çok alıcı ister. 250 TL, değeri görülebilen bir ödül ister. Para üstünü de düşünün: yuvarlak fiyatlar tezgâhta karışıklığı önler.",
                "Bilet sayısı için satıcıları ve zamanı sayın. Her biri 40 bilet satan on kişi 400 bilet eder, 2000 değil. Fazla basmak kâğıt ve mürekkep harcatır ve çekilişte sahipsiz daha çok numara bırakır.",
            ]},
            {"titulo": "Unutulan giderler", "paragrafos": [
                "Hesaplar çoğunlukla az yazıldığı için tutmaz. Ödüllerin yanında kâğıdı, mürekkebi ya da matbaa faturasını, gerekiyorsa izni veya bildirimi ve kullandığınız ödeme komisyonlarını düşünün. Hepsini {t:web_calc_outros_custos} alanına toplayın.",
                "Bağışlanan bir ödül para tutmaz, ama kimin ne zaman teslim edeceğini kararlaştırın. Hediye düşerse derneğin onu satın alması gerekir, bu yüzden o tutarı da içeren ikinci bir hesap yapın.",
                "Karar vermeden önce senaryoları karşılaştırın. Örnekteki 15000 TL giderle, 50 TL’den 500 bilet %70 satılırsa 2500 TL kalır. 100 TL’den aynı yüzdeyle 20000 TL kalır. 100 TL’den yalnızca yarısı satılsa bile 10000 TL kalır; bu, ilk seçenekten dört kat fazladır.",
            ]},
            {"titulo": "Satıştan sonra: parayı kontrol edin", "paragrafos": [
                "Aynı sayfada {t:web_reconciliar_titulo} bölümü, teslim edilen parayı beklenenle karşılaştırır. Fiyatı, kişinin sattığı bilet sayısını ve teslim ettiği tutarı yazın. 40 bileti 100 TL’den sattıysa 4000 TL beklenir; 3800 TL teslim ettiyse 200 TL eksiktir.",
                "Bunu satıcı satıcı, teslim anında yapmak, sonda farkı aramaktan kurtarır; o zaman kimse hatırlamaz.",
            ]},
            {"titulo": "Hesaptan biletlere", "paragrafos": [
                "Rakamlar mantıklı olduğunda bilet oluşturma düğmesi sizi aralığı hazır şekilde {criar:jeneratöre} götürür. Orada {t:web_preco_cada} alanını doldurursanız çekilişin ne kazandıracağını yeniden görürsünüz.",
                "Hesaplayıcı vergileri içermez ve yerel kuralları bilmez. Çekiliş büyükse derneğin muhasebesiyle konuşun ve izni kontrol edin.",
                "Kullandığınız değerleri bir kâğıtta, toplantı tutanağının ya da hesapların yanında saklayın. Ertesi yıl ne harcadığınızı, kaç bilet satışa çıkardığınızı ve kaçının gerçekten satıldığını bilirsiniz; yüzde bir tahmin olmaktan çıkar. İlk yıl 500 biletten 310’u sattıysanız ikinci yılı %60 ile başlatın.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Her çekiliş biletinde doğrulama QR kodu",
        "resumo": "Jeneratörün QR kodunun okunduğunda neyi doğruladığı, neyi doğrulamadığı, nasıl açılacağı ve kapı önünde ve çekilişte tartışmaları nasıl önleyeceğiniz.",
        "seccoes": [
            {"titulo": "Nedir", "paragrafos": [
                "Jeneratör her biletin bir köşesine bir QR kodu koyabilir. Her kod farklıdır ve imzalıdır: çekilişi, seriyi ve numarayı birleştirir. Telefon kamerasıyla okunduğunda, hangi çekilişe ve hangi numaraya ait olduğunu gösteren basit bir sayfa açılır ve kodun geçerli olup olmadığını söyler.",
                "Biri bir numara uydurur ya da kodun içeriğini değiştirirse imza tutmaz ve sayfa kodun geçersiz ya da değiştirilmiş olduğunu söyler. Uygulama ya da özel bir cihaz gerekmez.",
            ]},
            {"titulo": "Neyi doğrulamaz", "paragrafos": [
                "Herkese açıkça söyleyin. Sayfa biletin ödenip ödenmediğini ya da kazanıp kazanmadığını söylemez: bu, düzenleyenle ilgili bir konudur. Başka birinin kopyaladığı ya da yeniden yaptığı bir bilet aynı kodu gösterir; bu yüzden QR kodu tek başına kimin haklı olduğunu belirleyemez.",
                "Şüphe olduğunda belirleyici olan koçan ve satış kaydıdır: o numarayı kimin aldığı, ne zaman ve kime ödediği. QR kodu biletin bilgilerini doğrulamaya yardım eder; bu kaydın yerini tutmaz.",
            ]},
            {"titulo": "Nasıl açılır", "paragrafos": [
                "{criar:Biletlerimi oluştur} sayfasında her zamanki gibi tasarımı ve numaraları seçin. Model sayfada tekrarlanan tek bir bilet ise seçenekler arasında {t:web_qr} kutusu görünür. İşaretleyin. {t:web_qr_posicao} altında {t:web_precario_auto} seçeneği numaralardan uzak durur; ya da bir köşe seçip {t:web_qr_tamanho} alanını değiştirebilirsiniz. Kodun önemli bir şeyi kapatmadığından emin olmak için önizlemeye her zaman bakın.",
                "Kendi sınırı da var: QR ile istek başına en fazla {max_qr} numara, QR’sız {max_numeros} numaradan azdır. Kutu görünmüyorsa ya tasarımınızın sayfada zaten birden fazla bileti vardır ya da bu seçenek hizmette etkin değildir.",
            ]},
            {"titulo": "Çekilişin kimliği", "paragrafos": [
                "QR’ı açtığınızda {t:web_qr_id} alanı sekiz karakterle dolar. Kodun açtığı sayfada görünür ve çekilişinizi aynı adlı diğerlerinden ayırır: «Yılbaşı çekilişi» adlı çok sayıda çekiliş vardır.",
                "Alıcılar karşılaştırabilsin diye afişinizde ya da derneğin sosyal medyasında paylaşın. Aynıysa yalnızca çekilişin aynı olduğunu gösterir, biletin gerçek olduğunu değil. Kendiniz için de saklayın: aynı çekilişi yeniden basmak için aynı kimliği kullanmanız gerekir.",
            ]},
            {"titulo": "Hepsini basmadan önce deneyin", "paragrafos": [
                "Bir sayfayı %100 basın ve iki üç kodu farklı telefonlarla okuyun. Okunması zorsa QR’ı büyütün ya da açık renkli bir alana taşıyın. Parlak kâğıt ve az ışık okumayı zorlaştırır.",
                "Sayfadaki numaranın biletin üzerindeki numarayla aynı olduğunu kontrol edin. Bu bir dakikalık bir test ve örneğin yeni sayfalara karışmış eski bir sayfayı yakalar.",
            ]},
            {"titulo": "Gün içinde nasıl kullanılır", "paragrafos": [
                "Kalabalık bir kapıda hepsini değil, soru uyandıran biletleri okutun. Üç şeyi karşılaştırın: çekilişin adını, kimliği ve numarayı. Sonra numarayı kontrol çizelgenizde arayın.",
                "Bir ödül teslim ederken biletin kendisini isteyin, ilgili koçanı kontrol edin ve ancak sonra QR’a bakın. Çekilişin kendisi için {sorteio:çekiliş sayfası} var. İki biletin aynı numarayla çıkması durumunda, kodu ilk gösteren kişiye değil satış kaydına göre karar verin.",
            ]},
            {"titulo": "Karışıklık olmadan yeniden basmak", "paragrafos": [
                "Bazen bir defter kaybolur ya da yazıcı bir sayfayı bozar. Yalnızca eksik aralığı, aynı dosya adı, önek ve kimlikle yeniden oluşturun. Böylece kodun açtığı sayfa, zaten dağıtılmış biletlerin söylediğiyle aynı şeyi söyler.",
                "Bozuk sayfaları yok edin. Dolaşan iki aynı bilet, QR’lı ya da QR’sız, tam da önlemek istediğiniz tartışmadır.",
            ]},
            {"titulo": "Gerçekten QR gerekli mi?", "paragrafos": [
                "Arkadaşlarına ve akrabalarına satılan 100 biletlik bir sınıf çekilişi için koçan yeter de artar. QR, biletler çok elden geçtiğinde, yabancılara satıldığında ya da değerli bir ödül taşıdığında ve kapıda birinin onları kontrol etmesi gerektiğinde anlam kazanır.",
                "Kullanırsanız satıcılarınıza ne yaptığını ve ne yapmadığını anlatın. Bir cümle yeter: bilgiyi doğrular, ödemeyi değil. Böylece kimse alıcıya bundan fazlasını vaat etmez.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Herkesin kendisinin kontrol edebileceği bir çekiliş",
        "resumo": "Bir çekilişte numaraları tekrarlanabilir biçimde nasıl çekersiniz: drand’dan herkese açık kod, satılmayan numaralar, birden fazla ödül ve kontrol bağlantısı.",
        "seccoes": [
            {"titulo": "Neden kuşku olur", "paragrafos": [
                "Biri torbadan bir kâğıt çeker, veznedarın kuzeni kazanır ve herkes buna inanmaz. Her şey dürüst olsa bile orada olmayanların bilmesinin bir yolu yoktur. Çözüm güven istemek değil, tekrarlanabilir bir çekiliş yapmaktır.",
                "{sorteio} sayfası böyle çalışır. Sonuç yalnızca dört şeye bağlıdır: numara aralığı, dışarıda bırakılan numaralar, kaç numara çekileceği ve herkese açık bir çekiliş kodu. Aynı verilerle, hangi telefonda olursa olsun, hep aynı numaralar çıkar. Hesaplama tarayıcınızda yapılır.",
            ]},
            {"titulo": "Herkese açık çekiliş kodu", "paragrafos": [
                "Kodu keyfince seçen kişi, sonuç işine geldiğinde bulana kadar birkaçını deneyebilir. Bu yüzden kod, satışlar kapandıktan sonra bilinmeli ve kimse onu kontrol edemeyecek kadar tarafsız olmalıdır.",
                "Önerimiz drand: belirli aralıklarla yeni bir değer yayımlayan, herkese açık bir rastgele sayı kaynağı. {t:web_sorteio_drand} düğmesi «drand:» ile başlayan, tur numarası ve değerini içeren bir metin yazar. Bu düğmeyi kullanmak tarayıcınızı dış bir servise bağlar ve bu servis IP adresinizi alır.",
                "Önemli olan önceden duyurmaktır: «Çekiliş, satışlar kapandıktan sonra cumartesi saat 21’de drand kullanılarak yapılacak». Kodu elle yazacaksanız, kimsenin kontrol edemeyeceği bir şey olmalıdır.",
            ]},
            {"titulo": "Adım adım", "paragrafos": ["Bu örnekte 1’den 500’e kadar numaralar satıldı, birkaçı satılmadı ve üç ödül var."], "lista": [
                "{t:de} alanına 1, {t:ate} alanına 500 yazın.",
                "{t:web_sorteio_quantos} alanına 3 yazın.",
                "{t:web_saltar} alanına satılmayanları yazın, örneğin 13, 100-110.",
                "Kodu almadan önce bu listeyi katılımcılara gösterin.",
                "Duyurulan saatte {t:web_sorteio_drand} düğmesine basın.",
                "{t:web_sorteio_sortear} düğmesine basın ve numaraları çıktıkları sırayla okuyun.",
            ]},
            {"titulo": "Her seferinde bir ödül", "paragrafos": [
                "Biraz heyecan yaratmak ve her ödülü farklı bir anda çekmek istiyorsanız {t:web_sorteio_premios} seçeneğini işaretleyin. Her ödülün kendi kodu olur ve ayrı ayrı kontrol edilebilir. {t:web_sorteio_ler_voz} düğmesi numarayı sesli okur; gürültülü bir salonda işe yarar.",
                "Çekilişinizde A- ve B- gibi seriler varsa, her serinin ayrı çekilip çekilmeyeceğini önceden kararlaştırın. Sayfa harfleri değil numaraları çeker.",
            ]},
            {"titulo": "Bir duyuru örneği", "paragrafos": [
                "Afişinize ve sosyal medyanıza şuna benzer bir cümle koyun: «Satışlar cumartesi 20.00’de kapanır. Çekiliş 21.00’de dernek binasında, o anda alınan drand kodu ile yapılır. Satılmayan numaralar dışarıda kalır ve liste önceden asılır.» Kazanan belli olmadan her şey kararlaştırılmış olur; sonucu güçlü kılan da budur.",
            ]},
            {"titulo": "Bu çekiliş ne yapmaz", "paragrafos": [
                "Numara çeken bir web sayfası, bir çekilişe yasal bir değer vermez ve izin yerine geçmez. Birçok yerde izin gerekir ve izni veren makam başka bir yöntem ya da bağımsız tanıklar isteyebilir. Satmadan önce yöntemi onunla birlikte kararlaştırın.",
                "Ayrıca kimin neyi aldığını bilmez. Numara girer, numara çıkar. Ödemesini yapanların listesi yine sizindir: kontrol çizelgesinde ya da CSV’de. Bir ödülü teslim etmeden önce koçanı numarayla eşleştirin.",
            ]},
            {"titulo": "Paylaşmak ve kontrol etmek", "paragrafos": [
                "Çekilişten sonra {t:web_sorteio_partilhar} ile bağlantıyı kopyalayın ya da paylaşın. Açan herkes aynı verileri ve aynı sonucu görür, salonda olmasa bile. Aralığı, dışarıda bırakılan numaraların listesini ve kodu da yayımlayın.",
                "Daha ileri gitmek isteyen herkes, o turun değerini drand’da doğrulayabilir ve sayfada anlatılan yöntemle hesabı tekrarlayabilir; bu siteye ihtiyaç duymadan.",
                "Tören için ödülü ve çekilen numarayı gösteren bir {t:web_cartao_titulo} da indirebilirsiniz.",
            ]},
            {"titulo": "Salonda ne söylemeli", "paragrafos": [
                "Düğmeye basmadan önce çekilişi üç cümleyle anlatın: satılan numaralar bunlardır, kod hiçbir düzenleyicinin kontrol etmediği bir kaynaktan gelir ve herkes bağlantıyla çekilişi evinde tekrarlayabilir. Sonra ekranı yansıtın ya da yakınındakilere telefonunuzu gösterin.",
                "Kazanan orada değil diye yeniden çekmeyin. Çıkan sonuç geçerlidir. Satmadan önce kurallara, sahipsiz kalan bir ödülün ne olacağını ve ne kadar süreyle alınabileceğini yazın. Henüz biletiniz yok mu? {criar:Burada oluşturun}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Hesapsız çekiliş jeneratörü: neler saklanır",
        "resumo": "Kayıt yok, şifre yok. Şablonunuza, PDF’lerinize ve tarayıcınızda kalanlara ne olduğunu ve işiniz bitince her şeyi nasıl temizleyeceğinizi öğrenin.",
        "seccoes": [
            {"titulo": "Kayıt yok", "paragrafos": [
                "Çekiliş bileti yapmak için bir e-posta adresi vermek gerekmemeli. Jeneratörde hesap ve şifre yoktur: sayfayı açın, dosyalarınızı yükleyin, numaraları seçin ve indirin. Bir okul, bir dernek ya da bir matbaa da aynı şekilde kullanır.",
                "Hesabın olmamasının bilinmesi gereken bir sonucu var: sitede sizin için bir arşiv tutulmaz. İndirdiğiniz PDF sizin kopyanızdır. Saklayın.",
            ]},
            {"titulo": "Dosyalarınıza ne olur", "paragrafos": [
                "Şablonunuz ve rakamlarınız, PDF’lerin oluşturulduğu yer olan sunucudaki geçici bir oturuma gider. {min} dakika hareketsiz kalınca ya da {t:limpar} düğmesine hemen bastığınızda silinirler. Oturum sona ermek üzereyken site sizi uyarır ve devam etmenize izin verir.",
                "Sayfayı yanlışlıkla kapatıp aynı tarayıcıda kısa süre sonra geri dönerseniz oturum devam ettirilebilir. Süre dolduysa dosyaları yeniden yükleyin.",
            ]},
            {"titulo": "Hepsini temizlemek", "paragrafos": [
                "{t:limpar} düğmesi şablonunuzu, rakamlarınızı ve oluşturulan dosyaları siler ve alanları sıfırlar. Tarayıcınızda tutulan rakam dosyasının kopyasını da siler. Belediye, kütüphane ya da okul gibi paylaşılan bir bilgisayarda kullanın.",
                "Önce PDF’lerinizi indirin. Temizledikten sonra geri alınamaz.",
            ]},
            {"titulo": "Tarayıcınızda ne kalır", "paragrafos": [
                "Aynı işi tekrar etmemek için tarayıcı dilinizi, temanızı ve son form değerlerinizi hatırlar; rakam dosyasını da tutabilir. Bunların hiçbiri bir hesaba gitmez.",
                "{t:web_guardados_guardar} düğmesine basarsanız şablonunuz, rakamlarınız ve seçenekleriniz {t:web_guardados_titulo} bölümünde bir adla saklanır; yalnızca o tarayıcıda. Başka bir cihaza geçmek için bir kod isteyebilirsiniz: yalnızca ad ve seçenekler gider, dosyalar asla; kod 90 gün geçerlidir.",
                "Bir şey saklayan iki bağlantı türü daha var. {t:web_copiar_ligacao} numaraları ve seçenekleri adresin kendisine koyar. {editor} tasarımını paylaşmak, varsa, onu görüntüler olmadan 90 gün saklar.",
            ]},
            {"titulo": "Site neyi sayar", "paragrafos": [
                "Hizmetin kullanılıp kullanılmadığını görmek için sayımlar tutulur: ziyaretler, üretimler, indirmeler, dil, tema, ekran türü ve ülke kodu. Politika, IP adreslerinin, dosya adlarının ve içeriklerinin saklanmadığını söyler. IP adresi, istekleri sınırlamak ve kötüye kullanımı önlemek için bir an belleğe alınır; barındırma sağlayıcısı teknik kayıtlarında tutabilir.",
                "{privacidade:Gizlilik politikası} bağlayıcı olan metindir. Özellikle bir okulu ya da kendi veri kuralları olan bir kurumu temsil ediyorsanız okuyun.",
                "Bu blog yazılarında video görüntüsü bu siteden gelir. YouTube oynatıcısı yalnızca tıkladığınızda açılır; ondan sonra tarayıcınız YouTube ile konuşur.",
            ]},
            {"titulo": "Birlikte çalışmak", "paragrafos": [
                "Hesapsız paylaşım dosyalarla yapılır. Çekilişi hazırlayan, PDF’i basana, CSV listesini ise satışları kaydedene gönderir. Başka birinin işi tekrar etmesi için şablonu, rakam dosyasını ve numaraları ve seçenekleri taşıyan kopyalanmış bağlantıyı birlikte gönderin.",
                "Tarayıcının her sekmesinin kendi oturumu vardır; böylece iki farklı çekilişi yan yana hazırlayabilirsiniz, biri diğerinin yerini almadan.",
            ]},
            {"titulo": "Sınırlar", "paragrafos": [
                "Ücretsiz ve hesapsız, sınırsız demek değildir. Her dosya en fazla {upload_mb} MB, her istek en fazla {max_numeros} numara olabilir; dakikada istek sayısının bir sınırı vardır ve sunucu aynı anda bir üretim yapar. Normal bir çekiliş için bunu neredeyse fark etmezsiniz.",
                "Alıcıların bilgileri sizi endişelendiriyorsa, jeneratörün bunları istemediğine dikkat edin. İsim ve iletişim listesi sizindir: CSV’de ya da kâğıtta. Dikkatli saklayın, yalnızca ihtiyacınız olanı toplayın ve artık gerekmediğinde yok edin.",
                "Hazır olduğunuzda {criar:buradan başlayın}. Sorularınız varsa {faq:sık sorulan sorulara} bakın.",
            ]},
            {"titulo": "Herkesin kullandığı bir bilgisayar için rutin", "paragrafos": [
                "Bir dernek binasında aynı bilgisayarı birkaç kişi kullanır. Kısa bir rutin, birinin işinin bir sonrakinin ekranında görünmesini önler:",
            ], "lista": [
                "PDF’leri oluşturun ve ZIP’i indirin.",
                "Dosyaları bir USB belleğe kopyalayın ya da basacak kişiye gönderin.",
                "{t:limpar} düğmesine basın.",
                "ZIP’i indirilenler klasöründen silin; bu klasör siteye değil bilgisayara aittir.",
            ]},
        ],
    },
}
