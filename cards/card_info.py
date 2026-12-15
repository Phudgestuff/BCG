from enum import Enum
from typing import TypedDict, NotRequired

class CharInfo(TypedDict, total=True):
    name: str
    dnd: str
    description: str
    image: bool
    attack: dict[str, int]
    defence: dict[str, int]
    speed: int
    special: NotRequired[str | None]
    passive: str | None
    custom_specials: NotRequired[dict[str, str] | None]

class AbilityInfo(TypedDict, total=True):
    name: str
    dnd: str | None
    image: bool
    description: str
    attack: dict[str, float]
    defence: dict[str, float]
    speed: float
    special: str

def set_defaults(data: dict) -> dict:
    data.setdefault("dnd", None)
    data.setdefault("special", None)
    data.setdefault("passive", None)
    data.setdefault("custom_specials", None)
    return data

class Rarity(Enum):
    COMMON = 1
    UNCOMMON = 2
    RARE = 3
    ULTRA_RARE = 4
    LEGENDARY = 5
    MYTHIC = 6