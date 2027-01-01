import os
import shutil

import typer

from ..config import TEMPLATE_DIR
from ..utils.logger import log


def scaffold(template, name):
    """Copy a template project into the current directory."""
    dst = os.path.join(os.getcwd(), name)
    if os.path.exists(dst):
        log(f"Target folder already exists: {dst}", level="error")
        raise typer.Exit(code=1)
    # Skip caches and any user database left by running the template in place
    shutil.copytree(
        os.path.join(TEMPLATE_DIR, template), dst, ignore=shutil.ignore_patterns("__pycache__", "users.db")
    )
    log(f"Dashboard scaffolded at: {dst}")
