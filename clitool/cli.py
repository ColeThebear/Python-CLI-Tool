# Importing Typer, a modern CLI framework that simplifies command-line interfaces
import typer

from clitool.packagers.dashboard_packager import scaffold
from clitool.packagers.django_packager import package_django_app
from clitool.packagers.flask_packager import package_flask_app
from clitool.packagers.pyinstaller_packager import package_with_pyinstaller

# Creates a Typer app instance to register all CLI commands
app = typer.Typer(help="A CLI tool for packaging Python applications.")

# Shared by every packaging command. Left unset, the user is asked.
INSTALL_DEPS = typer.Option(
    None,
    "--install-deps/--no-install-deps",
    help="Install the script's requirements.txt first. Asks if not given.",
)


@app.command()
def pyinstaller(
    script_path: str,
    icon_path: str = typer.Option(None, "--icon", "--icon-path", help="Path to an .ico file."),
    onefile: bool = typer.Option(True, help="Build a single executable file."),
    console: bool = typer.Option(False, help="Show a console window."),
    install_deps: bool = INSTALL_DEPS,
):
    """Package any Python script with PyInstaller."""
    package_with_pyinstaller(script_path, icon_path, onefile, console, install_deps)


@app.command()
def flask(script_path: str, install_deps: bool = INSTALL_DEPS):
    """Package a Flask application."""
    package_flask_app(script_path, install_deps)


@app.command()
def django_package(script_path: str, install_deps: bool = INSTALL_DEPS):
    """Package a Django application."""
    package_django_app(script_path, install_deps)


@app.command()
def scaffold_flask(name: str = typer.Argument("flask_dashboard")):
    """Create a starter Flask dashboard in the current directory."""
    scaffold("flask_dashboard", name)


@app.command()
def scaffold_dash(name: str = typer.Argument("dash_dashboard")):
    """Create a starter Dash dashboard in the current directory."""
    scaffold("dash_dashboard", name)


@app.command()
def pandas(csv_path: str):
    """Analyze a CSV file and print basic statistics."""
    # Imported here because loading pandas would slow down every other command
    from clitool.packagers.pandas_packager import analyze_csv

    analyze_csv(csv_path)


# Main function to run the Typer app
def main():
    app()


if __name__ == "__main__":
    main()
