from app.my_project.utils.db import get_connection

class UserListeningDAO:

    @staticmethod
    def find_users_with_listened_songs():
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT u.id AS user_id, u.username,
                       s.id AS song_id, s.title AS song_title,
                       ul.listened_at
                FROM users u
                LEFT JOIN user_listening ul ON u.id = ul.user_id
                LEFT JOIN songs s ON s.id = ul.song_id
                ORDER BY u.id, ul.listened_at;
            """)
            rows = cursor.fetchall()

            res = {}
            for r in rows:
                uid = r["user_id"]
                if uid not in res:
                    res[uid] = {
                        "userId": uid,
                        "username": r["username"],
                        "songs": []
                    }
                if r["song_id"]:
                    res[uid]["songs"].append({
                        "songId": r["song_id"],
                        "title": r["song_title"],
                        "listenedAt": r["listened_at"]
                    })

            return list(res.values())
        finally:
            conn.close()
