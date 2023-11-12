from typing import NamedTuple, Tuple, Optional, List
from datetime import datetime
from .calendar.base_provider import CalendarEvent
from .directions.base_provider import Directions
from .config import Calendar, Render


class Temperature(NamedTuple):
    value: float

    @classmethod
    def from_celsius(cls, celsius):
        return Temperature(celsius + 273.15)

    @property
    def celsius(self):
        return self.value - 273.15


class Temperatures(NamedTuple):
    current: Temperature
    min: Temperature
    max: Temperature


class Weather(NamedTuple):
    temperatures: Temperatures
    precipitation_mean: float


class SimpleDirections(NamedTuple):
    leave_home: Directions  # .details is always WalkingDetails
    first_transit: Optional[Directions]  # .details is always TransitDetails
    arrival_time: datetime


class CalendarEntry(NamedTuple):
    event: CalendarEvent
    directions: Optional[SimpleDirections]
    calendar: Calendar


class WifiQrCode(NamedTuple):
    ssid: str
    image_base64: bytes


class Model(NamedTuple):
    size: Tuple[int, int]
    render: Render
    weather: Optional[Weather]
    calendar_entries: Optional[List[CalendarEntry]]
    datetime: datetime
    wifi: Optional[WifiQrCode]

    @property
    def width(self):
        return self.size[0]

    @property
    def height(self):
        return self.size[1]
