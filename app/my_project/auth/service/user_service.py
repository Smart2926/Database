from typing import List, Optional
from app.my_project.auth.dao.user_dao import UserDAO
from app.my_project.auth.domain.user_dto import UserDTO

class UserService:

    @staticmethod
    def get_all_users() -> List[UserDTO]:
        return UserDAO.find_all()

    @staticmethod
    def get_user(user_id: int) -> Optional[UserDTO]:
        return UserDAO.find_by_id(user_id)

    @staticmethod
    def create_user(data: dict) -> int:
        user = UserDTO(
            id=None,
            username=data["username"],
            email=data["email"],
            country=data.get("country"),
            reg_date=None
        )
        return UserDAO.insert(user)

    @staticmethod
    def update_user(user_id: int, data: dict) -> bool:
        user = UserDTO(
            id=user_id,
            username=data["username"],
            email=data["email"],
            country=data.get("country"),
            reg_date=None
        )
        return UserDAO.update(user_id, user)

    @staticmethod
    def delete_user(user_id: int) -> bool:
        return UserDAO.delete(user_id)
