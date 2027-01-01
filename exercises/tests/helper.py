"""Load an exercise from starter/ (default) or solutions/ (EX_TARGET=solutions)."""

import importlib.util
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    target = os.environ.get("EX_TARGET", "starter")
    if target not in ("starter", "solutions"):
        raise ValueError("EX_TARGET must be 'starter' or 'solutions'")
    spec = importlib.util.spec_from_file_location(name, ROOT / target / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
