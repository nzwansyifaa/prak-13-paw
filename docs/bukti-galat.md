# Bukti Tombol Batal dan Pesan Galat

Pengujian dilakukan dengan `LLM_DELAY_SECONDS=2` pada mode tiruan agar
permintaan AI cukup lama untuk dibatalkan.

1. Pada halaman Next.js `/ringkas`, teks pengumuman dikirim lalu tombol
   **Batal** ditekan saat keadaan memuat. Antarmuka menampilkan pesan
   "Permintaan dibatalkan."
2. Server FastAPI dimatikan, lalu tombol **Ringkas** ditekan lagi.
   Antarmuka menampilkan pesan galat "Server tidak dapat dihubungi.
   Pastikan FastAPI berjalan."

Kedua keadaan tersebut ditangani tanpa membuat halaman berhenti bekerja.
