from sqlalchemy import Column, Integer, String, DateTime
from config.database import Base

class Wisata(Base):
    __tablename__ = "wisata"

    id_wisata = Column(Integer, primary_key=True, index=True)
    nama_wisata = Column(String, nullable=False)
    lokasi = Column(String, nullable=False)
    deskripsi = Column(String, nullable=False)
    gambar = Column(String, nullable=False)
    id_kategori = Column(Integer, nullable=False)