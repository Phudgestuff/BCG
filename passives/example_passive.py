from registry import register_passive

@register_passive("example_passive", "Example passive")
def example_passive():
    print("Ran example passive")