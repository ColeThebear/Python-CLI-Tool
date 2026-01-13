# Importing Typer, a modern CLI framework that simplifies command-line interfaces
import typer

# Importing custom packaging function for modular packagers
from clitool import (
    package_with_pyinstaller,
    package_flask_app,
    package_django_app,
    scaffold_dashboard,
    scaffold_django_app,
    analyze_csv,
)

"""""
from packages import (
    package_with_pyinstaller,
    package_flask_app,
    package_django_app,
    scaffold_dashboard,
    scaffold_django_app,
    analyze_csv,
)
"""""

# Creates a Typer app instance to register all CLI commands
app = typer.Typer(help="A CLI tool for packaging Python applications.")

# Defines a CLI command called 'pyinstaller'
@app.command()
def pyinstaller(script_path: str, icon_path: str = None, onefile: bool = True, console: bool = False):
    package_with_pyinstaller(script_path, icon_path, onefile, console)

# Packages a Flask application using PyInstaller
@app.command()
def flask(script_path: str):
    package_flask_app(script_path)

# Packages a Django application using PyInstaller
@app.command()
def django_package(script_path: str):
    package_django_app(script_path)

# Defines a CLI command called 'scaffold'
# This command creates a starter Flask dashboard template in the current directory
@app.command()
def scaffold_flask(name: str = "flask_dashboard"):
    print("Flask scaffold command was called")
    scaffold_dashboard(name)

# This command creates a starter Django dashboard template in the current directory
@app.command()
def scaffold_django(name: str = "django_dashboard"):
    scaffold_django_app(name)

# This command analyzes a CSV file and prints basic statistics
@app.command()
def pandas(csv_path: str):
    analyze_csv(csv_path)


# Main function to run the Typer app
def main():
    app()

# Entry point: runs the CLI app if this file is executed directly
# This allows you to run the tool with `python cli.py`
if __name__ == "__main__":
    main()