# This module handles packaging any Python script with PyInstaller
from pathlib import Path

from ..utils.icon_handler import validate_icon
from ._build import build


def package_with_pyinstaller(script_path, icon_path=None, onefile=True, console=False, install_deps=None):
    options = ["--onefile" if onefile else "--onedir"]
    options.append("--console" if console else "--noconsole")
    if validate_icon(icon_path):
        # Absolute, because PyInstaller runs from the script's directory
        options.append(f"--icon={Path(icon_path).resolve()}")
    build(script_path, options, install_deps)
