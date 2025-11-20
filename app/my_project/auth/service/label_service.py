from typing import List, Optional
from app.my_project.auth.dao.label_dao import LabelDAO
from app.my_project.auth.domain.label_dto import LabelDTO

class LabelService:

    @staticmethod
    def get_all_labels() -> List[LabelDTO]:
        return LabelDAO.find_all()

    @staticmethod
    def get_label(label_id: int) -> Optional[LabelDTO]:
        return LabelDAO.find_by_id(label_id)

    @staticmethod
    def create_label(data: dict) -> int:
        label = LabelDTO(
            id=None,
            name=data["name"],
            country=data["country"],
            created_year=data.get("created_year")
        )
        return LabelDAO.insert(label)

    @staticmethod
    def update_label(label_id: int, data: dict) -> bool:
        label = LabelDTO(
            id=label_id,
            name=data["name"],
            country=data["country"],
            created_year=data.get("created_year")
        )
        return LabelDAO.update(label_id, label)

    @staticmethod
    def delete_label(label_id: int) -> bool:
        return LabelDAO.delete(label_id)
