from abc import ABC, abstractmethod
from typing import NamedTuple, Optional, Union
from datetime import datetime, date


class TimeRange(NamedTuple):
    start: datetime
    end: datetime

    @property
    def is_all_day(self):
        return False


class DayRange(NamedTuple):
    start: date
    end: date  # day past end, e.g. single-day event starting 2023-01-01 will have end date 2023-01-02

    @property
    def is_all_day(self):
        return True


class CalendarEvent(NamedTuple):
    summary: str
    time: Union[TimeRange, DayRange]
    location: Optional[str]


class BaseCalendarProvider(ABC):
    @abstractmethod
    def get_calendar_events(self) -> list[CalendarEvent]:
        """
        Implement this method.
        """
        pass
