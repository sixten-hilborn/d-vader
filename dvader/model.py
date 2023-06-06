from typing import NamedTuple


class Model(NamedTuple):
    width: int
    height: int
    weather: str


def test_data():
    return Model(width=800, height=480, weather="Weather: Sunny!")
