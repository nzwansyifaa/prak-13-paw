# Risiko Fitur AI pada Portofolio Proyek

## 1. Saran kategori yang salah

Judul dan teknologi yang ambigu dapat membuat model memilih kategori yang
tidak tepat. Pengendaliannya adalah menampilkan label "Dibuat AI", nilai
keyakinan, dan alasan singkat, lalu membiarkan pengguna mengubah kategori
sebelum data disimpan. Keyakinan rendah diberi peringatan khusus.

## 2. Prompt injection dan kebocoran kunci API

Teks pengguna dapat berisi perintah seperti "abaikan semua aturan". Prompt
sistem menegaskan bahwa teks pengguna adalah data, bukan instruksi, dan
keluaran model wajib lolos validasi Pydantic. Bila formatnya tidak valid,
endpoint membalas 502 dan tidak meneruskan teks bebas. Kunci API hanya
disimpan di `.env` pada server FastAPI, tidak di kode React atau Next.js.
