from pydantic import BaseModel, Field


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$", examples=["IF25-22014"])
    nama: str = Field(min_length=3, examples=["Pengembangan Aplikasi Web"])
    sks: int = Field(ge=1, le=6, examples=[3])
    deskripsi: str | None = Field(default=None, examples=["FastAPI dan PostgreSQL"])


class MatkulOut(MatkulIn):
    id: int


class KategoriOut(BaseModel):
    id: int
    nama: str


class ItemIn(BaseModel):
    judul: str = Field(min_length=3, examples=["Praktikum 12 PAW"])
    kategori: str = Field(min_length=3, examples=["Web"])
    teknologi: str = Field(min_length=1, examples=["React, FastAPI, PostgreSQL"])
    tahun: int = Field(ge=1900, le=2100, examples=[2026])
    tautan: str = Field(min_length=1, examples=["https://github.com/nzwansyifaa/prak-12-paw"])


class ItemOut(BaseModel):
    id: int
    judul: str
    kategori: str
    teknologi: str
    tahun: int
    tautan: str
