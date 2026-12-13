import yaml
from pathlib import Path
from typing import TypedDict
from enum import Enum

class CharInfo(TypedDict):
    pass

class ItemInfo(TypedDict):
    pass

class CardType(Enum):
    CHAR = 1
    ITEM = 2

def get_card_info(card_type: CardType, id: int) -> dict:
    db_dir = Path('db') / 'cards'

    match card_type:
        case CardType.CHAR:
            card_path = db_dir / 'characters'
        case CardType.ITEM:
            card_path = db_dir / 'items'

    char_file = None

    for file in card_path.glob("*.yaml"):
        if file.name.startswith(id):
            char_file = file

    with open(char_file, "rt") as file:
        return yaml.load(file.read())

def get_char_info(id: int) -> CharInfo:
    return get_card_info(CardType.CHAR, id)

def get_item_info(id: int) -> ItemInfo:
    return get_card_info(CardType.ITEM, id)