from registry import get_special
from game_engine.stat_collection import StatCollection
from cards.card_utils import get_ability_info
from cards.card_info import AbilityInfo

class Ability:
    def __init__(self, id: str, a_info: AbilityInfo | None = None):
        self.id = id

        if a_info is None:
            info = get_ability_info(id)
        else:
            info = a_info

        self.name = info['name']
        self.dnd = info['dnd'] if info['dnd'] is not None else "Original"
        self.description = info['description']
        self.attack = StatCollection[float](info['attack'])
        self.defence = StatCollection[float](info['defence'])
        self.speed = info['speed']

        self.special_id = info['special']
        self.special, self.special_name = get_special(info['special'])