# finds all unimplemented specials
from pathlib import Path
import yaml

cards = Path("cards").rglob("*.yaml")
specials = [file.name.replace(".py", "") for file in Path("specials").glob("*.py") if not file.name.startswith("_")]
passives = [file.name.replace(".py", "") for file in Path("passives").glob("*.py") if not file.name.startswith("_")]

new_specials = []
new_passives = []

for card in cards:
    with open(card, "rt") as file:
        card_yaml = yaml.safe_load(file.read())
    try:
        if card_yaml['special'] not in specials:
            new_specials.append(card_yaml['special'])
    except:
        pass

    try:
        specs: dict[str, str] = card_yaml['custom_specials']
        for spec in specs.values():
            if spec not in specials:
                new_specials.append(spec)
    except:
        pass

    try:
        if card_yaml['passive'] not in passives:
            new_passives.append(card_yaml['passive'])
    except:
        pass

print("SPECIALS:")
for s in new_specials:
    print(s)
print("\nPASSIVES:")
for p in new_passives:
    print(p)
