# Changelog (ringkasan dalam bahasa Indonesia)

Ringkasan terjemahan dari `../CHANGELOG.md`: versi, bagian dan butir yang sama, lebih singkat. Teks lengkapnya dalam bahasa Portugis.

## 4.0.0 — 2026-12-19

- Kini Anda dapat [melakukan pengundian](/sorteio), membagikan hasilnya, dan mengunduh kartu pemenang.
- Kini Anda dapat [membuat poster acara](/cartaz) dalam ukuran A4, A3, atau A2.
- Kini Anda dapat [menyusun kalender kegiatan](/calendario-de-atividades) yang siap dicetak.
- Kini Anda dapat [menyimpan templat dan opsi dengan sebuah nama](/criar), di “Simpanan saya”.
- Kini Anda dapat [memilih desain kupon undian dari galeri](/criar) tanpa membuka Canva.

### Baru
- **[Panduan contoh selesai](/exemplo-de-rifa-resolvido)**: halaman baru dengan kasus rekaan yang lengkap dari awal sampai akhir — undian Natal sebuah sekolah, dengan target, harga, jumlah cetak, seri per kelas, tiga minggu penjualan dan pengundian, semuanya dengan angka konkret.
- **[Panduan «undian atau cara lain»](/rifa-ou-outra-forma-de-angariar-fundos)**: halaman baru yang membandingkan undian dengan penjualan kue, crowdfunding, dan iuran tambahan — usaha, hasil, dan pertanggungjawaban tiap metode.
- **Tautan promosi di halaman verifikasi QR**: halaman yang mengonfirmasi kode tiket kini juga menampilkan tautan ke situs, mengajak siapa pun yang melihatnya untuk membuat undian sendiri secara gratis.
- **Tanda tangan opsional di tiket**: kotak centang baru (dinonaktifkan secara default) yang menampilkan alamat situs dalam baris kecil di footer setiap tiket, agar siapa pun yang memotret atau menyimpan tiket juga menemukan generatornya.
- **Halaman beranda baru**: `/` kini menjelaskan layanan ini; generator pindah ke `/criar`, dengan pengalihan dari tautan lama.
- **Menu atas yang ditata ulang** berdasarkan kategori (Buat, Pelajari, Alat), kini selebar header.
- **Pemberitahuan cookie**: bahasa, tema, dan kontras kini disimpan dalam cookie, dengan pemberitahuan ringkas pertama kali.
- **Kalender kegiatan**: alat baru untuk merencanakan beberapa hari dalam seminggu, masing-masing dengan pengaturannya sendiri.
- **Label bernomor dengan templat sendiri**: ukuran dan format dapat dipilih, penomoran otomatis.
- **Blog**: halaman di `/blog`, dalam 23 bahasa, dengan satu artikel panjang untuk masing-masing dari sembilan video kanal. Video baru terhubung ke YouTube setelah Anda mengkliknya.
- **Poster acara**: generator baru dalam A4/A3/A2, dengan susunan acara, gambar latar sendiri dan kode QR (misalnya, untuk daftar harga).
- **Membacakan nomor yang terundi**: tombol di halaman Pengundian.
- **Kartu pemenang**: PDF berisi hadiah, nomor yang terundi, dan kode QR verifikasi.
- **Lembar pesanan untuk percetakan**: PDF satu halaman berisi spesifikasi lot.
- **Pesan siap pakai untuk WhatsApp** ke pembeli, dengan nomor tiket dan waktu pengundian.
- **Rekonsiliasi penjualan tunai** pada kalkulator profitabilitas.
- **Undian dengan beberapa hadiah**, masing-masing dengan kode publiknya sendiri yang dapat diverifikasi.
- **API: pendaftaran mandiri** untuk kunci dengan kuota kecil, tanpa menghubungi pemilik.
- **API: callback di akhir batch**, bukan hanya pemeriksaan berkala.
- **API: jendela permintaan, kunci idempotensi, validasi tanpa biaya, serta voucher dan label per batch**.
- **Halaman promosi API** (`/api-publica`, ditautkan di footer), menjelaskan kegunaannya dan menautkan ke dokumentasi Swagger, tempat kunci sudah bisa diminta.
- **Simpanan saya**: tombol baru menyimpan template, berkas angka, dan semua opsi dengan sebuah nama, untuk digunakan lagi nanti — semuanya tersimpan di browser. Hanya jika Anda meminta kode (berlaku 90 hari) untuk membawa opsi (bukan berkasnya) ke perangkat lain, server menyimpan opsi tersebut dan namanya.
- **Kunci API tanpa menunggu siapa pun:** pemohon kunci menerima sebuah kode dan mengambil kuncinya sendiri, hanya sekali, setelah disetujui. Tanpa akun atau e-mail.
- **Panduan dengan penulis dan tanggal:** setiap panduan menyebut siapa penulisnya dan kapan diperbarui.
- **Panel pemilik:** jumlah undian yang dibuat menurut ukuran, robot dihitung terpisah, dan peringatan saat pembuatan gagal, bahkan ketika basis data mati.
- **Membagikan hasil pengundian:** satu tombol mengirim nomor dan tautan agar siapa pun dapat memeriksanya.
- **Lembar untuk pemerintah kota:** panduan pengundian menjelaskan metodenya dalam satu lembar, untuk dicetak dan dilampirkan pada permohonan izin.
- **Berapa kupon muat di selembar A4:** panduan tentang jumlah kupon memiliki tabel dengan beberapa ukuran.
- **Canva dan Word:** tanya jawab menjelaskan cara menomori kupon undian yang dibuat dengan program tersebut.
- **Editor di ponsel:** sebuah daftar memilih elemen kupon mana pun, tanpa harus mengenainya dengan jari pada gambar.
- **Tiket lebih kecil:** di galeri, pilih 5, 8, atau 10 tiket per lembar A4 dan langsung lihat berapa lembar yang akan terpakai.
- **Harga dan izin pada tiket:** dua kolom opsional pada desain galeri. Nomor izin dicetak dengan huruf kecil.
- **Berapa dana yang terkumpul:** tulis harga tiap tiket dan lihat hitungannya, jika semuanya terjual.
- **Mulai dari desain:** di halaman utama, ketuk sebuah desain untuk membuka generator dengan desain itu sudah terpilih.
- **Kode pengenal undian di QR:** membedakan undian Anda dari undian lain yang bernama sama. Simpan untuk mencetak ulang undian yang sama.
- **Mengutip komentar:** saat berkomentar, Anda dapat mengizinkan kami mengutipnya. Ini opsional dan nonaktif sejak awal.
- **Template tiket undian siap cetak:** halaman baru berisi 25 desain menurut acara; masing-masing membuka generator dengan desain itu sudah terpilih.
- **Lembar undian 100 nomor:** satu halaman A4 berisi 100 kotak, dari 00 sampai 99 atau dari 1 sampai 100, untuk menulis tangan nama orang yang mengambil setiap nomor. Di akhir, ada tautan ke pengundian.
- **Panduan untuk percetakan:** halaman baru bagi yang mencetak tiket undian untuk klien, dari pesanan hingga pengiriman, tertaut dari beranda, API, dan formulir pesanan.
- **Penomoran per tumpukan:** potong lembar-lembar dari setiap PDF sekaligus dan setiap tumpukan tiket langsung berurutan. Pilih di “Urutan nomor”.
- **Lembar serah terima bundel:** isikan jumlah tiket per bundel lalu unduh PDF dengan satu baris per bundel dan tempat untuk penjual, tanggal, terjual, kembali, dan paraf.
- **Mengundi hanya tiket yang terjual:** di [pengundian](/sorteio), buka daftar tiket atau tempelkan nomornya, dan hanya itu yang ikut. Nama tidak keluar dari perangkat Anda, dan penerima tautan dapat memastikan daftar mana yang dipakai.
- **Pengundian layar penuh:** untuk diproyeksikan di acara. Di [pengundian](/sorteio), judul, hitung mundur singkat, dan nomor pemenang dengan huruf sangat besar, satu hadiah setiap kali.
- **Penomoran selisih 2 dan akhiran:** hitung dengan selisih 2, 5 atau angka lain dan tambahkan teks setelah angka (0001-A). Ada di “Selisih nomor” dan “Akhiran”.
- **[Tanda nama, sertifikat, dan kartu meja](/crachas-e-certificados):** tempel daftar nama dan unduh satu PDF A4; nama panjang mengecil dan daftarnya tidak disimpan.
- **Papan nomor tersedia dan terisi:** di [papan](/quadro-de-numeros), tandai nomor yang sudah diambil, bagikan gambar yang hanya berisi nomor dan, di akhir, undi di antara yang terisi. Nama tetap di perangkat Anda.
- **Teks di balik tiket:** tulis aturan, pengambilan hadiah, atau kontak di “Teks di balik tiket”, dan setelah setiap lembar PDF memuat sisi belakangnya, siap dicetak bolak-balik.
- **Gambar undian:** di [undian](/sorteio), buat gambar hasil persegi atau vertikal untuk media sosial. Undian yang Anda buat tersimpan dalam daftar hanya di perangkat ini.
- **Bukti tiket berupa gambar:** di pesan untuk pembeli, buat gambar berisi nama undian, nomor dan tanggal pengundian, untuk dibagikan atau diunduh. Tanpa nama pembeli atau harga, dan menyatakan bahwa ia tidak menggantikan tiket kertas.
- **Mengundi nama:** di [undian](/sorteio), tempel daftar nama lalu putar roda, atau lihat nama bergulir jika daftarnya panjang. Nama yang sudah terundi bisa dikeluarkan, dan nama tidak meninggalkan perangkat tanpa permintaan Anda.
- **[Kartu bingo dan pengundi](/cartoes-de-bingo):** kartu dengan 75 atau 90 angka, atau kata, semuanya berbeda dalam satu PDF. Pada hari acara, undi nomor di layar penuh, dengan suara, dan periksa kartu pemenang. Tanpa nominal uang.
- **Kertas perforasi:** pilih format menurut ukurannya, cetak halaman uji, lalu koreksi geseran printer: setiap tiket jatuh di kartunya.
- **Undian di situs Anda:** di [undian](/sorteio), “Pasang di situs saya” memberi kode HTML untuk menampilkan hasil, atau undian kosong, di halaman organisasi Anda. Tanpa cookie dan tanpa menyimpan apa pun.
- **Kode batang di tiket:** nomor dalam Code 128, diketikkan pemindai untuk Anda, pada desain galeri dan label bernomor. Ini tidak menggantikan kode QR verifikasi.
- **Gelang bernomor:** label bernomor kini punya ukuran “Gelang kertas” (19 × 256 mm, 10 per lembar A4), dengan ujung lem kosong dan nomor yang mudah dilihat.
- **[Daftar untuk acara](/folhas-de-organizacao):** isi di layar atau cetak kosong daftar hadir, tugas, dan “siapa membawa apa” sebagai PDF A4.
- **Denah meja:** di [denah meja](/mapa-de-mesas), tempel nama, bagi ke meja-meja, lalu cetak denah dan daftarnya. Ada peringatan saat kursi kurang, dan nama tetap di perangkat Anda.
- **Tim, pasangan, dan Secret Santa:** di [undian](/sorteio), tempel nama lalu bentuk tim atau pasangan, atau adakan Secret Santa dengan aturan siapa tidak boleh mendapat siapa. Tiap orang menerima tautannya sendiri dan nama tidak dikirim ke server kami.
- **Undangan ponsel dan kalender:** di [poster acara](/cartaz), unduh gambar persegi atau vertikal serta berkas untuk kalender Google, Apple, atau Outlook.
- **Nama di setiap tiket:** buka lembar kerja dalam format CSV, lalu pilih kolom dan posisinya: setiap baris menjadi satu tiket. Nama panjang mengecil, baris yang lebih atau kurang diberitahukan, dan daftarnya tidak disimpan.
- Dalam undian, kini Anda bisa meminta tepat waktu atau ronde drand yang diumumkan, dan hasilnya menampilkan ronde serta waktunya.

