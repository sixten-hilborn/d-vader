from typing import NamedTuple, Tuple, Optional
from datetime import datetime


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


class Model(NamedTuple):
    size: Tuple[int, int]
    temperatures: Optional[Temperatures]
    datetime: datetime

    @property
    def width(self):
        return self.size[0]

    @property
    def height(self):
        return self.size[1]


def test_data(size: Tuple[int, int]):
    return Model(
        size=size,
        temperatures=Temperatures(
            current=Temperature(0),
            min=Temperature.from_celsius(-18),
            max=Temperature.from_celsius(32),
        ),
        datetime=datetime.now(),
    )
