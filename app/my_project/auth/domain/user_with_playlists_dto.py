from dataclasses import dataclass
from typing import List
from .playlist_dto import PlaylistDTO

@dataclass
class UserWithPlaylistsDTO:
    user_id: int
    username: str
    playlists: List[PlaylistDTO]
