from flask import Blueprint, request, jsonify
from backend.extensions import db
from backend.models.artikel_model import Artikel

artikel_bp = Blueprint("artikel_bp", __name__)

# CREATE ARTIKEL
@artikel_bp.route("/", methods=["POST"])
def create_artikel():
    data = request.get_json()

    artikel = Artikel(
        judul=data["judul"],
        penulis=data["penulis"],
        tanggal=data["tanggal"],
        kategori=data["kategori"],
        konten=data["konten"],
        gambar=data.get("gambar")
    )

    db.session.add(artikel)
    db.session.commit()

    return jsonify({"message": "Artikel berhasil ditambahkan"}), 201


# GET ALL
@artikel_bp.route("/", methods=["GET"])
def get_all():
    all_data = Artikel.query.all()
    return jsonify([a.to_dict() for a in all_data])


# GET DETAIL
@artikel_bp.route("/<int:id>", methods=["GET"])
def get_by_id(id):
    artikel = Artikel.query.get_or_404(id)
    return jsonify(artikel.to_dict())
