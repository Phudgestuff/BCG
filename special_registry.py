from collections.abc import Callable
from typing import Any

Special = Callable[..., Any]
_REGISTRY: dict[str, Special] = {}

def register_special(name: str) -> Callable[[Special], Special]:
    def decorator(func: Special) -> Special:
        print(f'registering special {name}')
        if name in _REGISTRY:
            raise ValueError(f"Duplicate special registered: {name!r}")
        _REGISTRY[name] = func
        return func
    return decorator

def get_special(name: str) -> Special:
    try:
        return _REGISTRY[name]
    except KeyError as e:
        raise KeyError(f"Unknown special: {name!r}") from e

import specials