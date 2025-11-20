from dataclasses import dataclass

@dataclass
class LabelDTO:
    id: int | None
    name: str
    country: str
    created_year: int | None