### Ditingkatkan
- **Tutorial dan Bantuan disatukan** menjadi satu bagian.
- **Panel admin**: tabel catatan harian kini berhalaman.
- **Email laporan disatukan**; lebih banyak negara dan bot muncul dengan nama di statistik.
- **Perkiraan lembar kertas** pada ringkasan, sebelum membuat.
- **Pemberitahuan lisensi** pada langkah pertama generator.
- **API: header batas permintaan** pada semua respons.
- **Peringatan sesi akan segera berakhir**: pada langkah "Buat", peringatan diskret muncul saat tersisa beberapa menit sebelum berakhir karena tidak aktif, dengan tombol untuk melanjutkan tanpa kehilangan pekerjaan.
- **Beranda yang lebih lengkap**: cara kerja dalam tiga langkah, contoh penggunaan dengan tautan ke panduan, dan ringkasan FAQ.
- **Halaman utama dengan gambar**: lembar bernomor, cuplikan tiap langkah, dan desain dari galeri, dalam bahasa yang dipilih. Teksnya lebih singkat.
- **Tanpa Microsoft Clarity**: situs tidak lagi memakai alat analisis kunjungan ini, yang menyimpan cookie pihak ketiga.
- **Kode publik undian**: panduan, bantuan, dan tanya jawab kini menyarankan keacakan publik drand, bukan lotre.
- **Halaman tampil lebih cepat:** header terlihat dalam kurang dari satu detik, juga di jaringan lambat, dan halaman tidak lagi melompat saat dimuat.
- **Aplikasi terpasang:** langsung membuka generator dalam bahasa yang dipilih, dan berfungsi tanpa jaringan setelah kunjungan pertama.
- **Menu "Buat" terlihat di laptop:** di header, bahasa menjadi ikon bola dunia dengan kodenya.
- **Kalkulator:** hasilnya ditonjolkan, memahami nilai seperti "1.500" atau "2 €", dan memberi tahu bila tidak paham.
- **Poster:** A3 dan A2 memiliki susunan yang sama dengan A4, huruf besar, dan judul panjang menjadi dua baris.
- **Peringatan sebelum memakai contoh:** galeri dan poster bertanya dulu sebelum lanjut dengan teks contoh bila belum ada yang ditulis.
- **API publik:** kuota harian kembali saat sebuah batch gagal, dan dokumentasinya bisa dipakai mengunggah berkas serta menjelaskan kesalahan.
- **Panduan sekolah dan perkumpulan:** menyebut batas 30.000 nomor, dan panduan sekolah diawali ringkasan langkah.
- **Pengundian lebih mudah dipahami:** “benih” kini disebut “kode publik undian”, dan mengambilnya dari drand adalah langkah pertama.
- **Bertanya sebelum menghapus:** “Mulai ulang” dan “Bersihkan semua” meminta konfirmasi bila ada pekerjaan yang bisa hilang.
- **Mengunduh:** tombol menunjukkan bahwa berkas sedang disiapkan dan tidak mengunduhnya dua kali.
- **Berbagi:** tombol di header mengirim halaman yang sedang Anda buka, dan tautannya terbuka dalam bahasa Anda.
- **Panduan terhubung ke alat:** langkah-langkahnya mengarah ke pengundian, editor, kalkulator, dan halaman lainnya.
- **Izin di Portugal:** tanya jawab menyebutkan bahwa izin diminta kepada pemerintah kota (câmara municipal), dengan tautan ke peraturannya.
- **Kesalahan di samping kolom:** di "Buat", penjelasan muncul di bawah hal yang perlu diperbaiki, dan "Buat PDF" tanpa nama langsung membawa ke kolomnya.
- **Hasil langsung terlihat:** kemajuan dan berkas yang sudah siap berada tepat di bawah "Buat PDF", dan layar membawa Anda ke sana.
- **Cetak pada ukuran yang benar:** saat mengunduh, kami mengingatkan untuk memilih “Ukuran sebenarnya” atau 100%.
- **Lembar pesanan untuk percetakan:** menyebutkan bahwa penomoran sudah ada di PDF dan menyediakan tempat untuk perforasi dan buku kupon.
- **Kebijakan privasi:** menjelaskan berapa lama tiap hal disimpan, apa yang tertinggal di cadangan, dan kapan undian terhubung ke layanan luar.
- **Kegagalan di browser Anda:** situs hanya mengetahui bahwa sebuah halaman gagal dari tiga kode, tanpa apa pun yang mengenali Anda.
- **Penjelasan undian:** halaman menjelaskan cara mengundi, mengapa hasilnya dapat diperiksa, dan cara mengecualikan tiket yang belum terjual.
- **Alat yang saling terhubung:** dari daftar harga, poster, kalender, dan kalkulator Anda bisa menuju generator, dan kalkulator membawa jumlah tiketnya.
- **Bilah browser:** di ponsel, warnanya mengikuti tema yang dipilih.
- **“Modelo” menggantikan “template”:** dalam versi bahasa Portugis, berkas Canva kini bernama sama di semua halaman.
- **Pesan kesalahan:** kini memberi tahu langkah berikutnya, dengan nama tombol Canva dalam bahasa Anda.
- **Beranda, “Tentang” dan pertanyaan umum:** semuanya menyebut 23 bahasa dan menjelaskan lebih baik apa yang terjadi pada templat Anda.
- **Lembar kontrol penjualan:** nama undian dan judul kolom terbaca dalam bahasa Rusia, Yunani, Polandia, Ceko, Tionghoa, Jepang dan Korea.
- **Kalkulator:** di atas batas nomor per permintaan, kalkulator menyebut perlu dibagi menjadi berapa permintaan dan menyiapkan yang pertama.
- **Hasil pencarian:** deskripsi halaman lebih lengkap dalam beberapa bahasa.
- **Logo dan QR di tempat yang tepat:** dengan posisi «Otomatis», keduanya ditempatkan di ruang kosong tiket. Jika menutupi nomor, pratinjau akan memberi peringatan.
- **Cara menulis harga:** harga tiket dan kalkulator mengenali lebih banyak mata uang, seperti «kr. 5» atau «50.000đ». Harga yang salah tulis ditolak, bukan ditebak.
- **Voucher makan per ukuran:** pada daftar harga dengan dua ukuran, setiap ukuran menghasilkan satu voucher dengan harganya sendiri.
- **Undian dan izin:** panduan dan FAQ menjelaskan drand dan mengingatkan bahwa di Portugal, metode harus disepakati dengan pemerintah kota sebelum menjual.
- **Kartu pemenang:** menerima pengenal undian, dan keterangan gambar mudah dibaca di semua bahasa.
- **Panel pemilik:** target yang sedang ditulis tidak lagi hilang, dan gangguan singkat pada basis data tidak lagi meninggalkan celah di statistik.
- **Membuat undian lebih mudah:** hanya yang penting yang tampak; sisanya ada di «Opsi lainnya» dan «Daftar dan berbagi», yang terbuka sendiri bila perlu. Tiap langkah selesai diberi tanda centang, ditunjukkan apa yang masih kurang, dan setelah mengunduh disarankan lembar kontrol dan undian.
- **Bagian atas lebih lega:** komentar dan laporan masalah pindah ke menu, dan kaki halaman menautkan lisensi.
- Beranda kini menampilkan dalam empat kartu apa yang bisa dilakukan, keunggulannya secara terpisah, dan deskripsi tiap alat.
- Judul dan deskripsi di mesin pencari kini mengutamakan pembuat undian dan lebih sedikit menyebut Canva.

