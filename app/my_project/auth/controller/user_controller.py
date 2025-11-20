from flask import request, jsonify
from app.my_project.auth.service.user_service import UserService

class UserController:

    @staticmethod
    def get_all():
        users = UserService.get_all_users()
        return jsonify([u.__dict__ for u in users]), 200

    @staticmethod
    def get_one(user_id: int):
        user = UserService.get_user(user_id)
        if user is None:
            return jsonify({"message": "User not found"}), 404
        return jsonify(user.__dict__), 200

    @staticmethod
    def create():
        data = request.get_json()
        new_id = UserService.create_user(data)
        return jsonify({"id": new_id}), 201

    @staticmethod
    def update(user_id: int):
        data = request.get_json()
        ok = UserService.update_user(user_id, data)
        if not ok:
            return jsonify({"message": "User not found"}), 404
        return jsonify({"message": "Updated"}), 200

    @staticmethod
    def delete(user_id: int):
        ok = UserService.delete_user(user_id)
        if not ok:
            return jsonify({"message": "User not found"}), 404
        return jsonify({"message": "Deleted"}), 200
