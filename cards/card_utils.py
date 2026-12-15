import yaml
from pathlib import Path
from typing import cast
from enum import Enum
from cards.card_info import CharInfo, AbilityInfo

class CardType(Enum):
    CHAR = 1
    ABILITY = 2

def get_card_info(card_type: CardType, id: str) -> dict:
    """
    Returns the contents of a card's YAML file, either a character
    card or an ability card, specified by the card_type parameter.
    """
    cards_dir = Path('cards')

    match card_type:
        case CardType.CHAR:
            card_path = cards_dir / 'characters'
        case CardType.ABILITY:
            card_path = cards_dir / 'abilities'

    card_file = None

    for file in card_path.glob("*.yaml"):
        if file.name.startswith(id):
            card_file = file

    if (card_file is None):
        raise FileNotFoundError("Card .yaml file not found {id}.yaml")

    with open(card_file, "rt") as file:
        return yaml.safe_load(file.read())

def get_char_info(id: str) -> CharInfo:
    """
    Returns the contents of a character card's YAML file.
    """
    return cast(CharInfo, get_card_info(CardType.CHAR, id))

def get_ability_info(id: str) -> AbilityInfo:
    """
    Returns the contenst of an ability card's YAML file.
    """
    return cast(AbilityInfo, get_card_info(CardType.ABILITY, id))