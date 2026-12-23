import math
from registry import get_passive, get_special, Special
from game_engine.stat_collection import StatCollection
from cards.card_utils import get_char_info
from cards.card_info import CharInfo
from game_engine.ability import Ability
from collections.abc import Callable
from dataclasses import dataclass

@dataclass
class SpecialCollection:
    process: Special
    name: str
    id: str

type AddRule = Callable[[Character, Ability], bool]

def default_rule(char: Character, card: Ability) -> bool:
    return len(char.ability_cards) == 0

class Character:
    def __init__(self, id: str, c_info: CharInfo | None = None):
        self.id = id

        if c_info is None:
            info = get_char_info(id)
        else:
            info = c_info

        self.name = info['name']
        self.dnd = info['dnd']
        self.description = info['description']
        self.attack = StatCollection[int](info['attack'])
        self.defence = StatCollection[int](info['defence'])
        self.speed = info['speed']
        self.base_speed = info['speed']
        self.hp = self.defence.sum_values()

        self.specials: list[SpecialCollection] = []
        # this allows the rule to be changed by outside functions
        # (passives allowing multiple specials e.g.)
        self.add_rule: AddRule = default_rule
        if info['special']:
            spec = get_special(info['special'])
            self.specials.append(SpecialCollection(spec[0], spec[1], info['special']))

        if info['passive']:
            self.passive, self.passive_name = get_passive(info['passive'])
        else:
            self.passive = None
            self.passive_name = ""

        if info['custom_specials'] is not None:
            self.custom_specials = info['custom_specials']
        else:
            self.custom_specials: dict[str, str] = {}

        self.ability_cards: list[Ability] = []

    def add_ability_modifiers(self, card: Ability):
        self.attack.apply_modifiers(card.attack)
        self.defence.apply_modifiers(card.defence)
        self.speed = math.floor(self.speed * card.speed)

    def refresh_ability_modifiers(self):
        self.attack = StatCollection(self.attack.base)
        self.defence = StatCollection(self.defence.base)
        self.speed = self.base_speed
        for c in self.ability_cards:
            self.add_ability_modifiers(c)
        
    def add_ability_special(self, card: Ability):
        # the character uses the custom special if it exists
        # OR the default special, but never both
        if card.id in self.custom_specials:
            special_id = self.custom_specials[card.id]
            special, special_name = get_special(special_id)
            self.specials.append(SpecialCollection(special, special_name, special_id))
        else:
            self.specials.append(SpecialCollection(card.special, card.special_name, card.special_id))

    def remove_ability_special(self, card: Ability):
        special_id = self.custom_specials.get(card.id, card.special_id)
        for idx, spec in enumerate(self.specials):
            if spec.id == special_id:
                self.specials.pop(idx)
                break

    def attach_ability_card(self, card: Ability) -> bool:
        if not self.add_rule(self, card):
            return False

        self.add_ability_modifiers(card)

        # skip adding specials if is duplicate
        if any(card.id == c.id for c in self.ability_cards):
            self.ability_cards.append(card)
            return True
        self.ability_cards.append(card)

        self.add_ability_special(card)
        return True

    def remove_ability_card(self, number: int = 0) -> Ability | None:
        if not 0 <= number < len(self.ability_cards):
            return None    # not successful
        card = self.ability_cards.pop(number)

        self.refresh_ability_modifiers()

        if any(c.id == card.id for c in self.ability_cards):
            return card    # another copy still grants the special

        self.remove_ability_special(card)

        return card        # successful