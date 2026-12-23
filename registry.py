from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from game_engine.game_state import GameState
from collections.abc import Callable

Special = Callable[["GameState", int], None]
Passive = Callable[["GameState", int], None]
_SPECIAL_REGISTRY: dict[str, tuple[Special, str]] = {}
_PASSIVE_REGISTRY: dict[str, tuple[Passive, str]] = {}


def register_special(name: str, display_name: str) -> Callable[[Special], Special]:
    def decorator(func: Special) -> Special:
        print(f'registering special {name}')
        if name in _SPECIAL_REGISTRY:
            raise ValueError(f"Duplicate special registered: {name!r}")
        _SPECIAL_REGISTRY[name] = (func, display_name)
        return func
    return decorator

def get_special(name: str) -> tuple[Special, str]:
    try:
        return _SPECIAL_REGISTRY[name]
    except KeyError as e:
        raise KeyError(f"Unknown special: {name!r}") from e

# same functionality as specials, but using different names
def register_passive(name: str, display_name: str) -> Callable[[Passive], Passive]:
    def decorator(func: Passive) -> Passive:
        print(f'registering passive {name}')
        if name in _PASSIVE_REGISTRY:
            raise ValueError(f"Duplicate passive registered: {name!r}")
        _PASSIVE_REGISTRY[name] = (func, display_name)
        return func
    return decorator

def get_passive(name: str) -> tuple[Passive, str]:
    try:
        return _PASSIVE_REGISTRY[name]
    except KeyError as e:
        raise KeyError(f"Unknown passive: {name!r}") from e

import specials
import passives