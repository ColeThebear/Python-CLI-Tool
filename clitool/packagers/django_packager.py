from ._build import build


def package_django_app(script_path, install_deps=None):
    build(script_path, ["--onefile", "--console"], install_deps)
