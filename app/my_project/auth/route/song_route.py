from flask import Blueprint
from app.my_project.auth.controller.song_controller import SongController

song_bp = Blueprint("songs", __name__, url_prefix="/api/songs")

song_bp.get("")(SongController.get_all)
song_bp.get("/<int:song_id>")(SongController.get_one)
song_bp.post("")(SongController.create)
song_bp.put("/<int:song_id>")(SongController.update)
song_bp.delete("/<int:song_id>")(SongController.delete)