### Diperbaiki
- **Tiket galeri dalam bahasa yang dipilih**: "No.", "Nama:", "Telp.:" dan teks contoh selalu muncul dalam bahasa Portugis. Huruf "Đ", "Ď" dan "ď" tidak lagi tercetak sebagai kotak. Gambar kecil di pemilih desain juga mengikuti bahasa.
- **Situs yang lebih aman**: batas baru untuk berkas dan gambar yang sangat besar, PDF yang rusak, dan permintaan yang berlebihan. Alamat IP tidak lagi muncul di log server, dan halaman QR memperingatkan bahwa tiket salinan menampilkan kode yang sama.
- **Dua undian sekaligus:** setiap tab punya pekerjaannya sendiri dan desain tidak lagi tercampur.
- **Memuat ulang halaman:** awalan, nomor yang dilewati, nama, dan semua pilihan lain tetap ada.
- **Jaringan putus di tengah jalan:** pembuatan memberi tahu lalu berlanjut sendiri, dan kegagalan tidak lagi mengosongkan situs atau menghapus isian.
- **Pesan tanpa jaringan:** alat menyebut apa yang gagal, dan pratinjau kembali saat koneksi pulih.
- **Pemberitahuan sesi berakhir:** hanya muncul bagi yang kehilangan berkas, tidak pernah di halaman yang tidak membuat apa pun.
- **Tiket galeri:** judul panjang tidak lagi tertimpa di bawah nomor, dan semua hadiah memakai huruf yang sama, terbaca bahkan dengan 10.
- **Poster lebih mudah dibaca:** nama perkumpulan dan baris bebas terbaca jelas di semua desain, dan tanpa judul disebutkan apa yang kurang.
- **Kalender kegiatan:** setiap hari menempati satu baris yang rata, dan pilihan memakai warna tema.
- **Huruf besar dan ponsel:** mengetuk kolom di iPhone tidak lagi memperbesar halaman, dan dengan huruf dua kali lipat tidak perlu menggeser ke samping.
- **Navigasi dengan keyboard:** garis fokus terlihat jelas di header pada semua tema, dan header tidak lagi menjadi dua baris.
- **Cadangan:** mencakup kode "Simpanan saya" dan desain yang dibagikan lewat tautan.
- **Tautan pengundian:** selalu menuju hasil yang tampil di layar, meskipun isian diubah sesudahnya.
- **Berkas sesi:** tidak lagi hilang setelah 30 menit selama halaman sedang dipakai.
- **Mengganti templat saat server sibuk:** semuanya berganti atau tetap seperti semula; keduanya tidak lagi tercampur.
- **“Simpanan saya”:** selalu menyimpan apa yang ada di layar dan memulihkan semua opsi, termasuk kode QR, tanda tangan, dan tanda potong.
- **Daftar harga:** memberi peringatan di samping kolom bila harga tidak valid, dan mengganti jenis acara tidak lagi menghapus barang yang berharga atau berfoto.
- **Daftar harga atau desain yang dibagikan:** membuka tautan tidak lagi menghapus yang sedang Anda siapkan; Anda bisa kembali ke milik Anda.
- **Kartu pemenang:** nama hadiah dan nomor yang panjang tidak lagi terpotong.
- **Pembaca layar dan papan ketik:** nomor yang terundi diumumkan, dan foto barang di daftar harga dapat ditambahkan tanpa tetikus.
- **Editor dalam bahasa lain:** templat awal tampil dalam bahasa situs.
- **Contoh selesai:** panduan menyatakan bahwa kasusnya rekaan dan hitungannya benar.
- **Halaman pendukung:** catatan perubahan melipat versi lama, “Kontak” selalu menunjukkan cara yang berfungsi, dan “Halaman tidak ditemukan” mengarah ke beranda dan panduan.
- **Nomor di antara kata lain:** jika nomor contoh berada dalam kotak teks yang sama dengan kata lain, kata-kata itu tetap di tempatnya dan nomor tidak lagi tercetak menimpanya.
- **Digit pada desain siap pakai:** pengguna galeri tidak lagi melihatnya sebagai wajib.
- **Teks berisi "0001":** galeri menjelaskan apa yang perlu diubah ketika sebuah teks bisa tertukar dengan nomor tiket.
- **Lembar pesanan untuk percetakan:** tidak lagi menulis "hanya hitam" ketika tiketnya berwarna, dan terbaca dalam bahasa Rusia, Yunani, Tionghoa, Jepang, dan Korea.
- **Cadangan:** pada pergantian tahun pun diganti setelah 8 minggu.
- **Tutorial:** semua topik tetap ada di halaman, sehingga pencarian browser menemukannya.
- **Video:** yang tampak putih sebelum diputar kini punya gambar sampul.
- **Tunggal dan jamak:** dengan satu tiket kini terbaca “1 nomor” dan “1 halaman”, dan ukuran berkas memakai koma atau titik sesuai bahasa Anda.
- **Uang di kalkulator:** di Portugal ditulis “1500,00 €”, dan keuntungan menampilkan persentase yang dipakai dalam hitungan.
- **Kalender kegiatan:** dimulai dari tanggal hari ini di tempat Anda, dan “Tambah hari” tidak lagi mengulang hari.
- **Judul poster:** terbaca dengan warna apa pun yang Anda pilih.
- **Tautan dan kode:** bila tidak dapat menyimpan atau membuka, pesannya mengatakan hal itu, dan tautan yang bukan untuk sebuah desain tidak lagi memunculkan kesalahan tak terduga di editor.
- **Tanpa JavaScript:** pemberitahuan tampil dalam bahasa halaman, dan tautan ke Ketentuan, Privasi dan catatan perubahan juga ada.
- **Kebijakan privasi:** menyatakan bahwa nama yang diberikan pada simpanan juga tersimpan di server saat Anda meminta kode.
- **Izin di Brasil:** dalam bahasa Portugis Brasil, panduan, FAQ, dan peringatan generator mengarah ke Ministério da Fazenda, bukan ke pemerintah kota.
- **Sesi kedaluwarsa:** halaman memberi tahu dan menghapus unduhan yang sudah tidak berfungsi.
- **Pratinjau:** judul menampilkan nomor yang ada di lembar, termasuk saat ada lompatan dan seri, dan saat server sibuk akan mencoba lagi sendiri.
- **Banyak tiket per lembar:** dengan lebih dari 24, «Buat PDF» selalu meminta konfirmasi.
- **Templat yang diputar 90 derajat atau dipotong:** nomornya keluar dengan benar, atau halaman menjelaskan mengapa PDF tidak bisa dipakai.
- **Seri yang mirip:** «a-» dan «A-» tidak lagi menghapus berkas satu sama lain, dan awalan dengan garis miring kini berfungsi.
- **Nama undian di QR:** huruf beraksen tetap ada tanpa aksen, alih-alih hilang.
- **Nilai tidak valid:** beberapa menimbulkan galat tak terduga; kini pesan memberi tahu apa yang perlu diperbaiki.
- **Editor undian:** garis tepi mengikuti teks yang diputar, dan «Gandakan» menghormati batas gambar.
- **Poster contoh:** mengikuti format, warna, logo, dan latar yang Anda pilih.
- **Daftar harga tanpa kehilangan:** yang Anda tulis saat foto sedang disiapkan tetap ada, dan judul serta kombo mengikuti bahasa.
- **Undian dengan banyak hadiah:** kode drand masuk ke hadiah yang tepat, dan kolom kosong tidak lagi dihitung sebagai nol.
- **Satu tiket:** tertulis «1 tiket» pada nilai yang akan dikumpulkan, dan peringatan tidak lagi memuat kata dengan «(s)».
- **Aplikasi Windows (versi berikutnya):** mengganti tema atau bahasa tidak lagi menutup daftar harga, poster, kalender, atau editor, dan keluar dengan perubahan yang belum disimpan akan bertanya dulu. Berkas yang disimpan terbuka kembali seperti semula.
- **Kebijakan privasi:** menjelaskan apa yang terjadi saat Anda menonton video YouTube di blog.
- **Seri pada desain siap pakai:** awalan («A-») muat di dalam kotak nomor dan di kupon, tanpa menutupi «No.».
- **Pemberitahuan sesi:** «akan segera berakhir» tidak lagi muncul saat Anda sedang mengetik di generator.
- **Gambar di poster dan editor:** pesan untuk gambar yang ditolak menyebutkan batas yang benar, dan editor tidak pernah melebihi 5 gambar.
- **Daftar harga di aplikasi Windows (versi berikutnya):** membuka berkas atau memilih acara lain tidak lagi menghapus pekerjaan tanpa bertanya.
- **Teks:** bahasa Portugis Brasil, label pengambilan dalam bahasa Rusia, Polandia, dan Ukraina, serta penjelasan tutorial tentang bleed telah diperbaiki.
- **Aksesibilitas dan tampilan:** kontras lebih baik di beberapa tema, pilihan lebih mudah diketuk di ponsel, dukungan pembaca layar dan keyboard lebih baik, dan halaman tidak lagi bergeser ke samping karena nama panjang di komentar atau di Safari.
- **Generator dan QR:** pesan galat menyebut batas yang benar, ada peringatan saat nama undian kehilangan huruf di halaman QR, kode yang diubah tidak lagi tampak terkonfirmasi, galeri menyebut berapa PDF yang dihasilkan, dan pratinjau diperbarui saat templat dimuat ulang.
- **Berkas unduhan:** namanya dalam bahasa situs.
- **Daftar harga, jadwal, dan editor:** dengan dua ukuran tidak ada lagi yang tumpang tindih, jam dan label lebih mudah dibaca, dalam bahasa Hindi halaman terbuka tanpa galat, kegiatan baru dimulai pada hari yang dihitung, tiap tab menyimpan daftarnya sendiri, tautan lama tidak ditampilkan setelah ada perubahan, dan lebar, tinggi, serta ukuran huruf bisa diketik di editor.
- **Teks:** nama tombol diperbaiki dalam bahasa Ukraina, Jerman, dan Swedia, bahasa Portugis Brasil tanpa sisa dari Portugal, pesan berbahasa Mandarin tidak lagi menyebut lotre negara, dan panduan memakai awalan yang diterima generator.
- Aplikasi Windows: di editor, ukuran yang mustahil langsung diperbaiki tanpa membekukan desain; di kalender, kegiatan baru dimulai pada hari pertama yang dihitung dan label “Tidak dihitung” terbaca utuh.
- Dalam bahasa Belanda, Italia, Rumania, dan Katalan, teks kini menyapa pembaca dengan cara yang sama di mana pun: antarmuka, tutorial, dan halaman bantuan.

