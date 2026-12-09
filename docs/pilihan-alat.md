# Alasan Memilih Alat AI

Alat yang dipilih adalah layanan model bahasa yang kompatibel dengan
OpenAI API, dipanggil dari FastAPI melalui `httpx`. Untuk pengembangan lokal,
alat ini dapat berupa Ollama dengan model `llama3.2`. Mode tiruan tetap
disediakan agar kontrak API dan antarmuka dapat diuji tanpa model sungguhan.

## Tiga pertanyaan pemilihan alat

### 1. Apakah masalahnya memang membutuhkan pemahaman bahasa?

Ya. Judul dan teknologi proyek ditulis bebas, sehingga saran kategori dan
ringkasan pengumuman membutuhkan pemahaman konteks bahasa. Fitur yang
hasilnya pasti, seperti pencarian kata kunci dan filter tahun, tetap memakai
aturan biasa.

### 2. Data apa yang dikirim, dan apakah aman?

Yang dikirim hanya judul, teknologi, deskripsi singkat, atau teks pengumuman
yang memang ingin diringkas. Kunci API disimpan di `.env` server dan tidak
pernah dikirim ke browser. Pengguna tetap harus menghindari memasukkan data
pribadi atau rahasia ke teks yang dikirim ke layanan AI.

### 3. Apa yang terjadi bila model salah, lambat, atau tidak tersedia?

Keluaran model divalidasi Pydantic. Format yang tidak valid atau layanan yang
gagal dihubungi menghasilkan HTTP 502. Antarmuka menampilkan keadaan memuat,
tombol Batal, label "Dibuat AI", dan hasil yang bisa diedit. Permintaan AI
juga dibatasi 5 kali per menit per IP untuk mengendalikan biaya dan beban.
