from app.my_project.utils.db import get_connection

class AlbumSongDAO:

    @staticmethod
    def find_albums_with_songs():
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT a.id AS album_id, a.title AS album_title,
                       s.id AS song_id, s.title AS song_title,
                       s.track_number
                FROM albums a
                LEFT JOIN songs s ON a.id = s.album_id
                ORDER BY a.id, s.track_number;
            """)
            rows = cursor.fetchall()

            res = {}
            for r in rows:
                aid = r["album_id"]
                if aid not in res:
                    res[aid] = {
                        "albumId": aid,
                        "albumTitle": r["album_title"],
                        "songs": []
                    }
                if r["song_id"]:
                    res[aid]["songs"].append({
                        "songId": r["song_id"],
                        "title": r["song_title"],
                        "trackNumber": r["track_number"]
                    })
            return list(res.values())
        finally:
            conn.close()