## 3.104.0 — 2026-12-04

### Baru
- **Glosarium kesalahan di panel admin** (tab "Erros"): setiap tanda tangan di buku kesalahan sekarang memiliki penjelasan dalam bahasa sederhana tentang apa artinya biasanya dan apakah pemilik bisa mengabaikannya atau harus memeriksa kode, di samping jenis, rute, kelas, dan lokasi yang sudah ditampilkan. Tidak ada data baru: ini hanya menafsirkan apa yang panel sudah miliki.

## 3.103.0 — 2026-12-03

### Ditingkatkan
- **Lebih banyak nama negara dan nama bot di statistik:** laporan harian dan panel admin sekarang menampilkan nama negara apa pun (sebelumnya hanya sekitar 20 negara yang punya nama) dan, untuk kunjungan bot, nama bot yang dikenal (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot atau "Bot lain"). User-Agent mentah tidak pernah disimpan: hanya nama dari daftar tertutup ini yang masuk ke statistik.

## 3.102.0 — 2026-12-03

### Baru
- **Halaman baru “Pertanyaan umum”** (`/perguntas-frequentes`, di menu “Bantuan”): 12 pertanyaan dan jawaban nyata tentang layanan — apakah gratis, akun, apa yang terjadi pada berkas yang diunggah, batas nomor dan ukuran, apa yang dibuktikan kode QR di tiket, bagaimana pengundian dapat diverifikasi, ponsel dan pemasangan sebagai aplikasi, bahasa, aplikasi Windows, dan izin untuk undian. Dalam semua 23 bahasa, dengan data terstruktur `FAQPage`.

## 3.101.0 — 2026-12-03

### Baru
- **Kalkulator profitabilitas undian** (`/calculadora-de-rifa`): alat perencanaan yang hanya berjalan di peramban untuk menghitung keuntungan sebelum menentukan harga tiket — masukkan biaya hadiah, biaya lain, harga tiket, dan berapa yang diperkirakan terjual, lalu lihat pendapatan, keuntungan, dan berapa tiket yang harus terjual hanya untuk menutup biaya.

## 3.100.0 — 2026-12-03

### Baru
- **Glosarium istilah undian baru** (`/glossario-de-rifas`): halaman referensi yang menjelaskan istilah situs dan pembuat undian dengan bahasa sederhana — seri dan awalan, potongan tiket, bleed, lembar kontrol, pengundian terverifikasi dan benihnya, galeri desain, templat, tanda potong, kode QR verifikasi, nomor yang dilewati, lembar dan tiket, batch API, daftar harga, voucher token, berkas angka, label pengambilan, dan editor templat. Ditautkan dari menu «Bantuan» dan indeks «Cara membuat».

## 3.98.0 — 2026-11-28

### Ditingkatkan
- **Panduan «Cara menyelenggarakan undian untuk organisasi» ditulis ulang**: tidak lagi menyebut audiens lain (klub, pemadam kebakaran) di pendahuluannya sendiri; sekarang membahas pengurus yang mempertanggungjawabkan kepada rapat anggota, anggaran dasar, iuran anggota, dan bendahara yang memeriksa laporan sebelum rapat.

## 3.97.0 — 2026-11-27

### Ditingkatkan
- **Panduan "Cara menyelenggarakan undian untuk sekolah" dan "…untuk pemadam kebakaran" ditulis ulang**: tidak lagi berbagi struktur dan kalimat yang sama dengan panduan lain per audiens. Panduan sekolah kini membahas siapa yang memutuskan (komite orang tua atau pihak sekolah), kalender sekolah (rapat orang tua, akhir semester), dan menekankan, di teks utama bukan hanya di tips, untuk tidak pernah menulis nama murid atau data pribadi lain pada tiket. Panduan pemadam kebakaran membahas pengurus atau komando regu sendiri, alasan konkret (kendaraan, selang, perlengkapan pelindung), penjualan dari rumah ke rumah berseragam, dan kode QR verifikasi yang membantu menjaga kepercayaan mereka yang terus membeli setiap tahun.

## 3.96.0 — 2026-11-27

### Ditingkatkan
- **Panduan klub dan pesta warga kini punya konten sendiri**: `/rifas-para-clubes` dan `/rifas-para-festas` tidak lagi mengulang hampir teks yang sama seperti panduan lain per audiens; sekarang membahas kenyataan masing-masing — pengurus dan warna klub, sponsor; panitia warga (atau hanya sekelompok tetangga, tanpa organisasi resmi) dan siapa yang bertanggung jawab atas uang sampai pengundian.

## 3.95.0 — 2026-11-27

### Diperbaiki
- **Judul halaman beranda setelah dimuat**: hanya menunjukkan «Gerador de Rifas» bukan judul lengkap yang sudah dikirim server kepada pengunjung tanpa JavaScript; React sekarang memulihkan judul yang benar.
- **Pergeseran visual di header**: menghitung apa yang pas di samping nama aplikasi bisa, sesaat, membuat header pindah ke dua baris dan mendorong sisa halaman ke bawah; penyebab sebenarnya ditemukan (bukan iklan) dan diperbaiki.

### Ditingkatkan
- **Halaman beranda tidak lagi kehilangan penjelasan maupun panduan setelah dimuat**: «Cara kerja», tutorial, video, «Tentang kami», dan panduan «Cara membuat» sekarang juga ada di badan halaman, bukan hanya di menu «Bantuan».
- **Bahasa dimuat secara paralel**: mengambil teks antarmuka tidak lagi menunggu daftar bahasa hanya untuk menentukan bahasa halaman, yang mempercepat tampilan konten pertama di ponsel dan koneksi lambat.
- **Panduan «Cara membuat undian untuk gereja» dengan suara lebih khasnya sendiri**: keputusan bersama dewan gereja, pengundian yang dapat diverifikasi sebagai jawaban atas kepercayaan pembeli, dan tidak lagi menyebut satu instansi daerah tertentu (berbeda menurut daerah).

## 3.94.0 — 2026-11-26

### Diperbaiki
- **Font kecil di panel galeri, di ponsel**: di dalam panel "Tidak punya template? Pilih dari galeri", daftar "Berapa hadiah", format tanggal, dan kolom "teks sebelum tanggal" tampil dengan ukuran 14 px, seperti tiga kolom yang sudah diperbaiki di versi sebelumnya. Sekarang setidaknya 16 px.
- **Langkah 2 hanya menampilkan "(wajib)" saat benar-benar belum diisi**: setelah memilih desain dari galeri (yang sudah menyertakan angka), judul langkah 2 tidak lagi menampilkan "(wajib)" selama kolom tersebut terisi.

### Ditingkatkan
- **Deskripsi halaman utama tidak lagi mengharuskan Canva**: deskripsi yang tampil di mesin pencari hanya menyebutkan template Canva; sekarang juga menyebutkan bisa memilih desain siap pakai dari galeri, tanpa perlu Canva.

## 3.93.0 — 2026-11-26

### Diperbaiki
- **Teks kecil di tiga kolom pada ponsel**: kolom jumlah maksimum per berkas, warna nomor, dan nama berkas menampilkan teks di bawah 16 px, yang membuat iOS Safari memperbesar otomatis saat difokuskan. Sekarang ukurannya sama dengan kolom di sebelahnya.

### Ditingkatkan
- **"Tentang" sekarang menyebutkan siapa pembuat Generator Undian**: saat pemilik layanan mengidentifikasi diri (pengaturan yang sama dengan Ketentuan dan Privasi), halaman "Tentang" kini menyebutkan siapa yang membuat dan mengelolanya, serta bahwa aplikasi Windows muncul lebih dulu.

## 3.92.0 — 2026-11-26

### Diperbaiki
- **Teks langkah 4 («Tujuan») di situs**: tutorial dan halaman beranda menyebutkan «pilih folder tempat PDF disimpan», yang hanya benar untuk aplikasi Windows — di situs, berkas diunduh secara otomatis oleh browser. Teks situs kini tidak lagi menyebut folder apa pun.

## 3.91.0 — 2026-11-26

