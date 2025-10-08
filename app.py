from flask import Flask
from flask_cors import CORS # WAJIB DIIMPORT
from config.database import engine, Base
from routes.web import web
import models.wisata_model  # register model
import os # Tambahkan import os untuk mengambil PORT

app = Flask(__name__)

# 1. AKTIFKAN CORS DI SINI
# Ini akan mengizinkan aplikasi klien (Dart) untuk mengakses API
CORS(app)

# Buat tabel otomatis (kalau belum ada di DB)
Base.metadata.create_all(bind=engine)

# Daftarkan route
app.register_blueprint(web)


# ----------------------------------------------------
# PERBAIKAN KRITIS UNTUK DEPLOYMENT RAILWAY
# ----------------------------------------------------
if __name__ == "__main__":
    # Di lingkungan production (Railway), kita TIDAK menggunakan app.run()
    # Bagian ini hanya untuk pengujian lokal:
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
# ----------------------------------------------------
