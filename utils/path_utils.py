import os
from pathlib import Path


def ensure_directory(path):
    if not path:
        return
    os.makedirs(path, exist_ok=True)


def ensure_parent_directory(path):
    folder = os.path.dirname(path)
    if folder:
        ensure_directory(folder)


def project_base_dir():
    return os.path.abspath(".")


def data_dir(base_dir=None):
    base = base_dir or project_base_dir()
    return os.path.join(base, "data")


def weather_dir(base_dir=None):
    return os.path.join(data_dir(base_dir), "weather")


def model_dir(base_dir=None):
    return os.path.join(data_dir(base_dir), "models")


def resolve_path(*parts):
    return os.path.join(*parts)


def ensure_project_dirs(base_dir=None):
    ensure_directory(data_dir(base_dir))
    ensure_directory(weather_dir(base_dir))
    ensure_directory(model_dir(base_dir))


def cwd_path(*parts):
    return os.path.join(project_base_dir(), *parts)
