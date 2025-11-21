from flask import request, jsonify

# Dummy data awal
articles = []

class ArtikelController:

    # GET semua artikel
    def get_all_articles(self):
        return jsonify({
            "message": "Berhasil mengambil data artikel",
            "data": articles
        }), 200

    # GET detail
    def get_article_detail(self, artikel_id):
        artikel = next((a for a in articles if a["id"] == artikel_id), None)

        if not artikel:
            return jsonify({"message": "Artikel tidak ditemukan"}), 404

        return jsonify({
            "message": "Berhasil mengambil detail artikel",
            "data": artikel
        }), 200

    # POST tambah artikel
    def create_article(self):
        data = request.get_json()

        # Jika body bukan JSON → error 400
        if not data:
            return jsonify({"message": "Body harus JSON"}), 400

        # Cek field wajib
        required = ["judul", "penulis", "tanggal", "gambar", "konten", "kategori"]
        missing = [f for f in required if f not in data]

        if missing:
            return jsonify({
                "message": "Field wajib kosong",
                "missing": missing
            }), 400

        # id otomatis
        new_id = articles[-1]["id"] + 1 if articles else 1

        new_artikel = {
            "id": new_id,
            "judul": data["judul"],
            "penulis": data["penulis"],
            "tanggal": data["tanggal"],
            "gambar": data["gambar"],
            "konten": data["konten"],
            "kategori": data["kategori"]
        }

        articles.append(new_artikel)

        return jsonify({
            "message": "Artikel berhasil ditambahkan",
            "data": new_artikel
        }), 201
