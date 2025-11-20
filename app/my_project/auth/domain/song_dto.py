from dataclasses import dataclass

@dataclass
class SongDTO:
    id: int | None
    title: str
    duration_seconds: int
    release_year: int
    album_id: int
    genre_id: int
    track_number: int | None
