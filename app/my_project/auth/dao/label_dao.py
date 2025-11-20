from typing import List, Optional
from app.my_project.utils.db import get_connection
from app.my_project.auth.domain.label_dto import LabelDTO

class LabelDAO:

    @staticmethod
    def find_all() -> List[LabelDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT id, name, country, created_year FROM labels")
            rows = cursor.fetchall()
            return [LabelDTO(**row) for row in rows]
        finally:
            conn.close()

    @staticmethod
    def find_by_id(label_id: int) -> Optional[LabelDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, name, country, created_year FROM labels WHERE id = %s",
                (label_id,)
            )
            row = cursor.fetchone()
            return LabelDTO(**row) if row else None
        finally:
            conn.close()

    @staticmethod
    def insert(label: LabelDTO) -> int:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO labels (name, country, created_year) VALUES (%s, %s, %s)",
                (label.name, label.country, label.created_year)
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()

    @staticmethod
    def update(label_id: int, label: LabelDTO) -> bool:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE labels
                SET name = %s, country = %s, created_year = %s
                WHERE id = %s
                """,
                (label.name, label.country, label.created_year, label_id)
            )
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()

    @staticmethod
    def delete(label_id: int) -> bool:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM labels WHERE id = %s", (label_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
