import math

class StatCollection[T: (int, float)]:
    def __init__(self, collection_dict: dict[str, T]):
        self.base: dict[str, T] = dict(collection_dict)
        self.magic: T = collection_dict['magic']
        self.power: T = collection_dict['power']
        self.spirit: T = collection_dict['spirit']

    def sum_values(self) -> T:
        return self.magic + self.power + self.spirit

    def apply_modifiers(self, mods: StatCollection[float]):
        self.magic = type(self.magic)(math.floor(self.magic * mods.magic))
        self.power = type(self.power)(math.floor(self.power * mods.power))
        self.spirit = type(self.spirit)(math.floor(self.spirit * mods.spirit))
