import subprocess
import sys

import pytest
from typer.testing import CliRunner

from clitool.cli import app

runner = CliRunner()


@pytest.fixture(autouse=True)
def in_tmp_path(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


@pytest.fixture
def commands(monkeypatch):
    """Record the commands that would run. Set `failing` to make one fail."""

    class Recorder(list):
        failing = None

    calls = Recorder()

    def fake_run(cmd, cwd, check):
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 3 if calls.failing in cmd else 0)

    monkeypatch.setattr("clitool.packagers._build.subprocess.run", fake_run)
    return calls


@pytest.fixture
def script(tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    (project / "requirements.txt").write_text("flask\n")
    path = project / "app.py"
    path.write_text("print('hi')\n")
    return path


@pytest.mark.parametrize(
    "command, expected",
    [
        ("scaffold-flask", ["app.py", "auth/db.py", "templates/login.html", ".gitignore"]),
        ("scaffold-dash", ["app.py", "components/layout.py", "assets/style.css"]),
    ],
)
def test_scaffold_creates_project(tmp_path, command, expected):
    assert runner.invoke(app, [command, "demo"]).exit_code == 0
    for name in expected:
        assert (tmp_path / "demo" / name).stat().st_size > 0


@pytest.mark.parametrize("command", ["scaffold-flask", "scaffold-dash"])
def test_scaffold_refuses_existing_folder(tmp_path, command):
    (tmp_path / "demo").mkdir()
    assert runner.invoke(app, [command, "demo"]).exit_code == 1
    assert list((tmp_path / "demo").iterdir()) == []


def test_csv_analysis(tmp_path):
    (tmp_path / "data.csv").write_text("name,score\na,10\nb,20\n")
    result = runner.invoke(app, ["pandas", "data.csv"])
    assert result.exit_code == 0
    assert "RangeIndex: 2 entries" in result.output
    assert "15.0" in result.output  # mean score
    assert "None" not in result.output


def test_csv_missing_file():
    assert runner.invoke(app, ["pandas", "nope.csv"]).exit_code == 1


@pytest.mark.parametrize("command", ["pyinstaller", "flask", "django-package"])
class TestPackaging:
    def test_uses_current_python(self, commands, script, command):
        result = runner.invoke(app, [command, str(script), "--install-deps"])
        assert result.exit_code == 0
        assert [cmd[0] for cmd in commands] == [sys.executable] * 2
        assert "pip" in commands[0]
        assert "PyInstaller" in commands[1]

    def test_build_failure_is_reported(self, commands, script, command):
        commands.failing = "PyInstaller"
        result = runner.invoke(app, [command, str(script), "--no-install-deps"])
        assert result.exit_code == 3
        assert "Build finished" not in result.output

    def test_pip_failure_stops_the_build(self, commands, script, command):
        commands.failing = "pip"
        result = runner.invoke(app, [command, str(script), "--install-deps"])
        assert result.exit_code == 3
        assert len(commands) == 1

    def test_declining_prompt_skips_pip(self, commands, script, command):
        result = runner.invoke(app, [command, str(script)], input="n\n")
        assert result.exit_code == 0
        assert len(commands) == 1
        assert "PyInstaller" in commands[0]

    def test_missing_script(self, commands, command):
        assert runner.invoke(app, [command, "nope.py"]).exit_code == 1
        assert commands == []


@pytest.mark.skipif(sys.version_info < (3, 11), reason="needs Python's -P option")
def test_project_files_cannot_replace_build_tools(script):
    (script.parent / "PyInstaller.py").write_text("open('hijacked', 'w')\n")
    script.write_text("def (\n")  # fails quickly, whichever module runs
    runner.invoke(app, ["pyinstaller", str(script), "--no-install-deps"])
    assert not (script.parent / "hijacked").exists()


def test_relative_icon_becomes_absolute(tmp_path, commands, script):
    icon = tmp_path / "icon.ico"
    icon.touch()
    runner.invoke(app, ["pyinstaller", str(script), "--icon", "icon.ico", "--no-install-deps"])
    assert f"--icon={icon.resolve()}" in commands[0]


def test_flask_bundles_templates(commands, script):
    (script.parent / "templates").mkdir()
    runner.invoke(app, ["flask", str(script), "--no-install-deps"])
    assert "--add-data" in commands[0]
