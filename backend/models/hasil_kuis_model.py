from backend.extensions import db

class HasilKuis(db.Model):
    __tablename__ = "hasil_kuis"

    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    umur = db.Column(db.Integer, nullable=False)
    total_skor = db.Column(db.Integer, nullable=False)
    kategori = db.Column(db.String(255), nullable=False)
    jawaban = db.Column(db.Text, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nama": self.nama,
            "umur": self.umur,
            "total_skor": self.total_skor,
            "kategori": self.kategori,
            "jawaban": self.jawaban
        }
