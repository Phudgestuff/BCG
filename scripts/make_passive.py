from pathlib import Path
import sys

passive_id = sys.argv[1]
passive_name = sys.argv[2]
file_path = Path("passives") / f"{passive_name}.py"

with open(file_path, "x") as file:
    file.write(f"""from registry import register_passive
from game_engine.game_state import GameState

@register_passive("{passive_id}", "{passive_name}")
def {passive_id}(game: GameState, uid: int):
    pass""")