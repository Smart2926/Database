from flask import request, jsonify
from app.my_project.auth.service.label_service import LabelService

class LabelController:

    @staticmethod
    def get_all():
        labels = LabelService.get_all_labels()
        return jsonify([l.__dict__ for l in labels]), 200

    @staticmethod
    def get_one(label_id: int):
        label = LabelService.get_label(label_id)
        if label is None:
            return jsonify({"message": "Label not found"}), 404
        return jsonify(label.__dict__), 200

    @staticmethod
    def create():
        data = request.get_json()
        new_id = LabelService.create_label(data)
        return jsonify({"id": new_id}), 201

    @staticmethod
    def update(label_id: int):
        data = request.get_json()
        ok = LabelService.update_label(label_id, data)
        if not ok:
            return jsonify({"message": "Label not found"}), 404
        return jsonify({"message": "Updated"}), 200

    @staticmethod
    def delete(label_id: int):
        ok = LabelService.delete_label(label_id)
        if not ok:
            return jsonify({"message": "Label not found"}), 404
        return jsonify({"message": "Deleted"}), 200
