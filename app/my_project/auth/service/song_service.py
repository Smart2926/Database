from typing import List, Optional
from app.my_project.auth.dao.song_dao import SongDAO
from app.my_project.auth.domain.song_dto import SongDTO

class SongService:

    @staticmethod
    def get_all_songs() -> List[SongDTO]:
        return SongDAO.find_all()

    @staticmethod
    def get_song(song_id: int) -> Optional[SongDTO]:
        return SongDAO.find_by_id(song_id)

    @staticmethod
    def create_song(data: dict) -> int:
        song = SongDTO(
            id=None,
            title=data["title"],
            duration_seconds=data["duration_seconds"],
            release_year=data["release_year"],
            album_id=data["album_id"],
            genre_id=data["genre_id"],
            track_number=data.get("track_number"),
        )
        return SongDAO.insert(song)

    @staticmethod
    def update_song(song_id: int, data: dict) -> bool:
        song = SongDTO(
            id=song_id,
            title=data["title"],
            duration_seconds=data["duration_seconds"],
            release_year=data["release_year"],
            album_id=data["album_id"],
            genre_id=data["genre_id"],
            track_number=data.get("track_number"),
        )
        return SongDAO.update(song_id, song)

    @staticmethod
    def delete_song(song_id: int) -> bool:
        return SongDAO.delete(song_id)