### Ditingkatkan
- **Galeri desain kini memiliki bobot visual yang sama dengan mengunggah templat**: di halaman utama, memilih desain yang sudah jadi (tanpa Canva) tidak lagi menjadi tautan sekunder yang tersembunyi di bawah unggahan PDF — kini punya kotak dengan penonjolan yang sama.
- **Lebih banyak tautan antar halaman**: panduan pengundian dan daftar harga kini menautkan ke alat mereka sendiri (`/sorteio`, `/precario`) daripada ke pembuat kupon undian, dan halaman utama kini juga menautkan ke indeks panduan "Cara melakukannya" (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Diperbaiki
- **Halaman berbahasa Portugis tidak lagi berganti bahasa sendiri**: membuka alamat tanpa prefiks (`/`, `/tutorial`, …) tanpa browser menyatakan bahasa Portugis — yang umum pada banyak crawler mesin pencari dan beberapa browser — membuat situs menulis ulang URL dan semua konten ke bahasa Inggris. Tanpa prefiks kini selalu berarti bahasa Portugis, sesuai rancangan; 21 bahasa berprefiks tetap bekerja seperti sebelumnya. `robots.txt` juga berhenti memblokir penuh `/api/linguas`, `/api/textos`, `/api/guia(s)` dan dokumentasi API publik (`/api/v1/docs`), agar mesin pencari bisa merender dan mengindeks situs dengan baik.

### Ditingkatkan
- **Pemilih bahasa lebih cepat**: nama asli bahasa pada pemilih (seperti «Tiếng Việt» atau «Čeština») kini memakai fon sistem, bukan fon merek, sehingga halaman tidak perlu lagi mengambil glyph tambahan hanya untuk menampilkannya — yang sebelumnya menunda teks utama dan kadang menggesernya.

## 3.89.0 — 2026-11-26

### Ditingkatkan
- **Tiga pustaka gambar garis besar lagi di daftar harga: Tabler Icons, Lucide, dan Material Symbols** (tanpa mewajibkan kredit): lebih dari 100 item mendapat alternatif dari pustaka ini, dipilih satu per satu agar benar-benar mewakili item tersebut (berbeda dari yang sebelumnya, tidak ada cara otomatis untuk menemukannya). Berbeda dari gambar berwarna, gambar ini diwarnai sesuai warna teks saat itu — situs, aplikasi Windows, atau kertas yang dipilih di PDF — sehingga tidak pernah menjadi tak terlihat pada tema gelap atau kertas gelap.

## 3.88.0 — 2026-11-21

### Ditingkatkan
- **Dua pustaka gambar lagi di daftar harga: Twemoji dan OpenMoji**: bergabung dengan Noto Emoji dan Fluent Emoji 3D, tanpa mengganti gambar yang sudah ada — pemilih kini mengelompokkan gambar menurut pustaka, dengan nama masing-masing. Twemoji (CC BY 4.0) dan OpenMoji (CC BY-SA 4.0) mewajibkan pencantuman kredit untuk penulisnya, yang muncul di Kebijakan privasi dan, hanya saat salah satu gambar itu benar-benar dipakai, di footer PDF dan label pengambilan yang dihasilkan.

## 3.87.0 — 2026-11-21

### Ditingkatkan
- **Lebih banyak pilihan gambar di daftar harga, dari Fluent Emoji 3D milik Microsoft (lisensi MIT, tanpa perlu mencantumkan kredit)**: ke-93 item katalog mendapat, selain gambar Noto Emoji seperti biasa, alternatif bergaya 3D di mana pun tersedia untuk kode tersebut — tidak ada gambar yang sudah ada yang diganti.

## 3.86.0 — 2026-11-21

### Ditingkatkan
- **Jarak antar-tiket dan tanda potong di antara setiap tiket**: mengaktifkan tanda potong kini mengubah ruang kosong yang dulu hanya memperbesar margin menjadi jarak antar-tiket, dan tandanya (dulu hanya di margin lembar) kini juga muncul di antara setiap tiket.

## 3.85.0 — 2026-11-21

### Diperbaiki
- **Halaman 404 sungguhan**: tautan yang salah menampilkan generator tersembunyi di balik status 404. Sekarang halaman «Halaman tidak ditemukan» yang diterjemahkan benar-benar muncul, dengan tautan untuk kembali.
- **Ikon cadangan (favicon.ico)**: untuk alat lama yang hanya memeriksa jalur itu.

## 3.84.0 — 2026-11-21

### Baru
- **Desain "Ulang Tahun" di galeri dan daftar harga**: balon, bendera hias, dan konfeti berwarna merah muda, pirus, dan kuning — desain ke-25 yang bergabung dengan yang sudah ada, agar pesta ulang tahun punya gaya sendiri pada tiket, daftar harga, dan token.

## 3.83.0 — 2026-11-21

### Ditingkatkan
- **Lebih banyak pilihan gambar untuk setiap barang di daftar harga**: setiap barang di katalog kini bisa punya hingga 8 gambar (sebelumnya 5) — semua 93 barang mendapat setidaknya satu alternatif baru yang sesuai (air mendapat ombak, kopi mendapat mate, kue mendapat confetti…).

## 3.82.0 — 2026-11-20

### Diperbaiki
- **Margin tidak rata saat mengisi lembar dengan tiket lebih sedikit dari yang muat**: meminta tiket per lembar lebih sedikit dari maksimum membuatnya menempel di kiri atas, dengan semua ruang kosong di kanan bawah — potongan guillotine lurus jadi tidak pas lagi. Sekarang selalu berada di tengah, dengan margin yang sama di keempat sisi.

## 3.81.0 — 2026-11-20

### Baru
- **Label pengambilan**: bayar di satu tempat dan ambil di tempat lain? Di halaman daftar harga, tiap barang menjadi label dengan gambar, nama, harga (jika mau), dan zona pengambilan (bar, dapur…), dengan jumlah salinan pilihan Anda, 24 per lembar A4 dengan garis potong dan satu warna per zona. Satu paket menghasilkan satu label per barang, masing-masing di zona bagiannya (situs dan aplikasi Windows; lengkap dengan tutorial dan video).

## 3.80.0 — 2026-11-20

### Baru
- **Paket lintas bagian di daftar harga**: gabungkan 2 sampai 4 barang katalog, bahkan dari bagian berbeda (misalnya roti lapis dan minuman), dalam satu harga. Paket muncul di bagian baru, «Paket dan menu», dengan gambar barang berdampingan, dan boleh diberi nama sendiri (situs dan aplikasi Windows).

## 3.79.0 — 2026-11-20

### Baru
- **Warna dan logo di daftar harga**: Anda dapat mengubah warna utama, warna aksen, dan warna kertas desain (harga menyesuaikan diri agar selalu terbaca) serta menaruh logo asosiasi Anda (PNG atau JPG) di kepala, kiri atau kanan, atau di kaki halaman (situs dan aplikasi Windows). Warna dan letaknya tersimpan di file daftar harga dan tautan yang dibagikan; logo hanya dipakai untuk menggambar pratinjau dan PDF dan tidak pernah disimpan.

## 3.78.0 — 2026-11-20

### Baru
- **Hingga 5 gambar pilihan per barang**: di daftar harga, tekan gambar barang dari katalog dan pilih yang paling Anda suka di antara maksimal 5 (air bisa berupa tetes, keran, es, atau gelas…). Pilihan terlihat di PDF dan tersimpan di file daftar harga serta tautan yang dibagikan (situs dan aplikasi Windows).

## 3.77.0 — 2026-11-20

### Ditingkatkan
- **Daftar dan baris daftar harga yang lebih rapi**: semua daftar tarik-turun di situs kini tampak seperti kolom lainnya, dengan panah yang mengikuti tema (terang dan gelap). Di daftar harga, tanda × untuk menghapus barang dan tombol foto memakan tempat jauh lebih sedikit, harga tidak lagi lompat ke baris kedua, dan di ponsel nama ada di atas dengan kolom di bawahnya.

## 3.76.0 — 2026-11-20

### Baru
- **Foto sendiri di daftar harga**: pada tiap barang Anda dapat menekan «Foto» dan menaruh gambar sendiri (PNG atau JPG) sebagai pengganti ikon (hingga 20 per daftar; situs dan aplikasi Windows). Foto diperkecil di komputer Anda dan hanya dipakai untuk menggambar pratinjau dan PDF: tidak disimpan di server, di file daftar harga, maupun di tautan yang dibagikan.

## 3.75.0 — 2026-11-20

### Baru
- **Bagikan daftar harga lewat tautan** (di situs, bila layanan punya basis data): «Bagikan lewat tautan» di halaman daftar harga membuat tautan yang dapat dibuka siapa saja untuk melihat dan melanjutkan daftar harga Anda (teks, barang, harga, dan desain). Disimpan 90 hari setelah akses terakhir, tanpa apa pun tentang siapa yang membagikan; Kebijakan privasi telah diperbarui.

## 3.74.0 — 2026-11-20

### Baru
- **Dua ukuran di daftar harga**: aktifkan «Dua ukuran (dua harga per barang)» (situs dan aplikasi Windows) untuk menulis dua harga pada tiap barang (misalnya kecil dan besar, atau barang dan paket). Kedua kolom keluar rata, dengan nama pilihan Anda di atasnya («Kecil» dan «Besar» secara bawaan), dan tersimpan di file daftar harga.

## 3.73.0 — 2026-11-20

### Baru
- **Kartu meja**: pada format daftar harga pilih «Kartu meja (4 per lembar A4)» (situs dan aplikasi Windows) dan daftar harga keluar sebagai kartu A6, empat per lembar A4 dengan garis potong putus-putus, siap dicetak dan dipotong untuk meja (hingga 12 barang).

## 3.72.0 — 2026-11-20

### Baru
- **Daftar harga «papan tulis»**: desain baru di daftar «Acara dan tema» (dan di aplikasi Windows): latar hijau tua papan tulis sekolah, bingkai kayu, dan teks kapur (putih dan kuning), cocok untuk warung, teras, atau kelas.

## 3.71.0 — 2026-11-20

### Baru
- **Kupon koin bernomor** (di daftar harga, dengan mata uang rekaan; dan «Extras → Daftar harga… → Kupon bernomor…» di aplikasi Windows): pilih berapa koin nilai tiap kupon, judul, dan catatan, lihat kupon dengan desain daftar harga, lalu buat. Berlanjut di pembuat undian, yang menomori kupon dengan seri, QR verifikasi, dan lembar siap cetak.

## 3.70.0 — 2026-11-20

### Baru
- **Pembuat daftar harga untuk acara** (`/precario`, dan «Extras → Daftar harga…» di aplikasi Windows): pilih acara (yang sesuai waktu ini disarankan) dan barang dari katalog bergambar, ketik harga dalam mata uang negara Anda atau mata uang rekaan (koin…), lalu unduh PDF (atau gambar) siap cetak, dalam A5, A4, atau A3 dan dengan 24 desain galeri. Ada juga panduan baru: «Cara membuat daftar harga untuk acara».

## 3.69.0 — 2026-11-19

### Baru
- **Portugis Brasil** (`/pt-br`): situs, panduan, dan halaman hukum kini juga tersedia dalam bahasa Portugis Brasil, dengan kosakatanya sendiri, Kebijakan Privasi yang disesuaikan dengan LGPD Brasil, dan bahasa dipilih otomatis saat peramban berbahasa pt-BR. Portugis Portugal tetap sama, tanpa awalan di alamat.

## 3.68.0 — 2026-11-19

### Baru
- **Tiga panduan baru, per topik** (bukan per kelompok): cara memberi nomor tiket, cara menggelar pengundian yang dapat diverifikasi (menaut ke halaman «Pengundian») dan berapa tiket yang dibuat dengan harga berapa. Ada di «Semua panduan» (`/como-fazer`), dalam 22 bahasa.

## 3.67.0 — 2026-11-19

### Baru
- **Indeks panduan «Cara membuat»** (`/como-fazer`): satu halaman berisi semua panduan dengan ringkasan masing-masing; setiap panduan diakhiri tautan ke panduan lain. Ada juga di menu «Bantuan» («Semua panduan»).
- Panduan dan indeks memberi tahu Google jalurnya (Beranda › Cara membuat › panduan) agar dapat tampil di hasil pencarian.

## 3.66.0 — 2026-11-19

### Baru
- **Ajakan memberi komentar:** setelah mengunduh tiket undian, muncul (sekali per perangkat) pemberitahuan sederhana yang mengajak Anda meninggalkan komentar, anonim jika mau. Anda bisa menutupnya dengan “Nanti saja”.

## 3.65.0 — 2026-11-19

### Ditingkatkan
- **Situs yang lebih ringan dan lebih aman:** jika Anda hanya membuat tiket undian, kode yang diunduh 24 % lebih sedikit (panel admin, editor templat, dan halaman undian hanya dimuat saat dibuka). Situs kini juga mengirim header keamanan dan menjawab pemeriksa tautan serta pratinjau berbagi.

## 3.64.0 — 2026-11-19

### Baru
- **Cadangan mingguan data panel admin:** setiap Senin layanan menyimpan, di penyimpanan penyedia yang sama dengan database, salinan riwayat, target, catatan tindakan, komentar, dan teks SEO (8 minggu terakhir), dengan skrip untuk memulihkan.

## 3.63.0 — 2026-11-19

### Baru
- **Kinerja nyata situs di statistik:** panel admin menampilkan per hari berapa lama halaman muncul, seberapa banyak konten bergeser, dan berapa lama merespons klik, diukur di peramban pengunjung (ponsel dan komputer). Hanya tiga angka anonim per kunjungan; Kebijakan privasi diperbarui.

## 3.62.0 — 2026-11-19

### Baru
- **Asal kunjungan di statistik:** panel admin kini menampilkan dari mana kunjungan berasal, dalam kategori umum (pencarian, jejaring sosial, email, situs lain atau langsung) dan menurut kampanye (utm_source), untuk mengukur sebuah promosi. Alamat halaman asal dan IP tidak pernah disimpan; Kebijakan privasi diperbarui.

## 3.61.0 — 2026-11-19

### Baru
- **Catatan tindakan di panel admin:** siapa melakukan apa dan kapan di panel disimpan selama 400 hari (masuk, komentar yang dihapus atau disembunyikan, kunci API, teks SEO, target), tanpa data pengunjung atau kata sandi.

## 3.60.0 — 2026-11-19

### Baru
- **Target harian di panel admin:** pengelola menetapkan target per hari (sesi, pembuatan, nomor yang dibuat, unduhan…) dan melihat apakah hari terakhir mencapainya, rata-rata 7 hari terakhir, dan berapa hari target tercapai; laporan harian lewat email memuat bagian yang sama.

## 3.59.0 — 2026-11-19

### Baru
- **Status komentar di panel admin:** pengelola dapat menandai tiap komentar sebagai dibaca, favorit, atau disembunyikan (komentar yang disembunyikan hilang dari halaman publik tetapi tidak hilang permanen), memfilter menurut status, dan melihat berapa yang belum dibaca.

## 3.58.0 — 2026-11-19

### Baru
- **Kuota hosting gratis di panel admin:** terlihat berapa dari 750 jam Render per bulan yang sudah terpakai layanan (dengan proyeksi hingga akhir bulan) dan berapa ruang yang dipakai database di paket gratis Neon, dengan peringatan di laporan harian lewat email sebelum kuota habis.

## 3.57.0 — 2026-11-19

### Baru
- **Penanda versi pada grafik panel admin:** setiap grafik harian menandai hari ketika versi baru aplikasi tiba (dan laporan harian menyebut versi mana), sehingga kenaikan kesalahan atau waktu respons dapat dikaitkan dengan pembaruan penyebabnya.

## 3.56.0 — 2026-11-19

### Baru
- **Ringkasan mingguan dan bulanan lewat email untuk pengelola situs:** hari Senin tiba ringkasan minggu itu dan tanggal 1 ringkasan bulan itu, dengan total dibandingkan periode sebelumnya dan miniatur tiap hari. Dibaca dari riwayat permanen. Hanya hitungan.

## 3.55.0 — 2026-11-19

### Baru
- **Peringatan email instan untuk pengelola situs:** jika terjadi rentetan kesalahan server, restart mesin, memori mendekati batas, atau database tidak merespons, peringatan langsung tiba (tanpa menunggu laporan harian dan tanpa mengulang selama 6 jam). Hanya hitungan.

## 3.54.0 — 2026-11-19

### Baru
- **Riwayat permanen di panel admin:** setelah tengah malam ringkasan tiap hari disimpan, sehingga perkembangan harian kini menampilkan berbulan-bulan hingga 2 tahun (sebelumnya hanya 90 hari). Hanya hitungan, seperti bagian panel lainnya.

## 3.53.0 — 2026-11-19

### Baru
- **Laporan harian lewat email untuk pengelola situs:** setiap hari, tepat setelah tengah malam, sebuah email tiba berisi semua yang tercatat pada hari yang baru berakhir (penggunaan, audiens, kesalahan, dan sumber daya server), dibandingkan dengan rata-rata 7 hari sebelumnya, agar aplikasi bisa dipantau tanpa membuka panel. Hanya hitungan: tidak pernah data pengunjung.

## 3.52.0 — 2026-11-19

### Ditingkatkan
- **Komentar tanpa alamat IP:** sebagai ganti IP, hanya negara asal komentar yang disimpan (hanya pengelola situs yang melihatnya). Alamat IP tidak lagi disimpan: yang ada pada komentar sebelumnya telah dihapus dan Kebijakan privasi diperbarui.

## 3.51.0 — 2026-11-19

### Baru
- **Komentar:** halaman «Komentar» tempat semua orang melihat pendapat orang lain tentang pembuat undian, dan halaman untuk meninggalkan komentar Anda: bisa anonim atau menampilkan nama (tanpa nama tampil «Pengunjung no. …»). Alamat IP disimpan hanya untuk pengelola situs, untuk mencegah penyalahgunaan, tidak pernah ditampilkan, dan dihapus setelah 90 hari.
- **Laporkan masalah:** halaman baru untuk menjelaskan bug; saat menekan «Buka», bug dibuat langsung di GitHub proyek tanpa akun (IP Anda tidak dikirim dan informasi teknis peramban hanya jika Anda menyertakannya).
- Kedua halaman dan tombol «Komentar» serta «Laporkan masalah» terlihat jelas di header, menu, dan footer; Kebijakan privasi (22 bahasa) menjelaskan apa yang disimpan.

## 3.50.0 — 2026-11-18

### Ditingkatkan
- **Header yang menyesuaikan layar:** semua opsi rata kanan dalam satu baris tanpa celah, dan saat layar mengecil satu per satu masuk ke menu «burger» (mode terang/gelap dan tampilan lebih dulu, donasi terakhir). Di ponsel hanya tersisa nama aplikasi dan tombol menu, yang membuka halaman, bantuan, berbagi, dan pengaturan.

## 3.49.0 — 2026-11-18

### Baru
- **Panel dengan perkembangan hari demi hari:** tampilan baru «Evolusi harian» menampilkan, hingga 90 hari, semua yang disimpan server di basis data (sesi, pembuatan, nomor yang dibuat, bahasa, negara, tampilan, galeri, editor, API, permintaan, waktu respons, CPU dan memori…), dengan tren tiap indikator dan unduhan semuanya dalam CSV. Ini fitur panel pemilik: pengunjung tidak akan merasakan perbedaan.

## 3.48.0 — 2026-11-18

### Ditingkatkan
- **Menu «Bantuan» di header:** tutorial, video, dan panduan «Cara membuat» kini digabung dalam satu tab, «Bantuan». Header lebih pendek dan nama aplikasi selalu tampil utuh dalam satu baris, di bahasa dan ukuran layar apa pun.

## 3.47.0 — 2026-11-15

### Ditingkatkan
- **Galeri templat:** daftar desain tidak lagi terpotong atau salah tempat di beberapa tema; setiap hadiah punya nomornya; semua kotak teks menampilkan batas karakter (misalnya 12/50); dan tombol «Gunakan templat ini» tidak lagi menempel pada kotak terakhir.
- **Tanggal undian di kalender sendiri:** sebagai ganti kolom peramban (yang menampilkan «hh/bb/tttt» dan pemilih dalam bahasa yang berbeda dari situs), kini ada kalender dalam 22 bahasa, dengan bulan dan hari dalam bahasa yang dipilih, tanggal ditulis seperti cara bahasa itu menulisnya, hari pertama pekan yang benar, serta tombol «Hari ini» dan «Hapus». Bisa dipakai dengan keyboard (panah, Page Up/Down, Home/End, Enter, dan Esc).
- **«Tentang» yang lebih lengkap:** teksnya ditulis ulang dalam 22 bahasa dan menjelaskan untuk siapa generator ini, apa yang dilakukannya, apa yang dilakukan setelah mencetak, bagaimana ia menjaga privasi, dan di mana bisa dipakai.

## 3.46.0 — 2026-11-15

### Ditingkatkan
- **Tombol donasi lebih terlihat:** jika layanan punya tautan donasi, tombolnya kini tampil di header (di samping «Bagikan») dan, setelah file dibuat, dengan ajakan singkat. Tombol itu juga tetap ada di footer.

## 3.45.0 — 2026-11-14

### Ditingkatkan
- **Galeri templat dalam satu baris:** 24 desain kini dipilih dari kotak satu baris yang setiap opsinya menampilkan gambar mini templat, bukan daftar tombol yang panjang. Bisa dipakai dengan mouse, sentuhan, dan keyboard (panah, Home/End, satu huruf, Enter, dan Esc).

## 3.44.0 — 2026-11-14

### Ditingkatkan
- **Privasi:** hitungan penggunaan kini menyertakan negara kunjungan (hanya kodenya, disimpulkan oleh jaringan hosting; alamat IP tetap tidak disimpan). Kebijakan privasi menjelaskannya dalam 22 bahasa.

## 3.43.1 — 2026-11-14

### Ditingkatkan
- **Footer lebih rapi:** panduan «Cara membuat» kini hanya muncul di grup header; tidak lagi diulang di bagian bawah halaman.

## 3.43.0 — 2026-11-14

### Ditingkatkan
- **Tanggal undian di kalender:** di galeri templat Anda memilih tanggal di kalender lalu cara tampilnya pada kupon (31/12/2026, 31 Des 2026, 31 Desember 2026, atau dengan nama hari), dalam bahasa situs. Tetap bisa ditulis sendiri, kini hingga 60 karakter.
- **Teks lebih lebar:** halaman teks (panduan, tutorial, ketentuan…) kini memakai seluruh lebar halaman, dengan lebih sedikit baris dan paragraf.

## 3.42.0 — 2026-11-14

### Ditingkatkan
- **Header:** grup baru «Cara membuat», di samping tutorial, menghimpun panduan (sekolah, asosiasi, klub, pemadam kebakaran, pesta lingkungan, dan paroki). Tombol «Bagikan» pindah dari footer ke header, disorot, dan daftarnya menampilkan ikon WhatsApp, Telegram, Facebook, e-mail, dan «Salin tautan».

## 3.41.0 — 2026-11-14

### Ditingkatkan
- **Pratinjau otomatis:** saat Anda mengubah templat, angka, logo, atau kolom apa pun yang memengaruhi halaman akhir (nomor, angka, lembar, seri, warna, QR…), pratinjau dengan nomor asli diperbarui sendiri tanpa menekan “Pratinjau”. Jika ada yang salah, alasannya muncul di samping penampil, tanpa jendela pop-up.

## 3.40.0 — 2026-11-14

### Baru
- **3 hingga 10 hadiah di galeri:** di semua 24 desain galeri Anda memilih berapa hadiah pada kupon (3 hingga 10; sebelumnya paling banyak 3). Mulai 6 hadiah disusun dalam dua kolom. Juga di aplikasi Windows.

## 3.39.0 — 2026-11-13

### Baru
- **Aplikasi Windows 2.7:** galeri dan editor templat kini menerima Latin diperluas, Vietnam, Yunani, Sirilik, Mandarin, Jepang, dan Korea, seperti situs sejak 3.37 (Hindi, Arab, dan Ibrani belum ada). Unduh dari halaman Changelog.

## 3.38.0 — 2026-11-13

### Baru
- **Tombol «Bagikan»:** di bagian bawah halaman dan, setelah berkas dibuat, di kartu penyerahan. Membuka daftar singkat (menu bagikan ponsel atau komputer, WhatsApp, Telegram, Facebook, email, dan «Salin tautan») agar organisasi, sekolah, dan panitia perayaan lain mengenal pembuat undian ini. Tautannya hanya berisi alamat situs dalam bahasa yang dipakai: tanpa pelacakan dan tidak ada yang disimpan. Ada topik di tutorial dan videonya.

## 3.37.0 — 2026-11-13

### Baru
- **Lebih banyak huruf di galeri dan editor templat:** teks kini dapat memakai Latin diperluas (Polandia, Ceko, Rumania, Turki…), **Vietnam, Yunani, Sirilik (Rusia, Ukraina)**, serta **Mandarin, Jepang, dan Korea**. Hindi, Arab, dan Ibrani belum ada (membutuhkan teknologi penulisan yang tidak dimiliki pembuat PDF) dan menampilkan peringatan, bukan gambar yang rusak. Di PDF hanya teks yang diketik pengguna yang berubah; yang sebelumnya sudah sama tetap sama.

## 3.36.0 — 2026-11-13

### Baru
- **Panduan «Cara membuat» untuk gereja:** «Untuk gereja» (tautan di bagian bawah), berisi langkah demi langkah membuat undian gereja: perayaan, bazar, perbaikan, bingkisan Natal, dan sekolah minggu. Tersedia dalam 22 bahasa dan mengingatkan untuk bertanya ke pemerintah setempat apakah undian memerlukan izin.

## 3.35.0 — 2026-11-13

### Baru
- **Aplikasi Windows 2.6:** menu «Extras» mendapat «Simpan permintaan…» dan «Buka permintaan…» (berkas .rifas berisi nomor, nama, seri, warna, dan tanda potong, tanpa templat dan jalur), editor templat bisa menambahkan gambar (PNG atau JPG), dan «Tampilan → Visual» berkembang dari 2 menjadi 14 tema situs (hanya warna). Termasuk juga yang datang sejak 2.4: editor, 24 desain galeri, dan 22 bahasa.

## 3.34.0 — 2026-11-13

### Baru
- **Tiga panduan «Cara membuat» baru:** «Untuk klub», «Untuk pemadam kebakaran» dan «Untuk pesta warga» (tautan di bagian bawah), berisi langkah demi langkah membuat undian di setiap kasus. Tersedia dalam 22 bahasa dan mengingatkan untuk bertanya ke pemerintah setempat apakah undian memerlukan izin.

## 3.33.0 — 2026-11-13

### Baru
- **API publik untuk batch** (`/api/v1`, dengan Swagger di `/api/v1/docs`): memungkinkan program lain membuat beberapa pekerjaan tiket undian dari satu templat, dengan kunci, kuota harian dan batasan. Pengguna situs selalu didahulukan.
- **Empat bahasa baru:** Katalan, Ukraina, Indonesia dan Vietnam. Situs dan aplikasi Windows kini tersedia dalam 22 bahasa, lengkap dengan tutorial, ketentuan, privasi, panduan cara dan tangkapan layar.
- **Teks untuk mesin pencari dapat diedit per bahasa:** pemilik mengedit judul, deskripsi dan panduan setiap bahasa di panel admin, disimpan di basis data dan tanpa deploy baru.

## 3.32.0 — 2026-11-13

### Baru
- **20 templat baru di galeri (total 24):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Semuanya digambar dari nol untuk proyek ini, dengan kupon, di situs dan di aplikasi Windows (yang galerinya menjadi daftar tarik-turun).

## 3.31.0 — 2026-11-13

### Baru
- **Editor templat v2:** urungkan dan ulangi (Ctrl+Z, Ctrl+Y), gandakan (Ctrl+D), ubah urutan gambar, tambahkan logo Anda (PNG atau JPG) dan **bagikan desain lewat tautan**: disimpan 90 hari setelah akses terakhir, tanpa gambar dan tanpa data tentang siapa yang membagikan (hanya muncul jika layanan memiliki basis data). Kebijakan Privasi menyebutkannya.
- **Aplikasi Windows 2.5:** mendapat editor templat (menu Tambahan) dan beralih ke Python 3.15.

### Ditingkatkan
- Changelog memiliki tautan untuk mengunduh aplikasi Windows.

## 3.30.0 — 2026-11-12

### Baru
- **Halaman «cara membuat»:** dua panduan tertulis, «Untuk sekolah» dan «Untuk organisasi» (tautan di bagian bawah), dengan langkah demi langkah menyelenggarakan undian: merancang tiket, satu seri per kelas atau penjual, mencetak dengan tanda potong, memantau penjualan dan mengadakan pengundian yang dapat diverifikasi. Tersedia dalam semua 18 bahasa dan mengingatkan Anda untuk menanyakan ke otoritas setempat apakah undian memerlukan izin.

## 3.29.0 — 2026-11-12

### Ditingkatkan
- **Iklan di samping:** saat iklan aktif (untuk sekarang belum), di layar lebar iklan muncul di kedua sisi konten, satu di tiap sisi, tetap di tempat dan tanpa menggeser halaman; di layar lain hanya ada satu blok di akhir halaman. Iklan tetap tidak pernah muncul di editor, di berkas yang dibuat atau di aplikasi Windows.

## 3.28.0 — 2026-11-12

### Baru
- **Iklan Google (disiapkan, dimatikan):** situs dapat menampilkan blok iklan Google (AdSense) di akhir beranda, tutorial, «Tentang», pengundian dan changelog. Iklan tidak pernah muncul di editor, di berkas yang dibuat, di verifikasi tiket, di dasbor atau di aplikasi Windows, dan di Wilayah Ekonomi Eropa serta Britania Raya hanya setelah Anda memilih pada pesan persetujuan Google. Kebijakan Privasi menyebutkannya, dalam 18 bahasa, saat iklan aktif; untuk sekarang iklan mati sampai pemilik layanan mengaturnya.

## 3.27.0 — 2026-11-12

### Baru
- **Editor templat:** sebagai ganti templat Canva, rancang tiket di situs (halaman «Editor templat», ditautkan dari langkah 1): tambahkan teks, persegi panjang, garis dan nomor 0001 (sekali, atau dua kali jika ada kupon), seret setiap elemen ke tempatnya dengan mouse atau tombol panah, ubah warna, ukuran dan latar belakang, lalu tekan «Gunakan templat ini». Layar memakai font Vera, sama dengan PDF, sehingga yang Anda lihat adalah yang Anda dapat; draf hanya tersimpan di browser. Teks tidak boleh berisi urutan seperti 0123 yang akan dikira program sebagai nomor tiket (layar dan server akan memperingatkan Anda).

## 3.26.0 — 2026-11-12

### Baru
- **Lima tema baru:** Halloween, Pantai, Koran tua, Terminal hijau dan Poster sirkus, masing-masing terang dan gelap. Situs kini memiliki 14 tema; tata letaknya sama di semuanya (hanya warna dan gaya yang berubah).

## 3.25.0 — 2026-11-08

### Baru
- **Satu alamat per bahasa untuk mesin pencari:** setiap bahasa memiliki alamatnya sendiri (/en, /ja/tutorial…) dengan judul, deskripsi dan teks dalam bahasa itu, dan situs memberi tahu Google versi mana yang setara (hreflang). Bahasa Portugis tetap di /. Bahasa yang dipilih kini terlihat di bilah alamat.

## 3.24.1 — 2026-11-08

### Ditingkatkan
- **Kotak centang rata:** «Satu warna per seri» dan kotak centang lainnya kini berada di samping teksnya, bukan di ujung kartu.

## 3.24.0 — 2026-11-08

### Ditingkatkan
- **Tutorial dengan tangkapan layar situs:** topik tutorial dasar kini menampilkan situs itu sendiri, dalam semua 18 bahasa, bukan aplikasi Windows.

## 3.23.0 — 2026-11-08

### Baru
- **Tutorial dan video untuk setiap fitur:** tutorial mendapat satu topik per fitur (seri, daftar dan lembar kontrol, tanda potong, galeri, merek Anda, QR, pengundian, simpan dan bagikan, pasang sebagai aplikasi, tema), masing-masing dengan video singkat yang direkam di antarmuka itu sendiri, dalam bahasa Portugis dan Inggris.
- **Changelog, Ketentuan, Privasi dan Kontak dalam 18 bahasa:** teks muncul dalam bahasa yang dipilih. Changelog memiliki ringkasan terjemahan setiap versi (yang lengkap dalam bahasa Portugis); teks hukum adalah terjemahan tanpa tinjauan penutur asli dan versi Portugis berlaku jika ada perbedaan.
- **Aplikasi Windows 2.4** dengan yang diperoleh situs sejak 3.10: menu «Tambahan» berisi seri, awalan dan warna per seri, nomor yang dilewati, warna nomor, logo, tanda potong, galeri templat, pengundian yang dapat diverifikasi serta ekspor daftar (CSV) dan lembar kontrol; ditambah tampilan Natal otomatis pada bulan Desember. QR verifikasi dan pemasangan sebagai aplikasi tetap hanya di situs.

## 3.22.0 — 2026-11-08

### Ditingkatkan
- **Kontras 9 tema diukur sungguhan:** tes di browser mengukur teks terhadap piksel latar belakang yang sebenarnya, dalam mode terang dan gelap (WCAG AA), dan yang gagal sudah diperbaiki.
- Nomor langkah dekoratif yang besar tidak lagi dibacakan oleh pembaca layar.

## 3.21.0 — 2026-11-08

### Baru
- **Pengundian yang dapat diverifikasi** (halaman «Pengundian»): mengundi nomor dari sebuah rentang (dengan nomor yang dilewati) sehingga siapa pun dapat mengulanginya dan mendapat hasil yang sama, memakai benih publik. Berjalan di browser Anda dan «Salin tautan» membagikan pengundian yang sama.
- Metodenya didokumentasikan langkah demi langkah, dengan implementasi acuan yang menghasilkan nomor yang sama dengan situs.

## 3.20.0 — 2026-11-08

### Baru
- **QR pada setiap tiket:** kode QR verifikasi di sudut setiap tiket (templat satu tiket), dengan opsi sudut dan ukuran. Memindainya membuka halaman yang menegaskan bahwa layanan ini menerbitkan kode itu untuk tiket tersebut. Ditandatangani dengan kunci yang hanya dimiliki server; tidak ada yang disimpan di basis data. Ini tidak membuktikan pembayaran atau kemenangan.
- Hanya muncul jika pemilik layanan menetapkan kuncinya. Permintaan dengan QR dibatasi 10.000 nomor.

## 3.19.0 — 2026-11-08

### Baru
- **Merek Anda:** warna nomor (templat apa pun; warna seri menang) dan **logo** organisasi Anda pada setiap tiket (PNG atau JPG hingga 2 MB, templat satu tiket), dengan sudut dan ukuran (10 sampai 40 %). PNG mempertahankan transparansinya.
- Logo hanya tersimpan di sesi (terhapus bersamanya dan dengan «Bersihkan semua») dan tampil di pratinjau.

## 3.18.0 — 2026-11-08

### Baru
- **Galeri templat:** pilih salah satu dari empat desain (Bosque, Quermesse, Natal dan Gala), tulis judul, organisasi, hingga tiga hadiah dan tanggal, periksa pratinjau lalu tekan «Gunakan templat ini»: templat dan angka sudah siap. Setiap desain adalah tiket dengan kupon.
- Desain ini orisinal untuk proyek ini, dengan font bebas Vera. Font hanya memiliki alfabet Latin: huruf lain menampilkan peringatan.

## 3.17.0 — 2026-11-08

### Baru
- **Tanda potong:** kotak centang di panel lembar (templat satu tiket) menggambar garis pendek di margin, memperpanjang setiap garis potong. Membutuhkan margin minimal 3 mm.
- **Kupon** (nomor dua kali di setiap tiket) sudah berfungsi: kini diuji dan didokumentasikan.
- **Bleed** sudah dihormati: jika PDF Canva memiliki TrimBox lebih kecil daripada halaman, tiketnya hanya yang berada di dalamnya.

## 3.16.0 — 2026-11-08

### Baru
- **Ekspor daftar tiket (CSV):** berkas untuk Excel atau Calc, satu tiket per baris (seri, nomor dan kolom Nama, Kontak dan Lunas yang kosong), dengan memperhatikan awalan, seri dan nomor yang dilewati.
- **Lembar kontrol penjualan (PDF):** tabel A4 untuk dicetak dan diisi tangan (36 tiket per halaman, dengan kotak «lunas»). Untuk bahasa yang hurufnya tidak dapat ditulis PDF, judulnya keluar dalam bahasa Inggris.
- Tidak ada yang disimpan di server: daftar hanya berasal dari formulir.

## 3.15.0 — 2026-11-08

### Baru
- **Seri dan awalan:** teks sebelum angka (A- menghasilkan A-0001). Dengan beberapa seri yang dipisahkan koma, masing-masing mengulang rentang dan mendapat PDF sendiri. Awalan dapat berisi huruf, spasi, titik, tanda hubung dan garis miring (hingga 6 karakter, tanpa angka).
- **Lewati nomor:** 13, 100-110 menghapus nomor-nomor itu dari urutan (ringkasan, berkas dan verifikasi hanya menghitung yang dicetak).
- **Satu warna untuk setiap seri.**
- Semua ini juga ikut dalam «Salin tautan» dan di pratinjau.

## 3.14.0 — 2026-11-08

### Baru
- **Pasang sebagai aplikasi (PWA):** pasang situs di ponsel atau komputer; kerangka aplikasi terbuka bahkan saat luring (pembuatan tetap memerlukan server). Service worker sederhana hanya menyimpan halaman, berkas aplikasi dan teks antarmuka, dan tidak pernah menyentuh berkas Anda atau permintaan pembuatan.

## 3.13.0 — 2026-11-08

### Baru
- **Ingat berkas angka:** yang kembali tahun depan tidak perlu mengulang. Berkas hanya tersimpan di browser Anda (tidak pernah di server) dan dipakai lagi dengan templat baru; memilih yang lain menggantinya dan «Bersihkan semua» menghapusnya.
- **Salin tautan:** tombol yang menyalin tautan berisi nilai formulir (dari, sampai, mode, maksimum per berkas, kertas, margin dan nama). Siapa pun yang membukanya melihat nilai yang sama; berkas tidak pernah ikut dalam tautan.

## 3.12.0 — 2026-11-08

### Baru
- Halaman **Ketentuan penggunaan**, **Kebijakan privasi** dan **Kontak**, ditautkan di bagian bawah. Ini versi sementara, yang perlu ditinjau dengan dukungan hukum sebelum layanan memungut biaya apa pun.
- **Tombol donasi** di bagian bawah: hanya muncul jika pemilik menetapkan tautannya. Email kontak dan nama penanggung jawab juga berasal dari konfigurasi server, tidak pernah dari kode.

## 3.11.0 — 2026-11-08

### Baru
- **Corong penggunaan** di panel admin: berapa banyak peristiwa pada setiap tahap (sesi, templat, angka, pratinjau, pembuatan, unduhan) dan berapa bagian dari tahap sebelumnya yang sampai ke tahap berikutnya. Menunjukkan di mana orang berhenti. Menghitung peristiwa, bukan orang.

## 3.10.0 — 2026-11-08

### Baru
- Halaman ini: **Changelog**, berisi semua yang berubah, versi demi versi.
- Pada bulan **Desember** tema visual otomatis adalah **Natal** (bagi yang belum pernah memilih). Memilih tema lain tetap diingat.

### Ditingkatkan
- Satu dependensi lebih sedikit di server (`python-multipart` tidak lagi dipakai: berkas datang sebagai isi mentah).

## 3.9.0 — 2026-11-08

### Baru
- Tata letak yang dirancang untuk **layar besar** (4K, ultra lebar) dan **ponsel terbaru**: header ringkas dan tombol 44 px.
- Pratinjau menampilkan gambar saat browser tidak dapat menampilkan PDF di dalam halaman (Chrome di Android).
- Panel admin mencatat **jenis layar** (kelas, ukuran, keluarga) tanpa menyimpan data pribadi apa pun.
- Layanan memanggil dirinya sendiri setiap 10 menit agar tidak tertidur.

## 3.8.0 — 2026-11-08

### Baru
- **Panel admin** (hanya pemilik, dengan kata sandi) dengan grafik dan penjelasan tentang sistem dan penggunaan: hanya agregat, tidak pernah data pribadi.

## 3.7.0 — 2026-11-08

### Baru
- **SEO**: judul, deskripsi dan teks per halaman, `robots.txt`, `sitemap.xml` dan 404 sungguhan untuk halaman yang tidak ada.

## 3.6.0 — 2026-11-08

### Ditingkatkan
- Situs mengirim **satu berkas JavaScript**, diobfuskasi dan dikompresi sebelumnya: yang dikirim jauh lebih kecil daripada sebelumnya.

## 3.5.0 — 2026-11-08

### Baru
- Tema visual **Matrix Gamer**: karakter hijau berjatuhan dan cahaya neon.

## 3.4.0 — 2026-11-08

### Ditingkatkan
- Gaya beralih ke **Sass** dan dikirim sebagai **satu CSS**. Struktur halaman sama di setiap tema: tema hanya mengubah warna dan format.

## 3.3.0 — 2026-11-07

### Baru
- **Tema visual**: Premiado (tampilan bawaan baru) dan tujuh lainnya (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala dan Natal), masing-masing terang dan gelap.
- Ikon aplikasi baru.
