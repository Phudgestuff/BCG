from special_registry import register_special

@register_special("example_ability_special")
def example_special():
    print("ran example_ability_special")