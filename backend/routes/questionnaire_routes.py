from flask import Blueprint
from backend.controllers.questionnaire_controller import QuestionnaireController

questionnaire_bp = Blueprint("questionnaire", __name__)
controller = QuestionnaireController()

# CREATE hasil kuis
questionnaire_bp.route("/", methods=["POST"])(controller.create_questionnaire)

# GET semua hasil kuis
questionnaire_bp.route("/", methods=["GET"])(controller.get_all_questionnaire)

# GET hasil kuis berdasarkan ID
questionnaire_bp.route("/<int:id>", methods=["GET"])(controller.get_questionnaire_by_id)

# GET hasil kuis terbaru
questionnaire_bp.route("/latest", methods=["GET"])(controller.get_latest_questionnaire)

# GET hasil kuis terbaru
questionnaire_bp.route("/terakhir", methods=["GET"])(controller.get_earliest_questionnaire)
