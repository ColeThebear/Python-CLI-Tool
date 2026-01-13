import shutil
import os
from ..config import TEMPLATE_DIR
from ..utils.logger import log

def scaffold_dashboard(name):
    src = os.path.join(TEMPLATE_DIR, "flask_dashboard")
    dst = os.path.join(os.getcwd(), name)
    if os.path.exists(dst):
        log("Target folder already exists", level="error")
        return
    shutil.copytree(src, dst)
    log(f"Dashboard scaffolded at: {dst}", level="info")