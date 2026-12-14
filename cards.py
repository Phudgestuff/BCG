import yaml
from pathlib import Path
from typing import TypedDict, cast
from enum import Enum

class CharInfo(TypedDict, total=True):
    pass

class AbilityInfo(TypedDict, total=True):
    pass

class CardType(Enum):
    CHAR = 1
    ABILITY = 2

def get_card_info(card_type: CardType, id: int) -> dict:
    db_dir = Path('db') / 'cards'

    match card_type:
        case CardType.CHAR:
            card_path = db_dir / 'characters'
        case CardType.ABILITY:
            card_path = db_dir / 'ability'

    card_file = None

    for file in card_path.glob("*.yaml"):
        if file.name.startswith(str(id)):
            card_file = file

    if (card_file is None):
        raise FileNotFoundError("Card .yaml file not found {id}.yaml")

    with open(card_file, "rt") as file:
        return yaml.safe_load(file.read())

def get_char_info(id: int) -> CharInfo:
    return cast(CharInfo, get_card_info(CardType.CHAR, id))

def get_ability_info(id: int) -> AbilityInfo:
    return cast(AbilityInfo, get_card_info(CardType.ABILITY, id))