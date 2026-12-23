from game_engine.ability import Ability
from game_engine.character import Character

type Card = Ability | Character

class Player:
    def __init__(self, uid: int, front_card: Character, hand: list[Card]):
        if len(hand) > 5:
            raise ValueError("Player hand list must be less than 6")
        self.id = uid
        self.hand = hand
        self.front: Character = front_card

    def swap_front(self, card_num: int) -> Character | None:
        temp = self.hand[card_num]
        if isinstance(temp, Character):
            self.hand[card_num] = self.front
            self.front = temp
            return self.front
        else:
            return None

    def has_card(self, card: Card | str) -> bool:
        if isinstance(card, Character) or isinstance(card, Ability):
            cid = card.id
        else:
            cid = card

        if self.front.id == cid:
            return True

        for c in self.hand:
            if cid == c.id:
                return True
        return False