from typing import List
from app.my_project.utils.db import get_connection
from app.my_project.auth.domain.artist_with_songs_dto import ArtistWithSongsDTO, SongShortDTO

class ArtistSongDAO:

    @staticmethod
    def find_artists_with_songs() -> List[ArtistWithSongsDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT a.id AS artist_id, a.name AS artist_name,
                       s.id AS song_id, s.title AS song_title
                FROM artists a
                LEFT JOIN artists_has_songs ahs ON a.id = ahs.artist_id
                LEFT JOIN songs s ON ahs.song_id = s.id
                ORDER BY a.id, s.title
            """)
            rows = cursor.fetchall()

            result: dict[int, ArtistWithSongsDTO] = {}
            for row in rows:
                aid = row["artist_id"]
                if aid not in result:
                    result[aid] = ArtistWithSongsDTO(
                        artist_id=aid,
                        name=row["artist_name"],
                        songs=[]
                    )
                if row["song_id"] is not None:
                    song = SongShortDTO(
                        id=row["song_id"],
                        title=row["song_title"]
                    )
                    result[aid].songs.append(song)
            return list(result.values())
        finally:
            conn.close()
