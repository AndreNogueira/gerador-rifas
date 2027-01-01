"""Ketentuan, privasi dan kontak dalam bahasa Indonesia: terjemahan `pt.py` (halaman, bagian, paragraf dan {penanda} yang sama). Belum ditinjau penutur asli; versi Portugis yang berlaku."""
FRASES = {
    "responsavel_com": "Layanan ini dikelola oleh {nome}.",
    "responsavel_sem": "Layanan ini dikelola oleh pembuatnya, orang yang menyediakannya secara daring.",
    "contacto_com": "Anda dapat menghubungi kami di {email}.",
    "contacto_sem": "Saat ini belum ada kontak publik.",
    "contacto_pagina_com": "Untuk pertanyaan, kesalahan atau saran, tulis ke {email}. Anda mewakili perkumpulan, pemerintah daerah, atau percetakan? Silakan tulis kepada kami juga.",
    "contacto_pagina_sem": "Saat ini belum ada kontak publik. Anda bisa meninggalkan komentar di situs; komentar bersifat publik, jadi jangan menulis data kontak di sana.",
    "atualizado": "1 Januari 2027",
}

AVISO = ("Versi sementara, yang masih perlu ditinjau dengan dukungan hukum. Jika ada yang di sini berbeda dari yang dilakukan layanan, mohon beri tahu kami agar kami perbaiki. "
         "Ini adalah terjemahan tanpa tinjauan penutur asli: jika versinya berbeda, versi Portugis yang berlaku.")

