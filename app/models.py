from datetime import datetime

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Matkul(Base):
    __tablename__ = "matkul"
    __table_args__ = (
        CheckConstraint("sks BETWEEN 1 AND 6", name="ck_matkul_sks"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(Text, nullable=False)
    sks: Mapped[int] = mapped_column(nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)


class Kategori(Base):
    __tablename__ = "kategori"
    __table_args__ = (
        CheckConstraint("length(nama) >= 3", name="ck_kategori_nama"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    items: Mapped[list["Item"]] = relationship(back_populates="kategori")


class Item(Base):
    """Item portofolio proyek dari website UTS."""

    __tablename__ = "item"
    __table_args__ = (
        CheckConstraint("length(judul) >= 3", name="ck_item_judul"),
        CheckConstraint("tahun BETWEEN 1900 AND 2100", name="ck_item_tahun"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(150), nullable=False)
    kategori_id: Mapped[int] = mapped_column(
        ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False
    )
    teknologi: Mapped[str] = mapped_column(String(100), nullable=False)
    tahun: Mapped[int] = mapped_column(nullable=False)
    tautan: Mapped[str] = mapped_column(Text, nullable=False)

    kategori: Mapped[Kategori] = relationship(back_populates="items")


class UmpanBalik(Base):
    __tablename__ = "umpan_balik"

    id: Mapped[int] = mapped_column(primary_key=True)
    berguna: Mapped[bool] = mapped_column(Boolean, nullable=False)
    konteks: Mapped[str] = mapped_column(String(50), nullable=False)
    komentar: Mapped[str | None] = mapped_column(Text, nullable=True)
    dibuat_pada: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
