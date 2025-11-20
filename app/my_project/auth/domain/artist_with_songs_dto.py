from dataclasses import dataclass
from typing import List

@dataclass
class SongShortDTO:
    id: int
    title: str

@dataclass
class ArtistWithSongsDTO:
    artist_id: int
    name: str
    songs: List[SongShortDTO]
