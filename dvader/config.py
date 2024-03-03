from pathlib import Path
from typing import (
    NamedTuple,
    Tuple,
    Optional,
    Union,
    List,
    get_type_hints,
    get_origin,
    get_args,
)
import json


class Display(NamedTuple):
    driver_name: str
    size: Tuple[int, int]


class Margin(NamedTuple):
    left: int = 0
    top: int = 0
    bottom: int = 0
    right: int = 0


class Render(NamedTuple):
    debug: bool = False
    margin: Margin = Margin()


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


class Wifi(NamedTuple):
    ssid: str
    password: str
    authentication_type: str = "WPA"
    hidden: bool = False


class Config(NamedTuple):
    display: Display
    render: Render = Render()
    location: Optional[Location] = None
    email: Optional[str] = None
    address: Optional[str] = None
    calendars: List[Calendar] = []
    directions: Optional[Directions] = None
    address_walk_offset: int = 0  # in seconds
    wifi: Optional[Wifi] = None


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


def load_or_default():
    filename = "dvader.json"
    try:
        with open(filename, "r") as f:
            return pack_named_tuple(json.load(f), Config)
    except FileNotFoundError:
        conf = default()
        with open(filename, "w") as f:
            json.dump(unpack_named_tuple(conf), f, indent=4)
        return conf


def default():
    return Config(display=Display(driver_name="epd7in5_V2", size=(800, 480)))


def unpack_named_tuple(obj):
    if isinstance(obj, dict):
        return {key: unpack_named_tuple(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [unpack_named_tuple(value) for value in obj]
    elif hasattr(obj, "_asdict"):
        return {key: unpack_named_tuple(value) for key, value in obj._asdict().items()}
    elif isinstance(obj, tuple):
        return tuple(unpack_named_tuple(value) for value in obj)
    else:
        return obj


def pack_named_tuple(args, named_tuple_type):
    hints = get_type_hints(named_tuple_type)
    for member, desired_type in hints.items():
        if hasattr(desired_type, "_asdict"):
            args[member] = pack_named_tuple(args[member], desired_type)
        elif get_origin(desired_type) is list:
            (inner_type,) = get_args(desired_type)
            if hasattr(inner_type, "_asdict"):
                args[member] = [
                    pack_named_tuple(elem, inner_type) for elem in args[member]
                ]
        elif get_origin(desired_type) is Union:
            inner_type, none_type = get_args(desired_type)
            assert none_type is type(
                None
            )  # unions other than Optional not yet supported
            if hasattr(inner_type, "_asdict"):
                args[member] = (
                    pack_named_tuple(args[member], inner_type)
                    if args[member] is not None
                    else None
                )
        elif get_origin(desired_type) is tuple:
            args[member] = tuple(args[member])
    return named_tuple_type(**args)
