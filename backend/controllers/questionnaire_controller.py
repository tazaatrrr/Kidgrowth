from flask import request, jsonify
from backend.extensions import db
from backend.models.hasil_kuis_model import HasilKuis
import json

class QuestionnaireController:

    # Mapping jawaban → skor
    score_map = {
        "selalu": 4,
        "sering": 3,
        "kadang kadang": 2,
        "tidak pernah": 1
    }

    # Fungsi harus berada DI DALAM class!
    def hitung_kategori(self, score):
        if score >= 35:
            return "Sangat Baik – Anda sangat peduli terhadap tumbuh kembang anak."
        elif score >= 25:
            return "Baik – Anda sudah cukup memperhatikan tumbuh kembang anak."
        elif score >= 15:
            return "Cukup – Anda perlu meningkatkan stimulasi anak secara rutin."
        else:
            return "Perlu Perhatian – Segera lakukan stimulasi lebih aktif dan rutin untuk anak Anda."

    # CREATE / menyimpan hasil kuis
    def create_questionnaire(self):
        data = request.json
        nama = data.get("nama")
        umur = data.get("umur")
        jawaban_list = data.get("jawaban")

        total_skor = 0
        for j in jawaban_list:
            j = j.lower().strip()
            total_skor += self.score_map.get(j, 0)

        kategori = self.hitung_kategori(total_skor)

        hasil = HasilKuis(
            nama=nama,
            umur=umur,
            total_skor=total_skor,
            kategori=kategori,
            jawaban=json.dumps(jawaban_list)
        )

        db.session.add(hasil)
        db.session.commit()

        return jsonify({
            "message": "Hasil kuisioner berhasil disimpan",
            "total_skor": total_skor,
            "kategori": kategori
        }), 201

    # GET semua hasil kuis
    def get_all_questionnaire(self):
        items = HasilKuis.query.order_by(HasilKuis.id.desc()).all()
        return jsonify([i.to_dict() for i in items])

    # GET hasil kuis berdasarkan ID
    def get_questionnaire_by_id(self, id):
        item = HasilKuis.query.get(id)
        if not item:
            return jsonify({"message": "Data tidak ditemukan"}), 404
        return jsonify(item.to_dict())

    # GET hasil kuis terbaru
    def get_latest_questionnaire(self):
        item = HasilKuis.query.order_by(HasilKuis.id.desc()).first()

        if not item:
            return jsonify({"message": "Belum ada data kuis"}), 404

        return jsonify(item.to_dict())
    
    # === GET TEREARLY (ID terkecil) ===
    def get_earliest_questionnaire(self):
        item = HasilKuis.query.order_by(HasilKuis.id.asc()).first()

        if not item:
            return jsonify({"message": "Belum ada data kuis"}), 404

        return jsonify(item.to_dict())

