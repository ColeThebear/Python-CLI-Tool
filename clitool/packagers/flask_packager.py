import subprocess
import os
from ..utils.logger import log

def package_flask_app(script_path):
    # Check for requirements.txt in the script's directory
    script_dir = os.path.dirname(os.path.abspath(script_path))
    requirements_path = os.path.join(script_dir, 'requirements.txt')
    if os.path.exists(requirements_path):
        log("Found requirements.txt. Installing dependencies...", level="info")
        subprocess.run(["pip", "install", "-r", requirements_path])
    else:
        log("No requirements.txt found. Proceeding without installing dependencies.", level="warning")
    
    log("Packaging Flask app with pyinstaller", level="info")
    # Change to the script's directory to ensure pyinstaller finds it
    original_cwd = os.getcwd()
    os.chdir(script_dir)
    try:
        subprocess.run(["pyinstaller", "--onefile", "--noconsole", os.path.basename(script_path)])
    finally:
        os.chdir(original_cwd)