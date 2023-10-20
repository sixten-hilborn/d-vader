from abc import ABC, abstractmethod
from enum import Enum, auto
from ..model import Temperature
from typing import NamedTuple, List, TypeVar, Any, Iterable
from datetime import datetime, timedelta
import requests
import json


T = TypeVar("T")


class ValueRange(NamedTuple):
    min: Any
    max: Any


class WeatherSymbol(Enum):
    VARIABLE_CLOUDINESS = auto()


class WeatherEntry(NamedTuple):
    temperature: Temperature
    precipitation_min: float
    precipitation_max: float
    precipitation_mean: float
    symbol: WeatherSymbol
    datetime: datetime


class WeatherStatistics(NamedTuple):
    temperatures: ValueRange
    precipitation_mean: float
    symbol: WeatherSymbol


class Weather(NamedTuple):
    entries: List[WeatherEntry]

    def current_weather(self) -> WeatherEntry:
        return self.entries[0]

    def statistics_today(self) -> WeatherStatistics:
        def is_today(entry: WeatherEntry):
            tzinfo = entry.datetime.tzinfo
            today = datetime.now(tz=tzinfo).replace(
                hour=0, minute=0, second=0, microsecond=0
            )  # workaround as datetime.today() use naive (None) tz
            tomorrow = today + timedelta(days=1)
            return entry.datetime >= today and entry.datetime < tomorrow

        return self._statistics(list(filter(is_today, self.entries)))

    def _statistics(self, filtered: List[WeatherEntry]) -> WeatherStatistics:
        def temperatures(entries: Iterable[WeatherEntry]):
            return (entry.temperature for entry in entries)

        return WeatherStatistics(
            temperatures=ValueRange(
                min=min(temperatures(filtered)), max=max(temperatures(filtered))
            ),
            precipitation_mean=sum(e.precipitation_mean for e in filtered),
            symbol=WeatherSymbol.VARIABLE_CLOUDINESS,
        )


class BaseWeatherProvider(ABC):
    @abstractmethod
    def get_weather(self) -> Weather:
        pass

    def _get_response_json(self, url, headers={}):
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        response_data = response.text
        return json.loads(response_data)