TEXTOS = {
    "termos": {
        "titulo": "Ketentuan penggunaan",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Layanan apa ini",
             "paragrafos": ["Pembuat Undian membuat tiket bernomor dan bahan lain untuk pesta dan penggalangan dana, seperti daftar harga, voucer, label, poster dan kalender. Ada juga halaman untuk mengundi nomor. Layanan ini tidak menjual tiket, tidak menerima uang undian dan tidak menyimpan daftar peserta. Pengundian itu sendiri tidak bernilai hukum.",
                            "{responsavel}"]},
            {"titulo": "Penyelenggara undian bertanggung jawab atasnya",
             "paragrafos": ["Undian, tombola dan pengundian tunduk pada aturan hukum (misalnya izin dari pemerintah daerah dan aturan untuk organisasi) yang berbeda-beda "
                            "menurut kasusnya. Penyelenggara undian bertanggung jawab sepenuhnya untuk mematuhi hukum, menagih pembayaran dan menyerahkan hadiah. "
                            "Layanan ini tidak memberikan nasihat hukum."]},
            {"titulo": "Penggunaan yang diizinkan",
             "paragrafos": ["Layanan ini gratis dan untuk penggunaan yang wajar. Layanan tidak boleh dipakai untuk membuat tiket penipuan atau membebani server: ada batas ukuran berkas, "
                            "jumlah nomor per permintaan ({max_numeros}) dan permintaan per menit, serta hanya satu pembuatan dalam satu waktu."]},
            {"titulo": "Berkas Anda",
             "paragrafos": ["Templat dan angka hanya dipakai untuk membuat tiket Anda dan dihapus dari server setelah {validade} menit tanpa aktivitas, "
                            "atau saat Anda menekan “Bersihkan semua”. Kami tidak memakainya untuk hal lain. Berkas tetap milik Anda: Anda hanya perlu memiliki hak untuk memakai apa yang Anda unggah "
                            "(gambar, font, logo)."]},
            {"titulo": "Tanpa jaminan",
             "paragrafos": ["Layanan ini disediakan “apa adanya”, tanpa jaminan selalu tersedia atau bebas kesalahan. Selalu periksa PDF sebelum mencetak (layanan "
                            "memverifikasi nomor yang dibuat, tetapi pemeriksaan akhir ada pada Anda). Sejauh diizinkan hukum, kami tidak bertanggung jawab atas kerugian yang terkait dengan penggunaan layanan."]},
            {"titulo": "Perubahan",
             "paragrafos": ["Ketentuan ini dapat berubah; tanggal pembaruan terakhir adalah {atualizado}. Jika layanan ini suatu saat berbayar, hal itu akan dinyatakan dengan jelas sebelum ada penagihan."]},
            {"titulo": "Kontak", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Kebijakan privasi",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Ringkasan",
             "paragrafos": ["Tidak ada akun, tidak ada iklan dan tidak ada alat pelacak pihak ketiga. Berkas Anda dihapus dari server dalam {validade} menit. "
                            "Statistik penggunaan hanya berupa angka agregat."]},
            {"titulo": "Data apa yang kami proses",
             "paragrafos": ["Berkas yang Anda unggah (templat dan angka) hanya diproses untuk membuat tiket, berada di folder sementara di server dan dihapus "
                            "setelah {validade} menit tanpa aktivitas atau saat Anda menekan “Bersihkan semua”."
                            " Teks yang Anda tulis untuk tiket, seperti yang di baliknya, hanya dipakai untuk membuat PDF dan dihapus bersamanya; teks itu tidak masuk statistik atau log, dan teks di balik tiket juga tidak ikut dalam kode untuk perangkat lain."
                            " Jika Anda menaruh teks berbeda di setiap tiket (misalnya nama tamu), kolom yang dipilih dikirim ke server hanya untuk membuat pratinjau dan PDF. Kolom itu diproses di memori dan tidak disimpan setelah Anda menerima hasilnya: tidak di disk, log, statistik, maupun pesan kesalahan.",
                            "Untuk mengetahui bagaimana layanan dipakai, kami mencatat hitungan: berapa kunjungan, pembuatan dan unduhan, bahasa dan tema yang dipilih serta jenis layar. "
                            "Kami juga mencatat negara kunjungan (hanya kodenya, misalnya «PT»), yang disimpulkan jaringan hosting dari alamat IP; IP itu sendiri tidak kami simpan. Kami tidak pernah mencatat alamat IP, nama berkas, isi berkas atau identitas lengkap browser.",
                            "Alamat IP hanya dipakai di memori, sesaat, untuk membatasi jumlah permintaan per menit, dan tidak kami simpan. Penyedia hosting "
                            "(Render, di Frankfurt, Uni Eropa) dapat mencatat alamat IP dalam log teknisnya.",
                            "Untuk tanda nama, sertifikat, dan kartu meja, daftar nama dan teks dikirim ke server hanya untuk membuat PDF dan tidak disimpan. Hitungan hanya mencatat desain yang dipilih dan kira-kira berapa nama (dalam rentang)."]},
            {"titulo": "Di browser Anda",
             "paragrafos": ["Kami menyimpan preferensi Anda di browser (penyimpanan lokal): bahasa, tema visual, mode terang atau gelap, dan nilai formulir terakhir. Agar Anda tidak "
                            "mengulang pekerjaan dari tahun ke tahun, berkas angka juga dapat disimpan di browser Anda (tidak pernah di server kami); “Bersihkan semua” menghapusnya. "
                            "Kami tidak memakai cookie iklan atau pelacakan.",
                            "Undian yang Anda buat di halaman undian (tanggal, judul, nomor yang diundi, dan tautan) disimpan dalam daftar di browser Anda, hanya di perangkat ini dan tanpa nama pembeli; Anda dapat menghapus satu per satu atau semuanya di halaman tersebut.",
                            "Video blog ada di YouTube, milik Google. Pemutar video hanya terbuka saat Anda mengkliknya; sejak itu, YouTube menerima alamat IP Anda dan berlaku aturan privasinya sendiri."]},
            {"titulo": '“Simpanan saya”',
             "paragrafos": ['Tombol “Simpan untuk lain kali” menyimpan template, angka, dan opsi, dengan nama pilihan Anda, hanya di browser Anda sendiri; tidak pernah sampai ke server kami, dan Anda dapat menghapusnya kapan saja di jendela yang sama.',
                            'Jika Anda meminta kode untuk memakai simpanan yang sama di perangkat lain, hanya opsi dan nama yang Anda berikan (bukan berkas) yang tersimpan di server, selama 90 hari; setelah itu kode berhenti berfungsi dengan sendirinya.']},
            {"titulo": "Dasar hukum dan retensi",
             "paragrafos": ["Kami memproses data ini berdasarkan kepentingan sah kami untuk menyediakan layanan dan menjaganya tetap aman (GDPR, Pasal 6(1)(f)). "
                            "Berkas hanya bertahan beberapa menit; hitungan agregat tidak mengidentifikasi siapa pun."]},
            {"titulo": "Papan nomor",
             "paragrafos": ["Di halaman “Papan nomor”, nomor terisi, nama yang Anda tulis, dan nama undian hanya disimpan di browser Anda (penyimpanan lokal), sampai Anda menekan “Hapus semua” atau menghapus data situs ini; sebagian browser menghapusnya sendiri setelah lama tidak ada kunjungan. Kami tidak mengirimnya ke server kami dan tidak memasukkannya ke statistik.",
                            "Nama hanya keluar dari halaman saat Anda membawanya: dalam berkas atau daftar yang Anda simpan, atau dalam gambar, jika Anda memilih menampilkannya. Hanya nomor yang masuk ke undian. Ini data orang lain: penyelenggara undian bertanggung jawab menyimpannya hanya selama diperlukan dan memperlihatkannya hanya kepada yang berhak."]},
            {"titulo": "Kartu bingo",
             "paragrafos": ["Di halaman “Kartu bingo”, kata-kata dan nama acara dikirim ke server hanya untuk membuat PDF dan tidak disimpan di sana. Hitungan hanya memuat jenis bingo dan kira-kira berapa kartunya (rentang). Pilihan Anda, kata-kata, dan yang sudah keluar tetap ada di browser Anda (penyimpanan lokal), agar permainan tidak hilang, sampai Anda menekan “Mulai ulang” atau menghapus data situs ini."]},
            {"titulo": "Daftar untuk acara",
             "paragrafos": ["Pada daftar acara (daftar hadir, tugas, dan siapa membawa apa), yang Anda tulis dikirim ke server hanya untuk membuat PDF dan tidak disimpan. Hitungan hanya mencatat daftar yang dipilih dan apakah kosong."]},
            {"titulo": "Denah meja",
             "paragrafos": ["Di halaman “Denah meja”, nama yang Anda tempel, nama acara, dan meja hanya disimpan di peramban Anda (penyimpanan lokal), sampai Anda menekan “Hapus semua” atau menghapus data situs ini. Kami tidak mengirimnya ke server kami dan tidak memasukkannya ke statistik. Nama hanya keluar dari sana jika Anda mencetaknya. Itu data orang lain: simpan hanya selama diperlukan."]},
            {"titulo": "Hak Anda",
             "paragrafos": ["Anda berhak atas akses, perbaikan, penghapusan dan keberatan, serta mengajukan pengaduan ke otoritas perlindungan data Anda (di Portugal, "
                            "CNPD, cnpd.pt). Karena kami tidak menyimpan data yang mengidentifikasi Anda, dalam praktiknya hanya sedikit yang dapat diakses atau dihapus; jika ragu, hubungi kami."]},
            {"titulo": "Siapa yang bertanggung jawab", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Pembaruan", "paragrafos": ["Terakhir diperbarui: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Kontak",
        "aviso": "",
        "seccoes": [
            {"titulo": "Hubungi kami",
             "paragrafos": ["{contacto_pagina}",
                            "Jika Anda menemukan kesalahan, beri tahu kami apa yang Anda lakukan dan apa yang Anda harapkan; jangan kirim templat Anda jika berisi data pribadi."]},
        ],
    },
}

