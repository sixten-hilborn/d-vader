from abc import ABC, abstractmethod
from typing import NamedTuple, Union
from datetime import datetime


class WalkingDetails(NamedTuple):
    pass


class TransitDetails(NamedTuple):
    line_name: str  # the line number, e.g. "18"
    destination_name: str  # name of the destination, e.g. "Farsta strand"
    icon_url: str


class Directions(NamedTuple):
    departure_time: datetime
    arrival_time: datetime
    details: Union[WalkingDetails, TransitDetails]


class BaseDirectionsProvider(ABC):
    @abstractmethod
    def get_directions(
        self, origin: str, destination: str, arrival_time: datetime
    ) -> list[Directions]:
        """
        Implement this method.
        """
        pass
