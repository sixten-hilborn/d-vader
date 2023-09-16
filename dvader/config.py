from pathlib import Path
from typing import NamedTuple, Tuple, Optional, List


class Location(NamedTuple):
    latitude: float
    longitude: float


class Calendar(NamedTuple):
    name: str
    service: str
    calendar_id: str


class Directions(NamedTuple):
    service: str
    key: str


class Config(NamedTuple):
    size: Tuple[int, int]
    location: Optional[Location] = None
    email: Optional[str] = None
    address: Optional[str] = None
    calendars: List[Calendar] = []
    directions: Optional[Directions] = None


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


def get_default_resolution():
    """The resolution used by the emulator. Should ideally match the resolution of the display
    that get_default_display_driver_name() refers to"""
    return (800, 480)


def get_default_display_driver_name():
    return "epd7in5_V2"
