import os
from pathlib import Path

from ._build import build


def package_flask_app(script_path, install_deps=None):
    options = ["--onefile", "--noconsole"]
    # PyInstaller only follows imports, so Flask's data folders must be added explicitly
    script_dir = Path(script_path).resolve().parent
    for folder in ("templates", "static"):
        if (script_dir / folder).is_dir():
            options += ["--add-data", f"{folder}{os.pathsep}{folder}"]
    build(script_path, options, install_deps)
