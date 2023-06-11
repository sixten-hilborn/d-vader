from typing import NamedTuple, Tuple
from datetime import datetime


class Model(NamedTuple):
    size: Tuple[int, int]
    weather: str
    datetime: datetime

    @property
    def width(self):
        return self.size[0]

    @property
    def height(self):
        return self.size[1]


def test_data(size: Tuple[int, int]):
    return Model(size=size, weather="Weather: Sunny!", datetime=datetime.now())
