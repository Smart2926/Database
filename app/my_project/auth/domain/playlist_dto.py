from dataclasses import dataclass
from datetime import datetime

@dataclass
class PlaylistDTO:
    id: int | None
    title: str
    user_id: int
    created_at: datetime | None
