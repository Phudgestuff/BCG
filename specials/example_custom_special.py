from registry import register_special

@register_special("example_custom_special", "Example custom special")
def example_custom_special():
    print("run example_custom_special")