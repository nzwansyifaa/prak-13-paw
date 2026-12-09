import { useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi.js'
import './Tambah.css'

const AWAL = { judul: '', kategori: 'Web', teknologi: '', tahun: '2026', tautan: ''}
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export default function Tambah() {
  const { tambah } = useKoleksi()
  const navigate = useNavigate()
  const [form, setForm] = useState(AWAL)
  const [galat, setGalat] = useState('')
  const [saran, setSaran] = useState(null)
  const [memuatAi, setMemuatAi] = useState(false)
  const [galatAi, setGalatAi] = useState('')
  const pengendali = useRef(null)

  const ubah = (e) => setForm({ ...form, [e.target.name]: e.target.value })

  const mintaSaranAi = async () => {
    const controller = new AbortController()
    pengendali.current = controller
    setMemuatAi(true)
    setGalatAi('')
    try {
      const respons = await fetch(`${API_URL}/item/saran-kategori`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ judul: form.judul, teknologi: form.teknologi, deskripsi: '' }),
        signal: controller.signal,
      })
      const data = await respons.json().catch(() => null)
      if (!respons.ok) {
        if (respons.status === 502) throw new Error('Layanan AI sedang tidak dapat dihubungi. Coba lagi nanti.')
        if (respons.status === 429) throw new Error('Terlalu banyak permintaan. Tunggu satu menit lalu coba lagi.')
        throw new Error(data?.detail?.[0]?.msg || data?.detail || 'Saran AI gagal dimuat.')
      }
      setSaran(data)
      setForm((sebelumnya) => ({ ...sebelumnya, kategori: data.kategori }))
    } catch (err) {
      setGalatAi(err.name === 'AbortError' ? 'Permintaan AI dibatalkan.' : err instanceof TypeError ? 'Server tidak dapat dihubungi. Pastikan FastAPI berjalan.' : err.message)
    } finally {
      setMemuatAi(false)
      pengendali.current = null
    }
  }

  const simpan = async (e) => {
    e.preventDefault()
    if (form.judul.trim().length < 3) {
      setGalat('Judul wajib diisi, minimal 3 karakter.')
      return
    }
    try {
      await tambah({ ...form, judul: form.judul.trim() })
      navigate('/koleksi')
    } catch (err) {
      setGalat(err.message)
    }
  }

  return (
    <form className="formulir" onSubmit={simpan} noValidate>
      <h1>Tambah Proyek</h1>

      <label htmlFor="judul">Judul</label>
      <input id="judul" name="judul" value={form.judul} onChange={ubah} />
      {galat && <p role="alert">{galat}</p>}

      <label htmlFor="teknologi">Teknologi</label>
      <input id="teknologi" name="teknologi" value={form.teknologi} onChange={ubah} />

      <div>
        <button type="button" onClick={mintaSaranAi} disabled={memuatAi}>
          {memuatAi ? 'Meminta saran...' : 'Minta saran kategori AI'}
        </button>
        {memuatAi && (
          <>
            <span role="status"> Sedang memuat, biasanya selesai dalam beberapa detik. </span>
            <button type="button" onClick={() => pengendali.current?.abort()}>Batal</button>
          </>
        )}
      </div>
      {galatAi && <p role="alert">{galatAi}</p>}
      {saran && (
        <section aria-label="Hasil saran AI">
          <strong>{saran.label}</strong>
          <p>
            Saran kategori: {saran.kategori} dengan keyakinan {Math.round(saran.keyakinan * 100)}%.
            {' '}{saran.alasan}
          </p>
          {saran.keyakinan < 0.6 && (
            <p>Keyakinan model rendah. Periksa dan pilih kategori secara manual sebelum menyimpan.</p>
          )}
        </section>
      )}

      <label htmlFor="kategori">Kategori</label>
      <select id="kategori" name="kategori" value={form.kategori} onChange={ubah}>
        <option>Web</option>
        <option>Aplikasi</option>
        <option>Desain</option>
      </select>
      <p>Kategori dari AI tetap bisa diubah sebelum proyek disimpan.</p>

      <label htmlFor="tahun">Tahun</label>
      <select id="tahun" name="tahun" value={form.tahun} onChange={ubah}>
        <option value="2024">2024</option>
        <option value="2025">2025</option>
        <option value="2026">2026</option>
      </select>

      <label htmlFor="tautan">Tautan</label>
      <input id="tautan" name="tautan" value={form.tautan} onChange={ubah} />

      <button type="submit">Simpan</button>
    </form>
  )
}
