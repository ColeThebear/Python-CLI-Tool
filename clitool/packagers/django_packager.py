import os
import shutil
import subprocess
from ..config import TEMPLATE_DIR
from ..utils.logger import log

def scaffold_django_app(name):
    src = os.path.join(TEMPLATE_DIR, "django_dashboard")
    dst = os.path.join(os.getcwd(), name)
    if os.path.exists(dst):
        log("Target folder already exists", level="error")
        return
    shutil.copytree(src, dst)
    log(f"Django dashboard scaffolded at: {dst}", level="info")

def package_django_app(script_path):
    if not os.path.exists(script_path):
        log("Script not found", level="error")
        return
    
    # Check for requirements.txt in the script's directory
    script_dir = os.path.dirname(os.path.abspath(script_path))
    requirements_path = os.path.join(script_dir, 'requirements.txt')
    if os.path.exists(requirements_path):
        log("Found requirements.txt. Installing dependencies...", level="info")
        subprocess.run(["pip", "install", "-r", requirements_path])
    else:
        log("No requirements.txt found. Proceeding without installing dependencies.", level="warning")
    
    log("Packaging Django app with PyInstaller", level="info")
    # Change to the script's directory
    original_cwd = os.getcwd()
    os.chdir(script_dir)
    try:
        subprocess.run(["pyinstaller", "--onefile", "--console", os.path.basename(script_path)])
    finally:
        os.chdir(original_cwd)