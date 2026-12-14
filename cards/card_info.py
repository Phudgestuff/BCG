from typing import TypedDict

class CharInfo(TypedDict, total=True):
    name: str
    dnd: str
    description: str
    image: bool
    attack: dict[str, int]
    defence: dict[str, int]
    speed: int
    special: str | None
    passive: str | None
    custom_specials: dict[str, str] | None

class AbilityInfo(TypedDict, total=True):
    name: str
    dnd: str | None
    image: bool
    description: str
    attack: dict[str, float]
    defence: dict[str, float]
    speed: float
    special: str