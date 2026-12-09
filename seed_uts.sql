-- Data awal portofolio proyek dari website UTS.
INSERT INTO kategori (nama) VALUES
  ('Web'),
  ('Aplikasi'),
  ('Desain')
ON CONFLICT (nama) DO NOTHING;

INSERT INTO item (judul, kategori_id, teknologi, tahun, tautan)
SELECT data.judul, k.id, data.teknologi, data.tahun, data.tautan
FROM (
  VALUES
    ('Tugas 2 Pra Kaderisasi', 'Web', 'HTML, CSS', 2025, 'https://github.com/nzwansyifaa/Tugas-2-Pra-Kaderisasi'),
    ('Tugas 2 PAW', 'Web', 'HTML', 2026, 'https://github.com/nzwansyifaa/pemweb'),
    ('Praktikum PAW', 'Web', 'JavaScript, CSS, HTML', 2026, 'https://github.com/nzwansyifaa/pemrograman_web_itera_124140169'),
    ('Tugas 3 PAW', 'Web', 'HTML, CSS', 2026, 'https://github.com/nzwansyifaa/task_3'),
    ('Aplikasi Perpustakaan', 'Aplikasi', 'HTML, CSS', 2025, 'https://github.com/nzwansyifaa/library_app'),
    ('Sistem Kasir Sederhana', 'Web', 'HTML, CSS', 2024, 'https://github.com/nzwansyifaa/cashier'),
    ('Sistem Todo List', 'Web', 'HTML, CSS', 2024, 'https://github.com/nzwansyifaa/todo_system'),
    ('Aplikasi Blog', 'Aplikasi', 'HTML, CSS', 2026, 'https://github.com/nzwansyifaa/blog_app'),
    ('Aplikasi E-commerce', 'Aplikasi', 'HTML, CSS', 2024, 'https://github.com/nzwansyifaa/ecommerce_app'),
    ('Sistem Rak Buku Pribadi', 'Web', 'HTML, CSS', 2024, 'https://github.com/nzwansyifaa/personal_bookshelf')
) AS data(judul, kategori, teknologi, tahun, tautan)
JOIN kategori AS k ON k.nama = data.kategori
WHERE NOT EXISTS (
  SELECT 1 FROM item WHERE item.judul = data.judul
);
