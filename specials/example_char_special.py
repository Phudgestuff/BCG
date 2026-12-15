from registry import register_special

@register_special("example_char_special", "Example char special")
def example_char_special():
    print("ran example_char_special")