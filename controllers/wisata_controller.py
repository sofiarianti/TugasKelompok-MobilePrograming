from flask import jsonify, request
from config.database import get_db
from models.wisata_model import Wisata
from sqlalchemy.orm import Session
from datetime import datetime

def get_all_wisata():
    db: Session = next(get_db())
    data = db.query(Wisata).all()
    return jsonify([{
        "id_wisata": k.id_wisata,
        "nama_wisata": k.nama_wisata,
        "lokasi": k.lokasi,
        "deskripsi": k.deskripsi,
        "gambar": k.gambar,
        "id_kategori": k.id_kategori,
    } for k in data])

def add_wisata():  
    db: Session = next(get_db())
    body = request.json

    new_data = Wisata(
        id_wisata=body["id_wisata"],
        nama_wisata=body["nama_wisata"],
        lokasi=body["lokasi"],
        deskripsi=body["deskripsi"],
        gambar=body["gambar"],
        id_kategori=body["id_kategori"],
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return jsonify({
        "message": "Data berhasil ditambahkan",
        "id_wisata": new_data.id_wisata,
        "nama_wisata": new_data.nama_wisata,
        "lokasi": new_data.lokasi,
        "deskripsi": new_data.deskripsi,
        "gambar": new_data.gambar,
        "id_kategori": new_data.id_kategori,
    })

def update_wisata(id_wisata):
    db: Session = next(get_db())
    body = request.json

    siswa = db.query(Wisata).filter(Wisata.id_wisata == id_wisata).first()
    if not siswa:
        return jsonify({"message": "Siswa tidak ditemukan"}), 404

    # Update field (cek jika ada datanya)
    if "nama_wisata" in body:
        Wisata.nama_wisata = body["nama_wisata"]
    if "lokasi" in body:
        Wisata.lokasi = body["lokasi"]
    if "deskripsi" in body:
        Wisata.deskripsi = body["deskripsi"]
    if "gambar" in body:
        Wisata.gambar = body["gambar"]
    if "id_kategori" in body:
        Wisata.id_kategori = body["id_kategori"]
    db.commit()
    db.refresh(Wisata)

    return jsonify({
        "message": "Data berhasil diperbarui",
        "id_wisata": Wisata.id_wisata,
        "nama_wisata": Wisata.nama_wisata,
        "lokasi": Wisata.lokasi,
        "deskripsi": Wisata.deskripsi,
        "gambar": Wisata.gambar,
        "id_kategori": Wisata.id_kategori,
    })

def delete_wisata(id_wisata):
    db: Session = next(get_db())
    siswa = db.query(Wisata).filter(Wisata.id_wisata == id_wisata).first()
    if not Wisata:
        return jsonify({"message": "wisata tidak ditemukan"}), 404

    db.delete(Wisata)
    db.commit()

    return jsonify({"message": f"Siswa dengan NIS {id_wisata} berhasil dihapus"})
