import importlib
import pkgutil

for module_info in pkgutil.iter_modules(__path__, f"{__name__}."):
    importlib.import_module(module_info.name)