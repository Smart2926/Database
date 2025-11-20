from flask import Blueprint
from app.my_project.auth.controller.user_controller import UserController

user_bp = Blueprint("users", __name__, url_prefix="/api/users")

user_bp.get("")(UserController.get_all)
user_bp.get("/<int:user_id>")(UserController.get_one)
user_bp.post("")(UserController.create)
user_bp.put("/<int:user_id>")(UserController.update)
user_bp.delete("/<int:user_id>")(UserController.delete)
