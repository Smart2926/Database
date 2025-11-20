from flask import request, jsonify
from app.my_project.auth.service.song_service import SongService

class SongController:

    @staticmethod
    def get_all():
        songs = SongService.get_all_songs()
        return jsonify([s.__dict__ for s in songs]), 200

    @staticmethod
    def get_one(song_id: int):
        song = SongService.get_song(song_id)
        if song is None:
            return jsonify({"message": "Song not found"}), 404
        return jsonify(song.__dict__), 200

    @staticmethod
    def create():
        data = request.get_json()
        new_id = SongService.create_song(data)
        return jsonify({"id": new_id}), 201

    @staticmethod
    def update(song_id: int):
        data = request.get_json()
        ok = SongService.update_song(song_id, data)
        if not ok:
            return jsonify({"message": "Song not found"}), 404
        return jsonify({"message": "Updated"}), 200

    @staticmethod
    def delete(song_id: int):
        ok = SongService.delete_song(song_id)
        if not ok:
            return jsonify({"message": "Song not found"}), 404
        return jsonify({"message": "Deleted"}), 200
