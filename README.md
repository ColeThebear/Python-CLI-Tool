# Python Packaging CLI Tool

A command-line tool for packaging Python applications into standalone executables using PyInstaller. This tool simplifies the process of creating distributable .exe files for Flask, Django, and general Python scripts, with automatic dependency installation.

## Features

- **Flask App Packaging**: Package Flask applications into standalone executables.
- **Django App Packaging**: Package Django applications into standalone executables.
- **General PyInstaller Packaging**: Package any Python script with custom options.
- **Automatic Dependency Installation**: Automatically installs packages from `requirements.txt` if present.
- **Scaffold Templates**: Generate starter templates for Flask and Django dashboards.
- **CSV Analysis**: Analyze CSV files and print basic statistics.

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Install Dependencies
Clone the repository and install the required packages:

```bash
git clone https://github.com/your-username/python-packaging-cli-tool.git
cd python-packaging-cli-tool
pip install -r requirements.txt
```

## Usage

### Building the Executable
To create a standalone .exe file of the CLI tool itself:

```bash
pyinstaller cli.spec
```

The executable will be located in the `dist/` directory as `cli.exe`.

### Using the CLI Tool

#### Package a Flask App
```bash
cli.exe flask "path/to/your/flask_app.py"
```

#### Package a Django App
```bash
cli.exe django-package "path/to/your/django_app.py"
```

#### Package a General Python Script
```bash
cli.exe pyinstaller "path/to/script.py" --icon "path/to/icon.ico" --onefile --console
```

#### Scaffold a Flask Dashboard
```bash
cli.exe scaffold-flask my-flask-dashboard
```

#### Scaffold a Django Dashboard
```bash
cli.exe scaffold-django my-django-dashboard
```

#### Analyze a CSV File
```bash
cli.exe pandas "path/to/data.csv"
```

### Options
- `--help`: Show help for any command.
- For `pyinstaller` command:
  - `--icon`: Path to icon file.
  - `--onefile`: Create a single executable file.
  - `--console`: Include console window.

## Deployment to GitHub

1. **Initialize Git Repository** (if not already done):
   ```bash
   git init
   ```

2. **Add Files**:
   ```bash
   git add .
   ```

3. **Commit Changes**:
   ```bash
   git commit -m "Initial commit: Python Packaging CLI Tool"
   ```

4. **Create Repository on GitHub**:
   - Go to GitHub and create a new repository.
   - Copy the repository URL.

5. **Add Remote Origin**:
   ```bash
   git remote add origin https://github.com/your-username/python-packaging-cli-tool.git
   ```

6. **Push to GitHub**:
   ```bash
   git push -u origin main
   ```

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.