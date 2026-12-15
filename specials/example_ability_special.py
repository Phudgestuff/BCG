from registry import register_special

@register_special("example_ability_special", "Example ability special")
def example_special():
    print("ran example_ability_special")