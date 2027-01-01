import os

from .logger import log


def validate_icon(icon_path):
    if not icon_path:
        return False
    if os.path.exists(icon_path) and icon_path.endswith(".ico"):
        return True
    log("Invalid or missing icon file", level="warning")
    return False
