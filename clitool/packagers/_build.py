# Steps shared by every packager: check the script, install dependencies, build
import subprocess
import sys
from pathlib import Path

import typer

from ..utils.logger import log


def _module_command(module):
    """Command that runs a module with the current Python.

    `python -m` searches the working directory first, so a project file named like the
    module would run in its place. -P prevents that, but only exists from Python 3.11.
    """
    if sys.version_info >= (3, 11):
        return [sys.executable, "-P", "-m", module]
    launcher = (
        "import sys; sys.path[:] = [p for p in sys.path if p]; "
        f"import runpy; runpy.run_module({module!r}, run_name='__main__', alter_sys=True)"
    )
    return [sys.executable, "-c", launcher]


def _run(cmd, cwd, failure):
    """Run a command, exiting with its return code if it fails."""
    returncode = subprocess.run(cmd, cwd=cwd, check=False).returncode
    if returncode != 0:
        log(f"{failure} (exit code {returncode})", level="error")
        # A process killed by a signal has a negative code, which isn't a valid exit status
        raise typer.Exit(code=returncode if returncode > 0 else 1)


def _install_requirements(script_dir, install_deps):
    requirements = script_dir / "requirements.txt"
    if not requirements.exists():
        log("No requirements.txt found. Proceeding without installing dependencies.", level="warning")
        return

    if install_deps is None:
        install_deps = typer.confirm(f"Install {requirements} into {sys.executable}?")
    if not install_deps:
        log("Skipping dependency installation.", level="warning")
        return

    log("Installing dependencies...")
    _run(
        [*_module_command("pip"), "install", "-r", str(requirements)],
        script_dir,
        "Installing dependencies failed",
    )


def build(script_path, options, install_deps=None):
    """Package a script with PyInstaller. Output goes next to the script."""
    if getattr(sys, "frozen", False):
        # sys.executable would be this tool rather than a Python interpreter
        log("Packaging needs a normal Python install; it can't run from a packaged exe.", level="error")
        raise typer.Exit(code=1)

    script = Path(script_path).resolve()
    if not script.is_file():
        log(f"Script not found: {script_path}", level="error")
        raise typer.Exit(code=1)

    _install_requirements(script.parent, install_deps)

    log(f"Packaging {script.name} with PyInstaller")
    _run(
        [*_module_command("PyInstaller"), *options, script.name],
        script.parent,
        "PyInstaller build failed",
    )
    log(f"Build finished: {script.parent / 'dist'}")
