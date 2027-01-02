ARTIGOS = {
    "passos": {
        "titulo": "Cara membuat tiket undian bernomor dalam 4 langkah",
        "resumo": "Panduan lengkap generator: unggah templat, pilih nomor, buat PDF, pantau penjualan dan undi pemenangnya, tanpa perlu akun.",
        "seccoes": [
            {"titulo": "Sebelum mulai", "paragrafos": [
                "Undian terdiri dari tiga tugas: membuat tiket, mencatat siapa yang memegang setiap nomor, dan mengundi pemenang tanpa perselisihan. Artikel ini mengikuti urutan itu, dengan contoh yang bisa Anda tiru: sebuah perkumpulan yang membutuhkan 1.000 tiket untuk acara musim panas.",
                "Anda memerlukan komputer atau ponsel dengan peramban. Akun tidak diperlukan. Izin untuk undian sebaiknya ditanyakan ke pemerintah setempat, karena aturannya berbeda di setiap negara. Pastikan dahulu sebelum menjual tiket pertama.",
                "Jika Anda memakai desain sendiri, siapkan dua berkas: templat tiket dalam format PDF dan berkas kedua berisi angka 0 sampai 9 dengan huruf yang sama. Jika tidak punya desain, di situs tersedia {desenhos} desain siap pakai.",
            ]},
            {"titulo": "Langkah 1: templat tiket", "paragrafos": [
                "Buka halaman {criar:untuk membuat undian}. Di Canva atau program lain, tulis nomor contoh 0001 pada potongan dan pada bagian utama tiket, lalu unduh sebagai PDF. Nomor harus berupa teks, bukan gambar. Hanya halaman pertama yang dipakai.",
                "Anda bisa mengunggah satu tiket saja atau lembar yang sudah tersusun dengan 0001, 0002, 0003, dan seterusnya. Jika templat hanya berisi satu tiket, generator akan mengisi lembar dengan salinan sebanyak mungkin dan menampilkan kolom {t:lay_papel}, {t:lay_margem}, dan {t:lay_por_folha}. Jika lebih dari 24 tiket muat, generator akan memberi tahu bahwa tiket itu akan kecil dan sulit dipotong.",
                "Tanpa desain, ada dua pilihan di langkah ini: galeri {modelos:templat siap pakai} atau {editor}. Dalam kedua kasus, angka sudah disiapkan, jadi langkah 2 bisa dilewati.",
            ]},
            {"titulo": "Langkah 2: huruf untuk angka", "paragrafos": [
                "Generator menulis nomor dengan huruf yang sama seperti desain Anda, jadi ia perlu melihat kesepuluh angka. Pilihan terbaik adalah PDF yang berisi teks 0123456789 dengan huruf dan ketebalan yang sama, karena hasilnya tetap tajam pada ukuran apa pun. PNG atau JPG juga bisa, dengan angka dalam satu baris dan sedikit jarak di antaranya. Setiap berkas boleh berukuran hingga {upload_mb} MB.",
                "Setelah kedua berkas diunggah, analisis menunjukkan berapa tiket yang ditemukan per halaman dan nomor contoh apa yang terbaca. Jika 0001 tidak ditemukan, kembali ke desain dan pastikan nomornya berupa teks.",
            ]},
            {"titulo": "Langkah 3: nomor-nomor", "paragrafos": [
                "Untuk contoh perkumpulan tadi, isi 1 pada {t:de} dan 1000 pada {t:ate}. Kolom {t:algarismos} menentukan jumlah digit: dengan 4, tiket pertama tertulis 0001. Jika ingin menjual buku-buku terpisah, tulis awalan di {t:web_prefixos}: A- menghasilkan A-0001. Dengan A- dan B-, setiap seri mengulang rentang dan memiliki PDF sendiri. Di {t:web_saltar} Anda bisa melewati nomor, misalnya 13, 100-110.",
                "Jika Anda memotong lembar dengan mesin pemotong, aktifkan {t:web_marcas}. Jika Anda mengisi harga di {t:web_preco_cada}, situs akan menunjukkan berapa pendapatan undian jika semua tiket terjual. Dengan 1.000 tiket seharga Rp 20.000, hasilnya Rp 20.000.000 sebelum dikurangi biaya.",
                "Ada dua cara menerima hasilnya. {t:modo_varios} membagi pekerjaan menjadi beberapa berkas dengan jumlah nomor maksimum, yang harus kelipatan tiket per lembar. {t:modo_unico} menggabungkan semuanya dalam satu berkas.",
            ]},
            {"titulo": "Langkah 4: membuat dan mencetak", "paragrafos": [
                "Isi {t:nome_ficheiros}, yang wajib diisi. Tekan {t:previa} untuk melihat lembar pertama dengan nomor sungguhan, lalu periksa huruf, ukuran, dan posisinya. Kemudian tekan {t:gerar}. Setiap PDF diperiksa di akhir, halaman demi halaman dan nomor demi nomor.",
                "Jika hanya ada satu berkas, yang diunduh adalah PDF. Jika ada beberapa, yang diunduh adalah ZIP berisi semuanya. Nama berkas mengikuti yang Anda ketik, ditambah rentangnya, misalnya “Pesta musim panas - 0001 - 0300.pdf”. Saat mencetak, pilih “Ukuran sebenarnya” atau 100 %, jangan “Sesuaikan ke halaman”, karena tiket akan berubah ukuran.",
            ]},
            {"titulo": "Mencatat penjualan", "paragrafos": [
                "Memberi nomor baru separuh pekerjaan. {t:web_exportar_csv} menghasilkan berkas yang bisa dibuka di Excel atau Calc, dengan satu baris per tiket dan kolom kosong untuk nama, kontak, dan pembayaran. {t:web_folha_controlo} menyediakan hal yang sama dalam bentuk PDF, untuk dicetak dan diisi dengan tangan di lapak tanpa laptop.",
                "Tombol {t:web_copiar_ligacao} menyalin alamat yang berisi nomor dan opsi yang Anda pilih. Alamat itu tidak membawa templat maupun angka Anda: siapa pun yang membukanya harus mengunggah berkasnya sendiri. Ini berguna untuk memberikan pengaturan kepada rekan atau agar tidak perlu mengetik ulang.",
            ]},
            {"titulo": "Pengundian dan alat lainnya", "paragrafos": [
                "Setelah penjualan ditutup, gunakan halaman {sorteio:pengundian}. Masukkan nomor pertama dan terakhir, hapus nomor yang belum terjual, dan gunakan kode publik yang tidak dikendalikan siapa pun. Siapa pun dapat mengulang perhitungan dan memastikan hasilnya.",
                "Ada alat lain di sekitar undian: {calculadora} untuk menentukan harga, {cartaz} untuk mengumumkannya, {precario} untuk lapak makanan, dan {calendario}. Situs ini tersedia dalam {n_linguas} bahasa. Jika Anda lebih mudah belajar dengan gambar, ikuti {tutorial:tutorial langkah demi langkah}.",
            ]},
            {"titulo": "Daftar periksa untuk hari cetak", "paragrafos": ["Sebelum mengirim semuanya ke printer, luangkan lima menit untuk ini:"], "lista": [
                "Izin atau pemberitahuan sudah dipastikan, jika diperlukan.",
                "Tanggal pengundian, hadiah, dan kontak terlihat di tiket.",
                "Pratinjau sudah diperiksa, dengan angka dalam huruf yang benar.",
                "Satu lembar uji sudah dicetak pada 100 % dan diukur dengan penggaris.",
                "Daftar CSV atau lembar kontrol sudah diunduh.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Merancang tiket undian tanpa perangkat lunak",
        "resumo": "Tidak punya Canva? Buat tiket di editor situs: teks, bentuk, potongan, dan nomor. Mulai dari kosong atau contoh, lalu unduh PDF bernomor.",
        "seccoes": [
            {"titulo": "Kapan editor adalah pilihan yang tepat", "paragrafos": [
                "{editor} cocok untuk Anda yang membutuhkan tiket dalam beberapa hari dan tidak ingin mempelajari program desain. Anda bekerja di peramban dengan mouse atau jari, dan hasilnya langsung masuk ke generator sebagai templat Anda.",
                "Jika sudah punya desain Canva yang Anda sukai, Anda tidak perlu editor: ekspor saja ke PDF dan unggah. Jika Anda hanya ingin menulis judul dan hadiah pada tata letak yang sudah jadi, galeri {modelos:templat siap pakai} lebih cepat. Editor berada di antaranya: Anda bebas menempatkan setiap elemen sesuka hati tanpa menginstal apa pun.",
            ]},
            {"titulo": "Mulai dari kosong atau dari contoh", "paragrafos": [
                "Tombol {t:web_editor_modelo} menampilkan tiket lengkap di layar: nama dan tempat perkumpulan, judul, dua hadiah, tanggal pengundian, nomor di posisinya, dan potongan untuk penjual. Itu hanya teks contoh untuk diganti. Untuk sebagian besar undian, lebih mudah mengubah contoh ini daripada mulai dari nol.",
                "Jika lebih suka mulai dari kanvas kosong, bahan yang tersedia tidak banyak, tetapi cukup:",
            ], "lista": [
                "{t:web_editor_texto}, dengan ukuran, warna, huruf tebal, dan perataan.",
                "{t:web_editor_retangulo}, untuk bingkai dan pita warna.",
                "{t:web_editor_linha}, misalnya untuk menandai tempat potongan akan dirobek.",
                "{t:web_editor_numero}, nomor contoh yang akan digantikan oleh generator.",
                "{t:web_editor_imagem}, untuk logo, dalam PNG atau JPG hingga 1 MB.",
            ]},
            {"titulo": "Nomor dan potongan", "paragrafos": [
                "Ada satu aturan yang penting. Nomor 0001 muncul sekali, atau dua kali jika tiket memiliki potongan. Dengan potongan, nomor yang sama tercetak di kedua sisi: satu tetap dipegang penjual, satu lagi ikut pembeli. Pada hari pengundian, inilah yang menyelesaikan keraguan.",
                "Teks lain tidak boleh mengandung urutan seperti 0123, karena generator akan menganggapnya sebagai nomor tiket. Tanggal tidak masalah. Pada nomor telepon, kelompok digit terpisah yang diawali nol, seperti 000 pada “0812 000 123”, akan ditolak: tulis nomornya tanpa spasi.",
            ]},
            {"titulo": "Menata elemen", "paragrafos": [
                "Seret setiap elemen ke tempatnya. Jika ada sesuatu yang tertutup persegi panjang, gunakan {t:web_editor_frente}. Untuk mengulang baris hadiah, gunakan {t:web_editor_duplicar} dan ubah teksnya saja. Jika keliru, ada {t:web_editor_desfazer} dan {t:web_editor_refazer}. Anda juga bisa memilih warna latar, memutar teks 90 derajat (berguna pada potongan yang sempit), dan mengubah ukuran tiket.",
                "Tips praktis: sedikit warna dan huruf besar. Tiket undian dibaca di tangan, sering kali terburu-buru. Buat hadiah utama menonjol, pastikan tanggal mudah dilihat, dan beri ruang di sekitar nomor.",
            ]},
            {"titulo": "Menyerahkan ke generator", "paragrafos": [
                "Jika sudah puas, tekan {t:web_galeria_usar}. Tata letak menjadi templat Anda, angkanya sudah siap, dan tinggal {criar:memilih nomor}. Dari situ alurnya sama seperti undian lain: rentang, awalan jika ingin, tanda potong, pratinjau, dan PDF.",
                "Misalnya sebuah kelas menginginkan 200 tiket. Anda merancang tiket dengan potongan, memilih 1 sampai 200, memeriksa lembar di pratinjau, lalu membuat. Jika 5 tiket muat per lembar, Anda mencetak 40 lembar. Jika 8 muat, Anda mencetak 25 lembar.",
                "Sebelum mencetak semuanya, cetak lembar pertama pada 100 %, potong satu tiket, dan periksa apakah ukurannya pas dan teks kecilnya terbaca. Itulah saatnya kembali ke editor, bukan setelah 40 lembar terlanjur dipotong.",
            ]},
            {"titulo": "Apa yang sebaiknya ditulis di tiket", "paragrafos": [
                "Editor tidak memaksa apa pun, jadi sebaiknya siapkan daftar di samping Anda saat merancang. Pada bagian yang dibawa pembeli, tulis siapa penyelenggaranya, judul undian, harga, hadiah, tanggal, jam, dan tempat pengundian, serta nomornya. Jika izin memiliki nomor, cantumkan juga; tanyakan kepada pemerintah setempat apa yang harus tertera di tiket.",
                "Pada potongan, yang terpenting adalah nomornya dan ruang kosong untuk menulis nama dan kontak pembeli dengan tangan. Buat dua garis panjang untuk itu. Sisakan jarak antara teks dan tepi tiket, agar potongan yang sedikit miring tidak memotong huruf.",
            ]},
            {"titulo": "Menyimpan desain untuk nanti", "paragrafos": [
                "Jika layanan mengizinkan, tombol {t:web_editor_partilhar} menyalin tautan ke desain Anda. Tautan itu disimpan selama 90 hari, tanpa gambar, dan siapa pun yang memilikinya dapat membukanya, jadi jangan tulis data pribadi di sana. Ini cara yang baik untuk meminta rekan memeriksa teksnya.",
                "Jika jumlah cetakannya besar, baca juga {graficas:panduan cetak di percetakan}: beberapa pemeriksaan margin dan pemotongan dapat menghindari cetak ulang.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Templat tiket undian siap pakai, tanpa Canva",
        "resumo": "Ada {desenhos} desain tiket undian dengan potongan di generator. Pilih satu, isi judul, hadiah, dan tanggal, lalu dapatkan PDF bernomor siap cetak.",
        "seccoes": [
            {"titulo": "Desain jadi, tidak ada yang perlu diekspor", "paragrafos": [
                "Membuat tiket dari nol memakan waktu, dan membuat potongan yang pas memakan waktu lebih lama lagi. Karena itu generator menyediakan {desenhos} desain asli, lengkap dengan potongan dan nomor di tempat yang benar. Anda tidak memerlukan Canva, PDF yang diekspor, ataupun berkas angka: galeri yang mengurus semuanya.",
                "Ada desain untuk Natal, Paskah, karnaval, pesta musim panas, dan panen, ada yang untuk sekolah, pemadam kebakaran, dan sepak bola, serta beberapa desain yang lebih netral, seperti Gala atau Minimalista. Semuanya bisa Anda lihat di halaman {modelos:templat undian}.",
            ]},
            {"titulo": "Buka galeri dan pilih", "paragrafos": [
                "Di {criar:generator untuk membuat undian}, tekan {t:web_galeria}. Telusuri desainnya dan pilih yang sesuai dengan acara. Pikirkan juga printer Anda: latar terang menghemat tinta, dan untuk cetak hitam-putih, desain dengan kontras tinggi lebih terlihat jelas.",
            ]},
            {"titulo": "Isi data Anda", "paragrafos": ["Setiap desain hanya memerlukan beberapa hal:"], "lista": [
                "{t:web_galeria_titulo}: misalnya “Undian Natal”.",
                "{t:web_galeria_organizacao}: perkumpulan, kelas, atau paroki.",
                "{t:web_galeria_premios}: 3 sampai 10 kotak, tergantung pilihan di {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: dipilih dari kalender atau ditulis dengan tangan.",
                "Harga tiket dan nomor izin, jika ingin dicetak.",
            ]},
            {"titulo": "Tanggal, hadiah, dan huruf", "paragrafos": [
                "Tanggal bisa ditampilkan dalam format bahasa Anda, dengan kata pengantar seperti “Pengundian pada”. Semua hadiah memakai ukuran huruf yang sama, yang mengecil ketika jumlahnya banyak atau teksnya panjang, jadi tulislah singkat: “Parsel Natal” lebih mudah dibaca daripada satu kalimat penuh. Teks boleh memakai aksara Latin, Yunani, atau Sirilik, dan juga Mandarin, Jepang, atau Korea. Untuk bahasa Hindi, Arab, atau Ibrani, muncul peringatan, karena desainnya tidak memiliki huruf-huruf tersebut.",
                "Nomor izin bersifat opsional dan dicetak kecil. Situs tidak memeriksanya: tanyakan kepada pemerintah setempat apa yang harus tercantum pada tiket.",
            ]},
            {"titulo": "Berapa tiket per lembar", "paragrafos": [
                "Di {t:web_galeria_tamanho} ada tiga pilihan. Dengan 5 per lembar A4, setiap tiket berukuran sekitar 189 × 54 mm, cukup lega untuk menulis nama dan nomor telepon di tiket. Dengan 8, ukurannya sekitar 98 × 70 mm, dan dengan 10 sekitar 98 × 56 mm, sehingga lebih hemat kertas.",
                "Untuk 500 tiket: 5 per lembar menghasilkan 100 lembar, 8 per lembar 63 lembar, dan 10 per lembar 50 lembar. Untuk undian kecil, perbedaannya tidak terlalu berarti; untuk undian besar, perlu dipertimbangkan.",
                "Satu hal jika Anda memilih 8 per lembar: jumlah nomor maksimum per berkas harus kelipatan 8, dan nilai yang biasa dipakai, 300, bukan kelipatan 8. Situs akan memperingatkan dan menyarankan 296.",
            ]},
            {"titulo": "Dari desain ke PDF", "paragrafos": [
                "Periksa pratinjau dan, jika sudah benar, tekan {t:web_galeria_usar}. Desain akan menjadi tiket Anda, sama seperti jika Anda mengunggah PDF sendiri. Lalu pilih {t:de} dan {t:ate}, awalan jika Anda menjual per buku, {t:web_marcas} jika Anda memotong dengan tangan, nama berkas, dan {t:gerar}.",
                "Jika kolom teks dibiarkan kosong, situs akan menanyakan apakah Anda ingin memakai teks contoh. Bacalah pertanyaan itu dengan saksama: tidak ada yang ingin mencetak 500 tiket dengan hadiah rekaan.",
                "Saat mencetak, pilih “Ukuran sebenarnya” atau 100 %. Untuk tiket yang akan disimpan di saku, kertas 160 g/m² lebih awet daripada kertas biasa; periksa apa yang diterima printer Anda.",
            ]},
            {"titulo": "Contoh dari awal sampai akhir", "paragrafos": [
                "Panitia pesta lingkungan ingin menjual 400 tiket seharga Rp 10.000, dengan parsel, daging asap, dan sebotol sirup sebagai hadiah. Mereka membuka galeri, memilih Arraial, mengisi judul dan nama panitia, ketiga hadiah, tanggal hari terakhir pesta, dan harganya. Mereka memilih 5 tiket per lembar.",
                "Setelah memakai desain itu, mereka meminta nomor 1 sampai 400, mengaktifkan tanda potong, dan memberi nama berkas “Arraial”. Keluarlah 80 lembar dalam dua PDF, yang pertama berisi 300 nomor dan yang kedua 100 nomor, dalam satu ZIP. Mereka mencetak, memotong satu lembar setiap kali, dan membagikan buku berisi 20 tiket kepada setiap penjual, sambil mencatat di lembar kontrol siapa memegang buku yang mana.",
            ]},
            {"titulo": "Jika galeri belum cukup", "paragrafos": [
                "Desain siap pakai memungkinkan Anda mengubah teks, warna nomor, dan menambahkan logo, tetapi tidak memindahkan elemen. Jika Anda membutuhkan itu, gunakan {editor} untuk membuat desain sendiri, atau buat di program favorit Anda lalu unggah PDF-nya.",
                "Setelah tiket siap, {cartaz} dengan hadiah dan tanggal yang sama akan membantu penjualannya.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Memberi nomor ribuan tiket tanpa menyalin halaman",
        "resumo": "Cara memberi nomor 5.000 tiket atau lebih: berkas terpisah, jumlah lembar, seri untuk penjual, pemotongan, pemantauan penjualan, dan percetakan.",
        "seccoes": [
            {"titulo": "Masalah undian besar", "paragrafos": [
                "Dengan lima puluh tiket, nomor masih bisa ditulis dengan tangan. Dengan 5.000, menggandakan halaman di program desain dan mengubah nomor satu per satu memakan waktu berjam-jam, dan satu kelengahan saja sudah cukup untuk menghasilkan dua tiket yang sama. Pada hari pengundian, dua pemilik untuk satu nomor adalah hal terburuk yang bisa terjadi.",
                "Generator bekerja sebaliknya: ia menggambar tiket sekali dan menulis setiap nomor di tempatnya. Ia memproses hingga {max_numeros} nomor per permintaan.",
            ]},
            {"titulo": "Menyiapkan permintaan", "paragrafos": [
                "Di {criar:generator untuk membuat undian}, unggah templat dalam format PDF dan berkas angka, atau pilih desain dari galeri. Lalu tulis 1 pada {t:de} dan 5000 pada {t:ate}. Periksa {t:algarismos}: dengan 4, tiket pertama tertulis 0001 dan yang terakhir 5000. Jika Anda ingin lima digit di setiap tiket, tulis 5.",
                "Sebelum membuat, ringkasan di bawah kolom menunjukkan berapa nomor, PDF, dan lembar yang akan dihasilkan. Di situlah tempat untuk menangkap angka nol yang kelebihan.",
            ]},
            {"titulo": "Berapa lembar dan berapa berkas", "paragrafos": [
                "Jumlah lembar bergantung pada berapa tiket yang muat di setiap lembar. Untuk 5.000 tiket:",
            ], "lista": [
                "5 per lembar: 1.000 lembar.",
                "8 per lembar: 625 lembar.",
                "10 per lembar: 500 lembar.",
            ]},
            {"titulo": "Mengapa menghasilkan beberapa PDF", "paragrafos": [
                "Secara default, {t:modo_varios} dipilih, dengan maksimum 300 nomor per berkas. Dengan 5.000 tiket dan 5 per lembar, dihasilkan 17 berkas: enam belas berisi 300 nomor dan satu terakhir berisi 200 nomor terakhir, dari 4801 sampai 5000. Penomoran berlanjut dari satu berkas ke berkas berikutnya, dan semuanya diunduh dalam satu ZIP.",
                "Berkas kecil itu praktis: berikan satu kepada setiap relawan, cetak ulang hanya yang macet di printer, dan buka masing-masing tanpa menunggu. Jika percetakan lebih suka satu dokumen, pilih {t:modo_unico}. Maksimum per berkas harus kelipatan tiket per lembar; jika tidak, situs akan memberi tahu dan menyarankan nilai.",
                "Soal waktu: dalam pengukuran kami dengan hosting yang sekarang, 5.000 nomor siap dalam sekitar sepuluh detik. Bisa lebih lama, karena server hanya menjalankan satu pembuatan dalam satu waktu dan mungkin ada orang lain yang mengantre di depan Anda.",
            ]},
            {"titulo": "Seri untuk beberapa penjual", "paragrafos": [
                "Di {t:web_prefixos}, tulis misalnya A-, B-, C-. Setiap seri mengulang rentang dan memiliki PDF sendiri: A-0001, B-0001, C-0001. Perhatikan hitungannya: tiga seri dari 1 sampai 1000 berarti 3.000 tiket. Awalan boleh berisi huruf, spasi, titik, tanda hubung, dan garis miring, hingga 6 karakter, tanpa angka.",
                "Jika Anda lebih suka penomoran berurutan, jangan pakai awalan dan bagikan rentang: 1 sampai 100 untuk satu orang, 101 sampai 200 untuk yang berikutnya. Pengundian akan lebih mudah setelah itu.",
            ]},
            {"titulo": "Memotong tanpa tertukar", "paragrafos": [
                "Aktifkan {t:web_marcas} jika templat Anda hanya satu tiket: generator akan merenggangkan tiket dan menggambar garis pendek di margin untuk mesin potong. Dibutuhkan margin minimal 3 mm.",
                "Nomor mengikuti urutan baca setiap lembar: lembar pertama berisi 0001 sampai 0005, lembar kedua 0006 sampai 0010. Jika Anda memotong satu tumpukan penuh sekaligus, setiap tumpukan akan berisi nomor yang berselang lima. Untuk mendapatkan buku berurutan, potonglah satu lembar setiap kali, atau sediakan waktu untuk menyusun kembali tumpukannya.",
            ]},
            {"titulo": "Satu lembar uji menghemat satu rim kertas", "paragrafos": [
                "Sebelum mencetak ratusan lembar, cetak yang pertama dan yang terakhir. Ukur satu tiket, potong, baca nomornya di potongan dan di bagian utama, dan periksa apakah printer memotong sesuatu di dekat tepi. Pastikan juga bahwa berkas terakhir berakhir pada nomor yang Anda minta.",
                "Simpan ZIP sampai hari pengundian. Jika satu tumpukan basah atau hilang, cetak ulang saja berkas untuk rentang itu, tanpa membuat ulang semuanya dan tanpa menghasilkan nomor ganda.",
            ]},
            {"titulo": "Memantau dan menyerahkan ke percetakan", "paragrafos": [
                "Unduh daftarnya dengan {t:web_exportar_csv} dan {t:web_folha_controlo}, yang memuat 36 tiket per halaman. Dengan seri dan nomor yang dilewati, keduanya mengikuti permintaan yang sama.",
                "Jika untuk percetakan, tombol {t:web_ficha_descarregar} membuat ringkasan pesanan untuk diisi dan dikirim bersama PDF. Penomorannya sudah disertakan: beri tahu mereka agar tidak menomori ulang. Minta contoh cetak dan pastikan mereka mencetak pada 100 %.",
                "Bagi yang membuat banyak set dari program sendiri, tersedia {api:API publik}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Undian dengan logo dan warna perkumpulan Anda",
        "resumo": "Pasang logo di setiap tiket, ubah warna nomor, dan bedakan seri dengan warna. Bisa dipakai dengan templat dari Canva, galeri, atau editor.",
        "seccoes": [
            {"titulo": "Mengapa ini bermanfaat", "paragrafos": [
                "Di kota kecil, tiga undian bisa beredar dalam minggu yang sama. Tiket dengan lambang perkumpulan dan warna khasnya dikenali sebelum orang membaca nomornya, dan itu membuat pembeli lebih percaya.",
                "Anda tidak perlu membuat ulang desain untuk ini. Generator menaruh warna dan logo di atas templat yang sudah Anda punya, tanpa memindahkan posisi nomor. Templatnya bisa berasal dari Canva, galeri, atau {editor}.",
            ]},
            {"titulo": "Warna nomor", "paragrafos": [
                "Pada langkah nomor ada kolom {t:web_cor_numeros}. Pilih warna, dan semua nomor akan tercetak dengan warna itu sebagai pengganti warna aslinya. Ini bekerja dengan templat apa pun, termasuk lembar yang sudah tersusun.",
                "Pilih warna gelap. Kuning atau oranye muda di atas latar putih sulit dibaca, terutama pada malam hari di acara. Jika warna perkumpulan Anda terang, gunakan di desain dan biarkan nomornya gelap.",
            ]},
            {"titulo": "Logo", "paragrafos": [
                "Kolom {t:web_logotipo} muncul saat templat berupa satu tiket yang diulang pada lembar. Itu berlaku untuk desain galeri, editor, dan banyak templat Canva. Kolom ini menerima PNG atau JPG hingga 2 MB; PNG mempertahankan transparansi, jadi lambang tanpa latar akan tampil lebih baik.",
                "Di {t:web_logo_posicao}, opsi {t:web_precario_auto} mencari tempat yang tidak menutupi nomor; atau Anda bisa memilih sudut. Atur ukurannya di {t:web_logo_tamanho}, antara 10 % dan 40 % tinggi tiket. Logo akan muncul di semua tiket, bukan hanya di yang pertama.",
                "Jika PDF Anda sudah memuat beberapa tiket per halaman, kolomnya tidak muncul. Dalam kasus itu, pasang lambang di desain sebelum mengekspor, atau ekspor satu tiket dan biarkan generator menyusun lembarnya.",
            ]},
            {"titulo": "Satu warna untuk setiap seri", "paragrafos": [
                "Jika Anda menjual buku yang berbeda, tulis awalan di {t:web_prefixos}, misalnya A- dan B-, lalu aktifkan {t:web_cor_serie}. Setiap seri akan memiliki warna sendiri pada awalan dan angkanya. Dalam kasus ini, warna seri mengalahkan warna nomor.",
                "Ini berguna untuk memisahkan tiket dewasa dan anak-anak, dua bagian perkumpulan, atau dua pengundian di hari yang sama. Siapa pun yang berjaga di lapak langsung tahu seri mana yang dipegang potongannya.",
            ]},
            {"titulo": "Periksa sebelum mencetak", "paragrafos": [
                "Tekan {t:previa} setelah setiap perubahan. Pastikan lambang tidak menutupi nomor, harga, atau tanggal. Jika menutupi nomor, situs akan memperingatkan; pindahkan ke sudut lain atau perkecil. Gambar kecil yang diperbesar akan buram di atas kertas, jadi gunakan berkas asli, bukan tangkapan layar dari media sosial.",
                "Jika Anda mencetak hitam-putih, bayangkan hasilnya: dua warna yang berbeda bisa menjadi abu-abu yang sama. Dalam kasus itu, andalkan awalan, bukan warna, untuk membedakan seri.",
            ]},
            {"titulo": "Tiga contoh", "paragrafos": [
                "Sebuah klub sepak bola dengan kaus biru memilih desain terang dari galeri, nomor biru tua, dan lambang di sudut kanan atas. Totalnya 800 tiket, 160 lembar dengan 5 per lembar, semuanya tampil seragam.",
                "Sebuah sekolah menjual tiket untuk pesta dan untuk studi tur akhir. Mereka memakai templat yang sama, awalan F- dan P-, warna per seri, dan logo perkumpulan orang tua. Di lapak tidak ada yang tertukar buku, dan uang setiap kegiatan dihitung terpisah.",
                "Sebuah paroki sudah punya desain di Canva dengan kaca patri gereja. Mereka tidak ingin mengubah apa pun pada desainnya: mereka hanya memilih merah tua untuk nomor, senada dengan judulnya, lalu membuat.",
            ]},
            {"titulo": "Yang tetap tersimpan", "paragrafos": [
                "Logo digunakan untuk membuat dan mengikuti aturan berkas lain dalam sesi: ia keluar dari server dengan {t:limpar} atau setelah {min} menit tanpa aktivitas. Tautan yang disalin membawa warna yang dipilih, tetapi tidak pernah membawa logonya.",
                "Ada juga kotak opsional, {t:web_assinatura}, yang nonaktif secara default. Jika Anda menginginkan tiket yang hanya berisi nama perkumpulan, biarkan begitu.",
                "Untuk mengumumkan undian dengan gambar yang sama, buat {cartaz} dan gunakan lambang juga di sana, agar orang langsung mengenalinya. Setelah itu, {criar:buat tiketnya}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Berapa harga tiketnya? Hitung dulu",
        "resumo": "Hitung pendapatan, keuntungan, dan jumlah tiket yang dibutuhkan untuk menutup biaya sebelum mencetak, dengan contoh dan cadangan untuk tiket tak terjual.",
        "seccoes": [
            {"titulo": "Pertanyaan yang sering terlewat", "paragrafos": [
                "Orang memilih hadiah, berkata “kita jual Rp 20.000”, lalu mencetak tiketnya. Baru di akhir ketahuan bahwa hampir semuanya harus terjual untuk membayar hadiah. {calculadora} menjawab lebih dulu: berapa tiket yang harus terjual agar tidak rugi, dan berapa yang tersisa jika semuanya berjalan lancar.",
                "Semua perhitungan dilakukan di peramban Anda. Tidak ada angka-angka ini yang dikirim ke server, dan Anda dapat memilih mata uangnya.",
            ]},
            {"titulo": "Yang perlu diisi", "paragrafos": [
                "Ada lima kolom:",
            ], "lista": [
                "{t:web_calc_custo_premios}: yang Anda bayarkan untuk hadiah. Hadiah sumbangan dihitung nol.",
                "{t:web_calc_outros_custos}: cetak, kertas, izin, sewa lapak.",
                "{t:web_calc_preco_bilhete}: harga yang Anda rencanakan.",
                "{t:web_calc_n_bilhetes}: berapa tiket yang akan Anda jual.",
                "{t:web_calc_percentagem}: bagian yang Anda perkirakan akan terjual.",
            ]},
            {"titulo": "Contoh dengan angka", "paragrafos": [
                "Sebuah perkumpulan menghabiskan Rp 2.500.000 untuk hadiah dan Rp 500.000 untuk cetak dan izin. Mereka merencanakan 500 tiket seharga Rp 20.000. Biayanya Rp 3.000.000. Jika semuanya terjual, pendapatannya Rp 10.000.000 dan keuntungannya Rp 7.000.000. Hanya 150 tiket yang diperlukan untuk menutup biaya.",
                "Sekarang versi yang lebih hati-hati. Jika 70 % terjual, itu 350 tiket, pendapatan Rp 7.000.000, dan keuntungan Rp 4.000.000. Angka inilah yang sebaiknya dipakai ketika Anda menjanjikan sesuatu, seperti seragam baru atau study tour. Selebihnya adalah bonus.",
            ]},
            {"titulo": "Saat hitungannya tidak pas", "paragrafos": [
                "Ide lain: hadiah Rp 6.000.000, biaya lain Rp 500.000, dan 500 tiket seharga Rp 10.000. Jika semuanya terjual, masuk Rp 5.000.000 dan keluar Rp 6.500.000. Kalkulator akan memberi tahu bahwa ada kerugian, alih-alih membiarkan angka negatif lewat begitu saja. Untuk menutup biaya dibutuhkan 650 tiket, lebih banyak dari yang ada.",
                "Ada tiga jalan keluar: menaikkan harga menjadi Rp 20.000 (325 tiket sudah cukup), menurunkan biaya hadiah, atau meminta toko di sekitar untuk menyumbangkan hadiah. Coba masing-masing; hasilnya berubah selagi Anda mengetik.",
            ]},
            {"titulo": "Memilih harga", "paragrafos": [
                "Harga yang tepat adalah harga yang orang di tempat itu bayar tanpa banyak berpikir. Rp 10.000 cepat laku, tetapi butuh banyak orang. Rp 50.000 membutuhkan hadiah yang terlihat nilainya. Pikirkan juga soal kembalian: harga bulat menghindari kerepotan di lapak.",
                "Untuk jumlah tiket, hitung penjual dan waktu. Sepuluh orang yang masing-masing menjual 40 tiket berarti 400, bukan 2.000. Mencetak berlebihan memakan kertas dan menyisakan lebih banyak nomor tanpa pemilik saat pengundian.",
            ]},
            {"titulo": "Biaya yang sering terlupakan", "paragrafos": [
                "Perhitungan hampir selalu meleset ke bawah. Selain hadiah, pikirkan kertas dan tinta atau tagihan percetakan, izin atau pemberitahuan jika wajib, dan biaya pembayaran apa pun yang Anda gunakan. Jumlahkan semuanya di {t:web_calc_outros_custos}.",
                "Hadiah sumbangan tidak memakan biaya, tetapi sepakati siapa yang menyerahkannya dan sampai kapan. Jika sumbangannya batal, perkumpulanlah yang harus membelinya, jadi hitung sekali lagi dengan jumlah itu.",
                "Bandingkan juga beberapa skenario sebelum memutuskan. Dengan biaya Rp 3.000.000 dari contoh, 500 tiket seharga Rp 10.000 yang terjual 70 % menyisakan Rp 500.000. Pada Rp 20.000 dengan persentase yang sama, sisanya Rp 4.000.000. Jika Anda yakin hanya separuhnya yang terjual pada Rp 20.000, sisanya Rp 2.000.000, tetap empat kali lipat.",
            ]},
            {"titulo": "Setelah menjual: periksa uangnya", "paragrafos": [
                "Di halaman yang sama, bagian {t:web_reconciliar_titulo} membandingkan uang yang diserahkan dengan yang diharapkan. Tulis harganya, berapa tiket yang dijual orang itu, dan berapa yang ia setorkan. Jika ia menjual 40 tiket seharga Rp 20.000, Anda mengharapkan Rp 800.000; jika ia menyetor Rp 760.000, kurangnya Rp 40.000.",
                "Melakukannya penjual demi penjual saat penyerahan menghindarkan Anda dari mencari selisih di akhir, ketika tidak ada yang ingat lagi.",
            ]},
            {"titulo": "Dari kalkulator ke tiket", "paragrafos": [
                "Setelah angkanya masuk akal, tombol membuat tiket membawa Anda ke {criar:generator} dengan rentang yang sudah terisi. Di sana, jika Anda mengisi {t:web_preco_cada}, Anda bisa melihat lagi berapa pendapatan undiannya.",
                "Kalkulator tidak memasukkan pajak dan tidak mengetahui aturan daerah Anda. Untuk undian besar, bicarakan dengan bendahara perkumpulan dan pastikan izinnya.",
                "Simpan angka yang Anda pakai bersama notulen atau catatan keuangan. Tahun depan Anda akan tahu berapa yang sudah dikeluarkan, berapa tiket yang dipasarkan, dan berapa yang benar-benar terjual, dan persentasenya tidak lagi berupa tebakan. Jika tahun pertama Anda menjual 310 dari 500, mulailah tahun kedua dengan 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Kode QR verifikasi di setiap tiket undian",
        "resumo": "Apa yang dikonfirmasi QR generator saat dipindai, apa yang tidak, cara mengaktifkannya, dan cara menghindari keributan di pintu serta saat pengundian.",
        "seccoes": [
            {"titulo": "Apa itu", "paragrafos": [
                "Generator dapat menempatkan kode QR di salah satu sudut setiap tiket. Setiap kode berbeda dan bertanda tangan: ia menggabungkan undian, seri, dan nomornya. Siapa pun yang memindainya dengan kamera ponsel akan membuka halaman sederhana yang menunjukkan kode itu milik undian dan nomor yang mana, serta apakah kodenya sah.",
                "Jika seseorang mengarang nomor atau mengubah isi kode, tanda tangannya tidak cocok lagi dan halaman akan menyatakan bahwa kodenya tidak sah atau telah diubah. Tidak diperlukan aplikasi atau perangkat khusus.",
            ]},
            {"titulo": "Apa yang tidak dikonfirmasi", "paragrafos": [
                "Jelaskan dengan terang kepada semua orang. Halaman itu tidak menyatakan bahwa tiket sudah dibayar atau bahwa tiket itu menang: itu tetap urusan penyelenggara. Tiket yang disalin atau dibuat ulang oleh orang lain akan menunjukkan kode yang sama, jadi QR saja tidak bisa memutuskan siapa yang benar.",
                "Jika ragu, yang memutuskan adalah potongan dan catatan penjualan: siapa yang memegang nomor itu, kapan ia membayar, dan kepada siapa. Kode QR membantu memastikan data tiket, tetapi tidak menggantikan catatan itu.",
            ]},
            {"titulo": "Cara mengaktifkannya", "paragrafos": [
                "Di {criar:generator untuk membuat undian}, pilih templat dan nomor seperti biasa. Jika templat berupa satu tiket yang diulang pada lembar, kotak {t:web_qr} akan muncul di antara pilihan. Centang kotak itu. Di {t:web_qr_posicao}, opsi {t:web_precario_auto} menghindari nomor; Anda juga bisa memilih sudut dan mengubah {t:web_qr_tamanho}. Selalu periksa pratinjau agar kode tidak menutupi bagian penting.",
                "Ada batas tersendiri: hingga {max_qr} nomor per permintaan dengan QR, lebih sedikit daripada {max_numeros} tanpa QR. Jika kotaknya tidak muncul, mungkin templatnya sudah memuat beberapa tiket per halaman, atau opsinya tidak aktif di layanan ini.",
            ]},
            {"titulo": "Kode pengenal undian", "paragrafos": [
                "Saat QR diaktifkan, kolom {t:web_qr_id} terisi delapan karakter. Kode itu muncul di halaman yang dibuka oleh QR dan membedakan undian Anda dari undian lain dengan nama yang sama: banyak undian “Natal”.",
                "Cantumkan kode ini di poster atau media sosial perkumpulan, agar pembeli dapat membandingkan. Jika cocok, itu hanya membuktikan bahwa undiannya sama, bukan bahwa tiketnya asli. Simpan juga untuk diri Anda sendiri: untuk mencetak ulang undian yang sama, gunakan kode pengenal yang sama.",
            ]},
            {"titulo": "Uji sebelum mencetak semuanya", "paragrafos": [
                "Cetak satu lembar pada 100 % dan pindai dua atau tiga kode dengan ponsel yang berbeda. Jika sulit dibaca, perbesar QR atau pindahkan ke area berlatar terang. Kertas mengkilap dan cahaya redup membuat pembacaan sulit.",
                "Pastikan nomor di halaman sama dengan yang tercetak di tiket. Ini hanya butuh satu menit dan bisa menangkap, misalnya, lembar lama yang tercampur dengan yang baru.",
            ]},
            {"titulo": "Cara memakainya pada hari H", "paragrafos": [
                "Di pintu yang ramai, pindai hanya tiket yang menimbulkan pertanyaan, bukan semuanya. Bandingkan tiga hal: nama undian, kode pengenal, dan nomornya. Lalu cari nomor itu di lembar kontrol Anda.",
                "Saat menyerahkan hadiah, minta tiketnya, periksa potongan yang sesuai, dan baru setelah itu QR-nya. Untuk pengundiannya sendiri, ada {sorteio:halaman pengundian}. Jika dua tiket memiliki nomor yang sama, putuskan berdasarkan catatan penjualan, bukan berdasarkan siapa yang lebih dulu menunjukkan kodenya.",
            ]},
            {"titulo": "Mencetak ulang tanpa kekacauan", "paragrafos": [
                "Kadang satu buku hilang, atau printer merusak lembar. Buat ulang hanya rentang yang hilang, dengan nama berkas, awalan, dan kode pengenal yang sama. Dengan begitu, halaman yang dituju kode tetap berkata sama seperti tiket yang sudah dibagikan.",
                "Musnahkan lembar yang rusak. Dua tiket yang sama beredar adalah perselisihan yang ingin dihindari, dengan atau tanpa QR.",
            ]},
            {"titulo": "Apakah Anda benar-benar membutuhkan QR?", "paragrafos": [
                "Untuk undian kelas dengan 100 tiket yang dijual kepada teman sekelas dan keluarga, potongan saja sudah lebih dari cukup. QR lebih masuk akal ketika tiket berpindah tangan banyak orang, dijual kepada orang asing, atau memiliki hadiah bernilai, dan ketika ada yang memeriksanya di pintu.",
                "Jika Anda memakainya, jelaskan kepada penjual apa yang dilakukannya dan apa yang tidak. Satu kalimat cukup: ia mengonfirmasi data tiket, bukan pembayaran. Dengan begitu, tidak ada yang menjanjikan lebih dari itu kepada pembeli.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Pengundian yang bisa diperiksa siapa saja",
        "resumo": "Cara mengundi nomor undian secara dapat diulang: kode publik dari drand, nomor yang tidak terjual, beberapa hadiah, dan tautan untuk memeriksanya.",
        "seccoes": [
            {"titulo": "Mengapa muncul kecurigaan", "paragrafos": [
                "Seseorang mengambil kertas dari kantong, sepupu bendahara menang, dan ada yang tidak percaya. Bahkan ketika semuanya jujur, orang yang tidak hadir tidak punya cara untuk tahu. Solusinya bukan meminta kepercayaan, melainkan mengadakan pengundian yang bisa diulang.",
                "Halaman {sorteio:pengundian} bekerja seperti itu. Hasilnya hanya bergantung pada empat hal: rentang nomor, nomor yang dikecualikan, berapa banyak yang diundi, dan kode publik pengundian. Dengan data yang sama, selalu keluar nomor yang sama, di ponsel mana pun. Perhitungannya dilakukan di peramban.",
            ]},
            {"titulo": "Kode publik pengundian", "paragrafos": [
                "Jika orang bisa memilih kode sesuka hati, ia bisa mencoba beberapa kali sampai keluar yang diinginkannya. Karena itu, kode hanya boleh diketahui setelah penjualan ditutup, dan tidak boleh ada yang bisa mengendalikannya.",
                "Saran kami adalah drand, sumber publik angka acak yang menerbitkan nilai baru pada interval tetap. Tombol {t:web_sorteio_drand} menulis sesuatu yang diawali “drand:”, dengan nomor ronde dan nilainya. Menggunakan tombol ini menghubungkan peramban Anda ke layanan luar, yang menerima alamat IP Anda.",
                "Yang penting adalah mengumumkannya lebih dulu: “pengundian memakai drand pada hari Sabtu pukul 21.00, setelah penjualan ditutup”. Jika Anda mengetik kode dengan tangan, kode itu harus sesuatu yang tidak bisa dikendalikan siapa pun.",
            ]},
            {"titulo": "Langkah demi langkah", "paragrafos": ["Dalam contoh ini, nomor 1 sampai 500 dijual, sebagian tidak terjual, dan ada tiga hadiah."], "lista": [
                "Tulis 1 pada {t:de} dan 500 pada {t:ate}.",
                "Di {t:web_sorteio_quantos}, tulis 3.",
                "Di {t:web_saltar}, tulis nomor yang tidak terjual, misalnya 13, 100-110.",
                "Tunjukkan daftar ini kepada para peserta sebelum mendapatkan kodenya.",
                "Pada waktu yang diumumkan, tekan {t:web_sorteio_drand}.",
                "Tekan {t:web_sorteio_sortear} dan bacakan nomornya sesuai urutan keluarnya.",
            ]},
            {"titulo": "Satu hadiah setiap kali", "paragrafos": [
                "Jika Anda ingin membangun ketegangan dan mengundi setiap hadiah pada waktu yang berbeda, aktifkan {t:web_sorteio_premios}. Setiap hadiah akan punya kodenya sendiri dan diperiksa terpisah. Tombol {t:web_sorteio_ler_voz} membacakan nomornya dengan lantang, yang membantu di ruangan yang bising.",
                "Jika undiannya memiliki seri, seperti A- dan B-, sepakati lebih dulu apakah ada pengundian per seri. Halaman ini mengundi nomor, bukan huruf.",
            ]},
            {"titulo": "Contoh pengumuman", "paragrafos": [
                "Pasang di poster dan media sosial kalimat seperti ini: “Penjualan hingga Sabtu pukul 20.00. Pengundian pukul 21.00 di sekretariat, dengan kode drand yang diambil pada saat itu. Nomor yang tidak terjual tidak ikut, dan daftarnya diumumkan sebelumnya.” Semuanya sudah disepakati sebelum ada pemenang, dan itulah yang memberi bobot pada hasilnya.",
            ]},
            {"titulo": "Yang tidak dilakukan pengundian ini", "paragrafos": [
                "Halaman yang mengundi nomor tidak memberi keabsahan hukum pada undian dan tidak menggantikan izin. Izin dikeluarkan oleh pemerintah setempat, yang mungkin mensyaratkan metode pengundian lain atau kehadiran saksi. Sepakati metodenya dengan mereka sebelum menjual.",
                "Halaman itu juga tidak tahu siapa membeli apa. Nomor masuk, nomor keluar. Daftar siapa yang sudah membayar tetap milik Anda, di lembar kontrol atau di CSV. Sebelum menyerahkan hadiah, cocokkan potongan dengan nomornya.",
            ]},
            {"titulo": "Membagikan dan memeriksa", "paragrafos": [
                "Setelah mengundi, salin atau bagikan tautannya dengan {t:web_sorteio_partilhar}. Siapa pun yang membukanya akan melihat data dan hasil yang sama, meskipun tidak hadir di ruangan. Publikasikan juga rentangnya, daftar nomor yang dikecualikan, dan kodenya.",
                "Siapa pun yang ingin lebih jauh dapat memastikan nilai ronde itu di drand dan mengulang perhitungan dengan metode yang dijelaskan di halaman itu sendiri, tanpa bergantung pada situs ini.",
                "Untuk acara seremonial, Anda juga bisa mengunduh {t:web_cartao_titulo}, yang memuat hadiah dan nomor pemenang, untuk ditampilkan di panggung.",
            ]},
            {"titulo": "Apa yang dikatakan di ruangan", "paragrafos": [
                "Jelaskan pengundian dalam tiga kalimat sebelum menekan tombol: ini nomor-nomor yang terjual, kodenya berasal dari sumber yang tidak dikendalikan siapa pun di panitia, dan siapa saja bisa mengulang pengundian di rumah dengan tautannya. Setelah itu, tampilkan layar atau perlihatkan ponsel Anda kepada orang di sekitar.",
                "Jangan mengulang pengundian hanya karena pemenangnya tidak hadir. Yang sudah keluar tetap berlaku. Tulis dalam aturan, sebelum menjual, apa yang terjadi pada hadiah yang tidak diambil dan sampai kapan bisa diambil. Belum punya tiket? {criar:Buat di sini}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Generator undian tanpa akun: apa yang tersimpan",
        "resumo": "Tanpa pendaftaran dan tanpa kata sandi. Ketahui apa yang terjadi pada templat, PDF, dan data di peramban Anda, serta cara menghapus semuanya setelah selesai.",
        "seccoes": [
            {"titulo": "Tanpa pendaftaran", "paragrafos": [
                "Untuk membuat tiket undian, seharusnya tidak perlu memberikan alamat surel. Generator ini tidak punya akun maupun kata sandi: Anda membuka halaman, mengunggah berkas, memilih nomor, dan mengunduh. Sekolah, perkumpulan, atau percetakan menggunakannya dengan cara yang sama.",
                "Tanpa akun, ada konsekuensi yang perlu diketahui: situs tidak menyimpan arsip atas nama Anda. PDF yang Anda unduh adalah salinan Anda. Simpanlah.",
            ]},
            {"titulo": "Apa yang terjadi pada berkas Anda", "paragrafos": [
                "Templat dan angka masuk ke sesi sementara di server, karena di sanalah PDF dibuat. Berkas itu dihapus setelah {min} menit tanpa aktivitas, atau segera setelah Anda menekan {t:limpar}. Situs akan memberi tahu jika sesi hampir berakhir dan membiarkan Anda melanjutkan.",
                "Jika Anda menutup halaman secara tidak sengaja dan kembali sebentar kemudian di peramban yang sama, sesi mungkin dapat dilanjutkan. Setelah batas waktunya lewat, unggah berkasnya lagi.",
            ]},
            {"titulo": "Hapus semua", "paragrafos": [
                "Tombol {t:limpar} menghapus templat, angka, dan berkas yang dibuat, lalu mengatur ulang kolom. Tombol ini juga menghapus salinan angka yang disimpan di peramban. Gunakan saat bekerja di komputer bersama, seperti di balai warga, perpustakaan, atau sekolah.",
                "Unduh PDF Anda lebih dulu. Setelah dihapus, berkasnya tidak bisa dipulihkan.",
            ]},
            {"titulo": "Yang tetap ada di peramban Anda", "paragrafos": [
                "Agar Anda tidak perlu mengulang pekerjaan, peramban mengingat bahasa, tema, dan nilai formulir terakhir, serta dapat menyimpan berkas angka. Tidak ada yang masuk ke akun.",
                "Jika Anda menekan {t:web_guardados_guardar}, templat, angka, dan opsi disimpan dengan sebuah nama di bagian {t:web_guardados_titulo}, hanya di peramban itu. Untuk memindahkannya ke perangkat lain, Anda bisa meminta kode: yang ikut hanya nama dan opsinya, tidak pernah berkasnya, dan kodenya berlaku 90 hari.",
                "Ada dua jenis tautan yang juga menyimpan sesuatu. {t:web_copiar_ligacao} memasukkan nomor dan opsi ke dalam alamat itu sendiri. Membagikan desain dari {editor}, jika tersedia, menyimpannya selama 90 hari tanpa gambar.",
            ]},
            {"titulo": "Apa yang dicatat situs", "paragrafos": [
                "Untuk mengetahui apakah layanan ini dipakai, dicatat hitungan: kunjungan, pembuatan, unduhan, bahasa, tema, jenis layar, dan kode negara. Kebijakan privasi menyatakan bahwa alamat IP, nama berkas, dan isinya tidak disimpan. Alamat IP digunakan sebentar di memori untuk membatasi permintaan dan menghentikan penyalahgunaan, dan penyedia hosting dapat mencatatnya di log teknisnya.",
                "{privacidade:kebijakan privasi} adalah teks yang berlaku. Bacalah, terutama jika Anda mewakili sekolah atau lembaga dengan aturan data sendiri.",
                "Di artikel blog, gambar video berasal dari situs ini. Pemutar YouTube baru terbuka setelah Anda mengkliknya, dan sejak itu peramban Anda berkomunikasi dengan YouTube.",
            ]},
            {"titulo": "Bekerja bersama orang lain", "paragrafos": [
                "Tanpa akun, berbagi dilakukan dengan berkas. Orang yang menyiapkan undian mengirim PDF kepada yang mencetak, dan daftar CSV kepada yang mencatat penjualan. Agar orang lain bisa mengulang pekerjaan, kirimkan templat, berkas angka, dan tautan yang disalin, yang memuat nomor dan opsi.",
                "Setiap tab peramban memiliki sesinya sendiri, jadi Anda bisa menyiapkan dua undian berbeda secara berdampingan tanpa saling menimpa.",
            ]},
            {"titulo": "Batasannya", "paragrafos": [
                "Gratis dan tanpa akun tidak berarti tanpa batas. Setiap berkas boleh berukuran hingga {upload_mb} MB, setiap permintaan hingga {max_numeros} nomor, ada batas jumlah permintaan per menit, dan server hanya menjalankan satu pembuatan dalam satu waktu. Untuk penggunaan undian yang wajar, Anda hampir tidak akan merasakannya.",
                "Jika Anda khawatir dengan data pembeli, perlu diketahui bahwa generator tidak memintanya. Daftar nama dan kontak adalah milik Anda: ia tersimpan di CSV atau di atas kertas. Tanganilah dengan hati-hati, kumpulkan hanya yang perlu, dan musnahkan jika sudah tidak diperlukan.",
                "Jika sudah siap, {criar:mulai dari sini}. Jika ada pertanyaan, tersedia {faq:pertanyaan umum}.",
            ]},
            {"titulo": "Rutinitas untuk komputer bersama", "paragrafos": [
                "Di sekretariat perkumpulan, komputer yang sama dipakai banyak orang. Rutinitas singkat mencegah pekerjaan satu orang muncul di pekerjaan orang berikutnya:",
            ], "lista": [
                "Buat PDF dan unduh ZIP-nya.",
                "Salin berkas ke flashdisk atau kirimkan kepada orang yang akan mencetak.",
                "Tekan {t:limpar}.",
                "Hapus ZIP dari folder unduhan, karena itu milik komputer, bukan milik situs.",
            ]},
        ],
    },
}
