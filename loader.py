import importlib
import os
from pathlib import Path
from typing import Iterable
from aiogram import Router

def load_routers_from_dir(dir_path: Path) -> list[Router]:
    routers = []
    if not dir_path.exists():
        return routers
    for file_path in dir_path.glob("*.py"):
        if file_path.stem == "__init__":
            continue
        module_name = file_path.stem
        module_path = dir_path.parent.name
        full_module = f"{module_path}.{dir_path.name}.{module_name}"
        try:
            module = importlib.import_module(full_module)
            if hasattr(module, "router"):
                routers.append(module.router)
        except:
            pass
    return routers

