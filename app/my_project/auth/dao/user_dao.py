from typing import List, Optional
from app.my_project.utils.db import get_connection
from app.my_project.auth.domain.user_dto import UserDTO

class UserDAO:

    @staticmethod
    def find_all() -> List[UserDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT id, username, email, country, reg_date FROM users")
            rows = cursor.fetchall()
            return [UserDTO(**row) for row in rows]
        finally:
            conn.close()

    @staticmethod
    def find_by_id(user_id: int) -> Optional[UserDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, username, email, country, reg_date FROM users WHERE id = %s",
                (user_id,)
            )
            row = cursor.fetchone()
            return UserDTO(**row) if row else None
        finally:
            conn.close()

    @staticmethod
    def insert(user: UserDTO) -> int:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, country) VALUES (%s, %s, %s)",
                (user.username, user.email, user.country)
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()

    @staticmethod
    def update(user_id: int, user: UserDTO) -> bool:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE users
                SET username = %s, email = %s, country = %s
                WHERE id = %s
                """,
                (user.username, user.email, user.country, user_id)
            )
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()

    @staticmethod
    def delete(user_id: int) -> bool:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
