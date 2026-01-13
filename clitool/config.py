# This configuration file sets up directory paths for the project.
import os
import sys

# Handle both regular script and PyInstaller frozen executable
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")