from pathlib import Path


def get_dvader_dir():
    return Path(__file__).resolve().parent


def get_root_dir():
    """Git repo directory"""
    return get_dvader_dir().parent


def get_template_web_dir():
    """Directory for storing html templates."""
    return get_root_dir()


def get_static_web_dir():
    """Directory for storing static web data like css, icons etc."""
    return get_root_dir()
