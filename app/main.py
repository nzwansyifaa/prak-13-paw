from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.ai import router as ai_router
from app.database import get_db
from app.models import Item, Kategori, Matkul
from app.schemas import ItemIn, ItemOut, KategoriOut, MatkulIn, MatkulOut

app = FastAPI(title="API KRS dan AI dengan PostgreSQL")
app.include_router(ai_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def beranda():
    return {"pesan": "API KRS dan AI dengan PostgreSQL berjalan"}


def cari_matkul(db: Session, kode: str) -> Matkul | None:
    return db.scalar(select(Matkul).where(Matkul.kode == kode))


@app.get("/matkul", response_model=list[MatkulOut], tags=["Mata kuliah"])
def daftar_matkul(db: Session = Depends(get_db)):
    return db.scalars(select(Matkul).order_by(Matkul.nama)).all()


@app.get("/matkul/{kode}", response_model=MatkulOut, tags=["Mata kuliah"])
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = cari_matkul(db, kode)
    if matkul is None:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    return matkul


@app.post(
    "/matkul",
    response_model=MatkulOut,
    status_code=status.HTTP_201_CREATED,
    tags=["Mata kuliah"],
)
def tambah_matkul(data: MatkulIn, db: Session = Depends(get_db)):
    if cari_matkul(db, data.kode) is not None:
        raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada")
    matkul = Matkul(**data.model_dump())
    db.add(matkul)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada") from None
    db.refresh(matkul)
    return matkul


@app.put("/matkul/{kode}", response_model=MatkulOut, tags=["Mata kuliah"])
def ubah_matkul(kode: str, data: MatkulIn, db: Session = Depends(get_db)):
    matkul = cari_matkul(db, kode)
    if matkul is None:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    pemilik_kode = cari_matkul(db, data.kode)
    if pemilik_kode is not None and pemilik_kode.id != matkul.id:
        raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada")
    for field, nilai in data.model_dump().items():
        setattr(matkul, field, nilai)
    db.commit()
    db.refresh(matkul)
    return matkul


@app.delete(
    "/matkul/{kode}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Mata kuliah"],
)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = cari_matkul(db, kode)
    if matkul is None:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    db.delete(matkul)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


def item_out(item: Item) -> ItemOut:
    return ItemOut(
        id=item.id,
        judul=item.judul,
        kategori=item.kategori.nama,
        teknologi=item.teknologi,
        tahun=item.tahun,
        tautan=item.tautan,
    )


def ambil_atau_buat_kategori(db: Session, nama: str) -> Kategori:
    kategori = db.scalar(select(Kategori).where(Kategori.nama == nama))
    if kategori is None:
        kategori = Kategori(nama=nama)
        db.add(kategori)
        db.flush()
    return kategori


def cari_item(db: Session, item_id: int) -> Item | None:
    return db.scalar(
        select(Item).options(joinedload(Item.kategori)).where(Item.id == item_id)
    )


@app.get("/kategori", response_model=list[KategoriOut], tags=["Portofolio UTS"])
def daftar_kategori(db: Session = Depends(get_db)):
    return db.scalars(select(Kategori).order_by(Kategori.nama)).all()


@app.get("/item", response_model=list[ItemOut], tags=["Portofolio UTS"])
def daftar_item(db: Session = Depends(get_db)):
    items = db.scalars(
        select(Item).options(joinedload(Item.kategori)).order_by(Item.id)
    ).all()
    return [item_out(item) for item in items]


@app.get("/item/{item_id}", response_model=ItemOut, tags=["Portofolio UTS"])
def detail_item(item_id: int, db: Session = Depends(get_db)):
    item = cari_item(db, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} tidak ditemukan")
    return item_out(item)


@app.post(
    "/item",
    response_model=ItemOut,
    status_code=status.HTTP_201_CREATED,
    tags=["Portofolio UTS"],
)
def tambah_item(data: ItemIn, db: Session = Depends(get_db)):
    kategori = ambil_atau_buat_kategori(db, data.kategori.strip())
    item = Item(
        judul=data.judul.strip(),
        kategori=kategori,
        teknologi=data.teknologi.strip(),
        tahun=data.tahun,
        tautan=data.tautan.strip(),
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item_out(item)


@app.put("/item/{item_id}", response_model=ItemOut, tags=["Portofolio UTS"])
def ubah_item(item_id: int, data: ItemIn, db: Session = Depends(get_db)):
    item = cari_item(db, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} tidak ditemukan")
    item.judul = data.judul.strip()
    item.kategori = ambil_atau_buat_kategori(db, data.kategori.strip())
    item.teknologi = data.teknologi.strip()
    item.tahun = data.tahun
    item.tautan = data.tautan.strip()
    db.commit()
    db.refresh(item)
    return item_out(item)


@app.delete(
    "/item/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Portofolio UTS"],
)
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = cari_item(db, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} tidak ditemukan")
    db.delete(item)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
