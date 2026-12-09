# Analisis Fitur Machine Learning

## Fitur yang cocok untuk machine learning

Saran kategori proyek cocok memakai machine learning karena judul dan teknologi
ditulis bebas oleh pengguna. Model dapat memahami hubungan kata seperti
"React", "FastAPI", "Android", atau "Figma" dengan kategori Web, Aplikasi,
atau Desain, termasuk ketika susunan katanya tidak selalu sama.

- Jenis tugas: klasifikasi teks multikelas.
- Masukan: judul proyek, teknologi, dan deskripsi singkat bila ada.
- Keluaran: kategori `Web`, `Aplikasi`, atau `Desain`, nilai keyakinan
  0 sampai 1, dan alasan singkat.

## Fitur yang cukup dengan aturan biasa

Pencarian dan penyaringan koleksi cukup memakai aturan biasa, misalnya
mencocokkan kata kunci serta menyaring berdasarkan kategori dan tahun yang
dipilih pengguna. Hasilnya harus pasti dan mudah dijelaskan, sehingga model
machine learning tidak memberi keuntungan yang sebanding dengan risikonya.

## Keyakinan model rendah

Bila keyakinan di bawah 60%, aplikasi menampilkan peringatan bahwa saran AI
belum pasti. Kategori tetap dapat diubah melalui pilihan manual, dan pengguna
diminta memeriksanya sebelum menyimpan. Saran tidak disimpan otomatis sebagai
keputusan akhir.
