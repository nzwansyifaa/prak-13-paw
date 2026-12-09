"use client";

import { useRef, useState } from "react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState(null);
  const [poin, setPoin] = useState([]);
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const [umpanBalik, setUmpanBalik] = useState("");
  const pengendali = useRef(null);

  async function ringkas() {
    const controller = new AbortController();
    pengendali.current = controller;
    setMemuat(true);
    setGalat("");
    setUmpanBalik("");
    try {
      const respons = await fetch(`${API_URL}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });
      const data = await respons.json().catch(() => null);
      if (!respons.ok) {
        if (respons.status === 502) {
          throw new Error("Layanan AI sedang tidak dapat dihubungi. Coba lagi nanti.");
        }
        if (respons.status === 429) {
          throw new Error("Terlalu banyak permintaan. Tunggu satu menit lalu coba lagi.");
        }
        throw new Error(data?.detail?.[0]?.msg || data?.detail || "Permintaan gagal diproses.");
      }
      setHasil(data);
      setPoin(data.poin);
    } catch (error) {
      if (error.name === "AbortError") {
        setGalat("Permintaan dibatalkan.");
      } else {
        setGalat(error instanceof TypeError ? "Server tidak dapat dihubungi. Pastikan FastAPI berjalan." : error.message);
      }
    } finally {
      setMemuat(false);
      pengendali.current = null;
    }
  }

  async function kirimUmpanBalik(berguna) {
    try {
      const respons = await fetch(`${API_URL}/umpan-balik`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ berguna, konteks: "ringkasan" }),
      });
      if (!respons.ok) throw new Error();
      setUmpanBalik("Terima kasih, umpan balik tersimpan.");
    } catch {
      setUmpanBalik("Umpan balik belum dapat disimpan.");
    }
  }

  return (
    <main style={{ maxWidth: 760, margin: "40px auto", padding: 24 }}>
      <h1>Ringkas pengumuman</h1>
      <p>Tempel pengumuman, lalu periksa dan edit hasil AI sebelum digunakan.</p>
      <label htmlFor="teks">Teks pengumuman</label>
      <textarea
        id="teks"
        value={teks}
        onChange={(event) => setTeks(event.target.value)}
        rows={10}
        style={{ display: "block", width: "100%", margin: "8px 0 16px", padding: 12 }}
        placeholder="Minimal 50 karakter"
      />
      <div style={{ display: "flex", gap: 12, alignItems: "center" }}>
        <button type="button" onClick={ringkas} disabled={memuat}>
          {memuat ? "Meringkas..." : "Ringkas"}
        </button>
        {memuat && (
          <>
            <span role="status">Sedang memuat, biasanya selesai dalam beberapa detik.</span>
            <button type="button" onClick={() => pengendali.current?.abort()}>
              Batal
            </button>
          </>
        )}
      </div>
      {galat && (
        <p role="alert" style={{ color: "#b00020" }}>
          {galat}
        </p>
      )}
      {hasil && (
        <section style={{ marginTop: 28, border: "1px solid #d8c58a", padding: 18 }}>
          <strong>{hasil.label}</strong>
          <p>Kategori: {hasil.kategori}</p>
          {poin.map((item, indeks) => (
            <label key={indeks} style={{ display: "block", marginBottom: 12 }}>
              Poin {indeks + 1}
              <textarea
                value={item}
                onChange={(event) =>
                  setPoin((sebelumnya) =>
                    sebelumnya.map((nilai, i) => (i === indeks ? event.target.value : nilai)),
                  )
                }
                rows={3}
                style={{ display: "block", width: "100%", marginTop: 6, padding: 10 }}
              />
            </label>
          ))}
          <p>Apakah ringkasan ini berguna?</p>
          <div style={{ display: "flex", gap: 12 }}>
            <button type="button" onClick={() => kirimUmpanBalik(true)}>
              Berguna
            </button>
            <button type="button" onClick={() => kirimUmpanBalik(false)}>
              Tidak berguna
            </button>
          </div>
          {umpanBalik && <p>{umpanBalik}</p>}
        </section>
      )}
    </main>
  );
}
