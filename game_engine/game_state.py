import copy
from game_engine.player import Player
from enum import Enum

class GameStatus(Enum):
    STARTING = 1
    RUNNING = 2

class GameState:
    def __init__(self, left_player: Player, right_player: Player):
        self.status: GameStatus = GameStatus.STARTING
        self.finished_users: list[int] = []
        self.left = left_player
        self.right = right_player
        self.turn = 0
        # record start of game as a separate turn
        self.turn_history = [self._snapshot()]

    def _snapshot(self) -> GameState:
        state = copy.copy(self)
        state.turn_history = []
        return copy.deepcopy(state)

    def get_player(self, uid: int) -> Player | None:
        if self.left.id == uid:
            return self.left
        elif self.right.id == uid:
            return self.right
        else:
            return None

    def get_opponent(self, player: int | Player) -> Player | None:
        if isinstance(player, int):
            player_id = player
        else:
            player_id = player.id

        if self.left.id == player_id:
            return self.right
        elif self.right.id == player_id:
            return self.left
        else:
            return None

    def record_turn(self):
        self.turn += 1
        self.turn_history.append(self._snapshot())

    def turns_ago(self, turns_ago: int) -> GameState:
        if not 0 <= turns_ago <= self.turn:
            raise ValueError(f"can't go back {turns_ago} turns")
        index = self.turn - turns_ago
        state = copy.deepcopy(self.turn_history[index])
        state.turn_history = self.turn_history[:index + 1]
        return state