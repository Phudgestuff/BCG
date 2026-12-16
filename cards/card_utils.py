import yaml
import random
from pathlib import Path
from typing import cast
from enum import Enum
from cards.card_info import CharInfo, AbilityInfo, Rarity, set_defaults

# cache id list, chars dir, and abilities dir
cards_dir = Path('cards')
chars_dir = cards_dir / "characters"
abilities_dir = cards_dir / "abilities"
# get only the ids (file names without extensions)
char_ids = [
    file.name.split(".")[0] for file in chars_dir.glob("*.yaml")
    if not file.name.startswith("U_")]  # exclude unobtainable cards
ability_ids = [
    file.name.split(".")[0] for file in abilities_dir.glob("*.yaml")
    if not file.name.startswith("U_")]
all_ids = char_ids + ability_ids

class CardType(Enum):
    CHAR = 1
    ABILITY = 2

def get_card_type(id: str) -> CardType:
    if id in char_ids:
        return CardType.CHAR
    else:
        return CardType.ABILITY

def get_card_info(card_type: CardType, id: str) -> dict:
    """
    Returns the contents of a card's YAML file, either a character
    card or an ability card, specified by the card_type parameter.
    """
    match card_type:
        case CardType.CHAR:
            card_path = chars_dir
        case CardType.ABILITY:
            card_path = abilities_dir

    card_file = card_path / f"{id}.yaml"

    if not card_file.exists():
        raise FileNotFoundError(f"Card .yaml file not found {id}.yaml")

    with open(card_file, "rt") as file:
        data: dict = yaml.safe_load(file.read())

    return set_defaults(data)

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

def gen_rarity() -> Rarity:
    """
    Generate a random rarity with weighting for each tier.
    """
    rand = random.randint(1, 100)
    # 1% mythic, 3% legendary, 6% ultra rare, 10% rare, 20% uncommon, 60% common
    if rand == 1:
        rarity = Rarity.MYTHIC
    elif rand <= 4:
        rarity = Rarity.LEGENDARY
    elif rand <= 10:
        rarity = Rarity.ULTRA_RARE
    elif rand <= 20:
        rarity = Rarity.RARE
    elif rand <= 40:
        rarity = Rarity.UNCOMMON
    else:
        rarity = Rarity.COMMON
    return rarity

def format_rarity(rarity: Rarity) -> str:
    """
    Format the a rarity enum into a string.
    """
    match rarity:
        case Rarity.COMMON:
            return "Common"
        case Rarity.UNCOMMON:
            return "Uncommon"
        case Rarity.RARE:
            return "Rare"
        case Rarity.ULTRA_RARE:
            return "Ultra Rare"
        case Rarity.LEGENDARY:
            return "Legendary"
        case Rarity.MYTHIC:
            return "Mythic"

def gen_pack(*, card_amount: int) -> list[tuple[str, Rarity]]:
    """
    Returns a list containing a specified amount of random card ids with
    rarities
    """
    # choose random cards (duplicates allowed)
    ids = [random.choice(all_ids) for _ in range(0, card_amount)]
    return [(id, gen_rarity()) for id in ids]