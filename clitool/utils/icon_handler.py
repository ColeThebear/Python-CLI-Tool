import os
from .logger import log

def validate_icon(icon_path):
    if icon_path and os.path.exists(icon_path) and icon_path.endswith(".ico"):
        return True
    log("Invalid or missing icon file", level="warning")
    return False