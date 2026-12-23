from pathlib import Path
import sys

special_id = sys.argv[1]
special_name = sys.argv[2]
file_path = Path("specials") / f"{special_name}.py"

with open(file_path, "x") as file:
    file.write(f"""from registry import register_special
from game_engine.game_state import GameState

@register_special("{special_id}", "{special_name}")
def {special_id}(game: GameState, uid: int):
    pass""")