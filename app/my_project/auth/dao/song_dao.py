from typing import List, Optional
from app.my_project.utils.db import get_connection
from app.my_project.auth.domain.song_dto import SongDTO

class SongDAO:

    @staticmethod
    def find_all() -> List[SongDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT id, title, duration_seconds, release_year,
                       album_id, genre_id, track_number
                FROM songs
            """)
            rows = cursor.fetchall()
            return [SongDTO(**row) for row in rows]
        finally:
            conn.close()

    @staticmethod
    def find_by_id(song_id: int) -> Optional[SongDTO]:
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT id, title, duration_seconds, release_year,
                       album_id, genre_id, track_number
                FROM songs
                WHERE id = %s
            """, (song_id,))
            row = cursor.fetchone()
            return SongDTO(**row) if row else None
        finally:
            conn.close()

    @staticmethod
    def insert(song: SongDTO) -> int:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO songs
                    (title, duration_seconds, release_year,
                     album_id, genre_id, track_number)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                song.title,
                song.duration_seconds,
                song.release_year,
                song.album_id,
                song.genre_id,
                song.track_number
            ))
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()

    @staticmethod
    def update(song_id: int, song: SongDTO) -> bool:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE songs
                SET title = %s,
                    duration_seconds = %s,
                    release_year = %s,
                    album_id = %s,
                    genre_id = %s,
                    track_number = %s
                WHERE id = %s
            """, (
                song.title,
                song.duration_seconds,
                song.release_year,
                song.album_id,
                song.genre_id,
                song.track_number,
                song_id
            ))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()

    @staticmethod
    def delete(song_id: int) -> bool:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM songs WHERE id = %s", (song_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