ANUNCIOS = {
    "resumo": "Tidak ada akun. Situs ini menampilkan iklan Google (AdSense), yang dapat memakai cookie; selain itu, kami tidak memakai alat pelacak pihak ketiga.",
    "cookies": "Satu-satunya cookie iklan adalah cookie dari iklan tersebut (lihat “Iklan”).",
    "seccao": {
        "titulo": "Iklan",
        "paragrafos": [
            "Situs ini menampilkan iklan Google (AdSense) untuk membiayai dirinya sendiri. Google dan mitranya dapat memakai cookie dan pengenal untuk menampilkan iklan, yang dipersonalisasi atau tidak, serta mengukur hasilnya; kami tidak menerima data tersebut dan tidak mengaitkannya dengan berkas Anda.",
            "Iklan hanya muncul setelah Anda memilih pada pesan persetujuan yang ditampilkan Google saat Anda membuka situs (wajib di Wilayah Ekonomi Eropa dan Britania Raya); dasar hukum cookie iklan adalah persetujuan Anda (GDPR, Pasal 6(1)(a)), dan Anda dapat meninjau pilihan Anda pada opsi privasi pesan tersebut. Iklan tidak pernah muncul di berkas yang dibuat, di dasbor atau di aplikasi Windows.",
            "Pelajari cara Google menggunakan data di policies.google.com/technologies/partner-sites dan kelola iklan yang dipersonalisasi di adssettings.google.com.",
        ],
    },
}

PARTILHAS = {"titulo": "Desain yang dibagikan", "paragrafos": [
    "Jika Anda menekan “Bagikan lewat tautan” di Editor templat, desain (bentuk, teks dan warna, tanpa gambar) disimpan di server kami, dengan alamat yang sulit ditebak, selama 90 hari setelah akses terakhir, dan siapa pun yang memiliki tautan dapat membukanya. Kami tidak menyimpan alamat IP Anda atau data lain tentang siapa yang membagikan: jangan menulis data pribadi atau rahasia di desain. Desain yang tidak Anda bagikan hanya dikirim ke server untuk membuat templat dan dihapus bersama sesi."]}

OPINIAO = {"titulo": "Komentar dan masalah yang dilaporkan", "paragrafos": [
    "Jika Anda meninggalkan komentar di halaman «Komentar», kami menyimpan teks, tanggal, negara asal pengiriman (misalnya PT, diberikan oleh jaringan hosting; kami tidak menyimpan alamat IP) dan nama yang Anda pilih untuk ditampilkan (tidak ada, jika Anda ingin anonim; jika Anda meminta nama ditampilkan tetapi mengosongkannya, tampil «Pengunjung no. …»). Teks dan nama terlihat oleh semua orang; negara hanya dilihat pengelola situs. Untuk mencegah penyalahgunaan, server menghitung di memori, selama satu jam, berapa komentar yang datang dari setiap alamat, tanpa menyimpannya. Jangan menulis data pribadi di komentar; untuk menghapusnya, hubungi kami (lihat Kontak).",
    "Jika Anda melaporkan masalah, teks yang Anda tulis (dan, jika Anda mencentang opsi itu, versi aplikasi, bahasa, peramban, dan layar) dikirim ke GitHub proyek, tempat teks itu dicatat dan menjadi publik di internet, terlihat oleh siapa saja. Alamat IP Anda tidak dikirim. Jangan menulis data pribadi atau kata sandi.",
]}
