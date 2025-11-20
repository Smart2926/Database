from app.my_project.utils.db import get_connection

class LabelAlbumDAO:

    @staticmethod
    def find_labels_with_albums():
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT l.id AS label_id, l.name AS label_name,
                       a.id AS album_id, a.title AS album_title, a.release_year
                FROM labels l
                LEFT JOIN albums a ON l.id = a.label_id
                ORDER BY l.id, a.title;
            """)
            rows = cursor.fetchall()

            result = {}
            for row in rows:
                lid = row["label_id"]
                if lid not in result:
                    result[lid] = {
                        "labelId": lid,
                        "labelName": row["label_name"],
                        "albums": []
                    }
                if row["album_id"]:
                    result[lid]["albums"].append({
                        "albumId": row["album_id"],
                        "title": row["album_title"],
                        "releaseYear": row["release_year"]
                    })
            return list(result.values())
        finally:
            conn.close()
