# This module handles the actual packaging logic using PyInstaller
import subprocess 
import os
from ..utils.logger import log
from ..utils.icon_handler import validate_icon

def package_with_pyinstaller(script_path, icon_path=None, onefile=True, console=False):
    # Check for requirements.txt in the script's directory
    script_dir = os.path.dirname(os.path.abspath(script_path))
    requirements_path = os.path.join(script_dir, 'requirements.txt')
    if os.path.exists(requirements_path):
        log("Found requirements.txt. Installing dependencies...", level="info")
        subprocess.run(["pip", "install", "-r", requirements_path])
    else:
        log("No requirements.txt found. Proceeding without installing dependencies.", level="warning")
    
    cmd = ["pyinstaller", os.path.basename(script_path)]
    if onefile: cmd.append("--onefile")
    if not console: cmd.append("--noconsole")
    if validate_icon(icon_path): cmd.append(f"--icon={icon_path}")
    log(f"Packaging with: {' '.join(cmd)}", level="info")
    # Change to the script's directory
    original_cwd = os.getcwd()
    os.chdir(script_dir)
    try:
        subprocess.run(cmd)
    finally:
        os.chdir(original_cwd)