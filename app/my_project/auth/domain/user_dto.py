from dataclasses import dataclass
from datetime import date

@dataclass
class UserDTO:
    id: int | None
    username: str
    email: str
    country: str | None
    reg_date: date | None
