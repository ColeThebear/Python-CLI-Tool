# Python Packaging CLI Tool

[![Tests](https://github.com/ColeThebear/Python-CLI-Tool/actions/workflows/tests.yml/badge.svg)](https://github.com/ColeThebear/Python-CLI-Tool/actions/workflows/tests.yml)

A command-line tool that packages Python, Flask and Django apps into standalone executables with PyInstaller. It can also create starter Flask and Dash dashboards, and summarize CSV files.

![Demo: showing the help, scaffolding a Flask app and analyzing a CSV file](docs/demo.gif)

## Installation

Requires Python 3.10 or higher.

```bash
git clone https://github.com/ColeThebear/Python-CLI-Tool.git
cd Python-CLI-Tool
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install .
```

This installs the `cli` command. Run `cli --help` to list the commands, or `cli COMMAND --help` for one command's options.

## Packaging an app

```bash
cli pyinstaller path/to/script.py --icon path/to/icon.ico --console
cli flask path/to/app.py
cli django-package path/to/manage.py
```

The executable is written to a `dist/` folder next to your script. PyInstaller builds for the system it runs on, so build on Windows to get an `.exe`.

If there is a `requirements.txt` next to the script, the tool asks before installing it into the current Python environment. Use `--install-deps` or `--no-install-deps` to skip the question, for example in CI.

If installing or building fails, the command exits with a non-zero code.

On Linux, PyInstaller needs a Python built with a shared library. If you see "Python was built without a shared library" (GitHub Codespaces' default Python has this problem), use another Python, such as the system one.

Options for `cli pyinstaller`:

| Option | Default | Effect |
| --- | --- | --- |
| `--icon PATH` | none | Use an `.ico` file as the icon |
| `--onefile` / `--no-onefile` | `--onefile` | Build one file, or a folder |
| `--console` / `--no-console` | `--no-console` | Show a console window |

`cli flask` also bundles the `templates/` and `static/` folders. `cli django-package` runs PyInstaller without any Django-specific setup, so larger projects may need their own PyInstaller configuration.

## Creating a dashboard

```bash
cli scaffold-flask my-flask-dashboard
cli scaffold-dash my-dash-dashboard
```

Then run it:

```bash
cd my-flask-dashboard
pip install -r requirements.txt
python app.py
```

The Flask dashboard includes registration and login, with hashed passwords stored in SQLite. Login attempts are rate limited, and logging out cancels the session on the server. It is a starting point: before putting it online, use HTTPS and a production server, set `SECRET_KEY` and `SESSION_COOKIE_SECURE=1`, and give the rate limiter shared storage if you run several workers.

| Variable | Used by | Effect |
| --- | --- | --- |
| `SECRET_KEY` | Flask | Signs login sessions. If unset, a temporary key is used and logins are lost on restart |
| `DATABASE_PATH` | Flask | User database file. Defaults to `users.db` in the current directory |
| `SESSION_COOKIE_SECURE=1` | Flask | Sends the login cookie over HTTPS only. Set it in production |
| `FLASK_DEBUG=1` | Flask | Turns on debug mode. Never use it on a public server |
| `DASH_DEBUG=1` | Dash | Same, for the Dash dashboard |

## Analyzing a CSV file

```bash
cli pandas path/to/data.csv
```

Prints the column types, missing values and summary statistics.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT. See [LICENSE](LICENSE).
