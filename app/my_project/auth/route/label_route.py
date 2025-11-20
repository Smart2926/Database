from flask import Blueprint
from app.my_project.auth.controller.label_controller import LabelController

label_bp = Blueprint("labels", __name__, url_prefix="/api/labels")

label_bp.get("")(LabelController.get_all)
label_bp.get("/<int:label_id>")(LabelController.get_one)
label_bp.post("")(LabelController.create)
label_bp.put("/<int:label_id>")(LabelController.update)
label_bp.delete("/<int:label_id>")(LabelController.delete)
