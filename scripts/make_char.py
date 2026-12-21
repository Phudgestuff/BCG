import random
from pathlib import Path
from typing import Callable

MAX_AFFINITY_SUM = 16   # warn if the six affinities add up to more than this

def stat(value: float) -> int:
    return max(1, min(100, round(value * random.uniform(0.94, 1.06))))

def ask(prompt: str, default: float | None = None, cast: Callable[[str], float] = int) -> float:
    while True:
        shown = f" [{default:g}]" if default is not None else ""
        raw = input(f"{prompt}{shown}: ").strip()
        if raw:
            try:
                return cast(raw)
            except ValueError:
                print("  enter a number")
        elif default is not None:
            return default

def generate_stats(level: int, atk: dict[str, float], dfn: dict[str, float], speed_rating: int):
    base = 5 + level * 6
    mult = lambda a: 0.4 + 0.3 * a
    attack  = {t: stat(base * mult(atk[t])) for t in atk}
    defence = {t: stat(base * mult(dfn[t])) for t in dfn}
    speed = stat(8 + speed_rating * 8.5)
    return attack, defence, speed

id = input("id: ")
name = input("name: ")
dnd = input("dnd: ")
description = input("description: ").strip()

level = int(ask("level (1-10)"))
atk = {t: ask(f"{t} attack (0-4)", cast=float) for t in ("magic", "power", "spirit")}
dfn = {t: ask(f"{t} defence (0-4, Enter = same as attack)", default=atk[t], cast=float) for t in atk}
speed_rating = int(ask("speed (1-10)"))

total = sum(atk.values()) + sum(dfn.values())
if total > MAX_AFFINITY_SUM:
    print(f"\nWARNING: affinity total is {total:g}, over the cap of {MAX_AFFINITY_SUM}. "
          f"This character will be stronger than most.")
    if input("Continue anyway? (y/n): ").strip().lower() != "y":
        raise SystemExit("Cancelled, nothing written.")

attack, defence, speed = generate_stats(level, atk, dfn, speed_rating)

bst = sum(attack.values()) + sum(defence.values())
bst_speed = bst + speed

yaml_contents = f"""name: {name}
dnd: {dnd}

image: no

description: |
  {description}

attack:
  magic: {attack['magic']}
  power: {attack['power']}
  spirit: {attack['spirit']}
defence:
  magic: {defence['magic']}
  power: {defence['power']}
  spirit: {defence['spirit']}
speed: {speed}
# BST: {bst}
# BST (incl. speed): {bst_speed}
# health: {defence['magic'] + defence['power'] + defence['spirit']}

# special: 
# passive:
# custom_specials:
"""

path = Path("cards") / "characters" / f"{id}.yaml"
path.parent.mkdir(parents=True, exist_ok=True)
with open(path, "x") as file:   # "x" refuses to overwrite an existing card
    file.write(yaml_contents)

print(yaml_contents)
print(f"Created new character file at {path}")