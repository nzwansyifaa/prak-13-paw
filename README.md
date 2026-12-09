# Praktikum 13 PAW: AI pada Aplikasi Web

Nazwa Nasyifaa Mega — NIM 124140169 — Kelas RA

Nilai A = 9 dan B = 6. Tema website UTS adalah Portofolio Proyek.

## Isi

- `app/ai.py` — model `TeksIn` dan `Ringkasan`, fungsi `tanya_llm`, prompt
  sistem, endpoint `POST /ringkas`, saran kategori item, pembatas
  5 permintaan per menit per IP, dan umpan balik.
- `app/main.py` — API Tugas 3 dari Praktikum 12 yang ditambah router AI.
- `web/app/ringkas/page.js` — halaman Next.js dengan keadaan memuat, tombol
  Batal, label "Dibuat AI", hasil yang bisa diedit, dan pesan galat.
- `frontend/` — website UTS React dengan tombol saran kategori AI pada
  halaman Tambah Proyek.
- `docs/analisis-ml.md` — analisis fitur ML dan aturan biasa.
- `docs/risiko-ai.md` — risiko fitur AI dan pengendaliannya.
- `docs/pilihan-alat.md` — alasan memilih alat dengan tiga pertanyaan.
- `docs/124140169_TUGAS4_PEMWEB.pdf` — dokumen Bagian 4 Nomor 4.

## Menjalankan API

Salin `.env.example` menjadi `.env`. Tanpa model sungguhan, gunakan
`LLM_MODE=tiruan`. Untuk Ollama, jalankan `ollama pull llama3.2`, lalu isi
`LLM_MODE=sungguhan` dan `LLM_BASE_URL=http://localhost:11434/v1`.
Kunci API penyedia hanya diisi di `.env` dan tidak di-commit.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn main:app --reload
```

Dokumentasi API tersedia di `http://localhost:8000/docs`.

## Menjalankan antarmuka

Next.js:

```bash
cd web
npm install
npm run dev
```

Buka `http://localhost:3000/ringkas`.

React UTS:

```bash
cd frontend
npm install
npm run dev
```

Buka `http://localhost:5173/tambah`.

## Pengujian

```bash
pip install -r requirements-dev.txt
pytest
cd frontend && npm test && npm run build
cd ../web && npm run build
```
