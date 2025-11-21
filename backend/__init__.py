# backend/__init__.py

from flask import Flask
from flask_cors import CORS
from backend.extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    CORS(app, resources={r"/api/*": {"origins": "*"}}, supports_credentials=True)
    db.init_app(app)
    from backend.models.hasil_kuis_model import HasilKuis

    # Kuisioner
    from backend.routes.questionnaire_routes import questionnaire_bp
    app.register_blueprint(questionnaire_bp, url_prefix="/api/questionnaire")

    # Artikel
    from backend.routes.artikel_routes import artikel_bp
    app.register_blueprint(artikel_bp, url_prefix="/api/artikel")

    return app
