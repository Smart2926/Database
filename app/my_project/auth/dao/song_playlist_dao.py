from app.my_project.utils.db import get_connection

class SongPlaylistDAO:

    @staticmethod
    def find_songs_with_playlists():
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT s.id AS song_id, s.title AS song_title,
                       p.id AS playlist_id, p.title AS playlist_title
                FROM songs s
                LEFT JOIN songs_has_playlists shp ON s.id = shp.song_id
                LEFT JOIN playlists p ON p.id = shp.playlist_id
                ORDER BY s.id, p.title;
            """)
            rows = cursor.fetchall()

            res = {}
            for r in rows:
                sid = r["song_id"]
                if sid not in res:
                    res[sid] = {
                        "songId": sid,
                        "songTitle": r["song_title"],
                        "playlists": []
                    }
                if r["playlist_id"]:
                    res[sid]["playlists"].append({
                        "playlistId": r["playlist_id"],
                        "title": r["playlist_title"]
                    })
            return list(res.values())
        finally:
            conn.close()
