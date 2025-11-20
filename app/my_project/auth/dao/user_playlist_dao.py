from typing import List
from app.my_project.utils.db import get_connection
from app.my_project.auth.domain.playlist_dto import PlaylistDTO
from app.my_project.auth.domain.user_with_playlists_dto import UserWithPlaylistsDTO

class UserPlaylistDAO:

    @staticmethod
    def find_users_with_playlists() -> List[UserWithPlaylistsDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT u.id AS user_id, u.username,
                       p.id AS playlist_id, p.title, p.user_id, p.created_at
                FROM users u
                LEFT JOIN playlists p ON u.id = p.user_id
                ORDER BY u.id, p.created_at
            """)
            rows = cursor.fetchall()

            result: dict[int, UserWithPlaylistsDTO] = {}
            for row in rows:
                uid = row["user_id"]
                if uid not in result:
                    result[uid] = UserWithPlaylistsDTO(
                        user_id=uid,
                        username=row["username"],
                        playlists=[]
                    )
                if row["playlist_id"] is not None:
                    pl = PlaylistDTO(
                        id=row["playlist_id"],
                        title=row["title"],
                        user_id=row["user_id"],
                        created_at=row["created_at"],
                    )
                    result[uid].playlists.append(pl)
            return list(result.values())
        finally:
            conn.close()
