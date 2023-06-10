from typing import NamedTuple, Tuple


class Model(NamedTuple):
    size: Tuple[int, int]
    weather: str

    @property
    def width(self):
        return self.size[0]

    @property
    def height(self):
        return self.size[1]


def test_data(size: Tuple[int, int]):
    return Model(size=size, weather="Weather: Sunny!")
