# Rich enables styled terminal output
from rich import print
from rich.markup import escape


def log(message, level="info"):
    # Defines a color-coded labels for each log level
    levels = {
        "info": "[bold cyan][INFO][/]",
        "warning": "[bold yellow][WARNING][/]",
        "error": "[bold red][ERROR][/]"
    }
    # Prints a message with the appropriate label
    print(f"{levels.get(level, '[INFO]')} {escape(str(message))}")
