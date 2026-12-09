import { useCallback, useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

const API = import.meta.env.VITE_API_URL ?? 'http://localhost:8000'

async function bacaRespons(res) {
  const data = await res.json().catch(() => null)
  if (!res.ok) {
    const pesan = data?.detail?.[0]?.msg ?? data?.detail ?? `Gagal menghubungi API (status ${res.status})`
    throw new Error(pesan)
  }
  return data
}

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const muat = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const res = await fetch(`${API}/item`)
      setItems(await bacaRespons(res))
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    muat()
  }, [muat])

  const tambah = async (item) => {
    const res = await fetch(`${API}/item`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...item, tahun: Number(item.tahun) }),
    })
    const baru = await bacaRespons(res)
    setItems((lama) => [...lama, baru])
    return baru
  }

  const ubah = async (id, item) => {
    const res = await fetch(`${API}/item/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...item, tahun: Number(item.tahun) }),
    })
    const terbaru = await bacaRespons(res)
    setItems((lama) => lama.map((x) => (x.id === terbaru.id ? terbaru : x)))
    return terbaru
  }

  const hapus = async (id) => {
    const res = await fetch(`${API}/item/${id}`, { method: 'DELETE' })
    if (!res.ok) await bacaRespons(res)
    setItems((lama) => lama.filter((item) => item.id !== id))
  }

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, ubah, hapus, muat }}>
      {children}
    </KoleksiContext.Provider>
  )
}
