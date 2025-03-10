from .model import (
    Model,
    Temperatures,
    CalendarEntry,
    SimpleDirections,
    Weather,
    WifiQrCode,
)
from .config import Config
from .weather.smhi import SMHI
from .calendar.google import GoogleCalendar, CalendarEvent, TimeRange, DayRange
from .directions.google import GoogleMaps
from datetime import datetime, timedelta, timezone
from typing import List, Optional
import logging
import wifi_qrcode_generator.generator
import base64
from io import BytesIO


class Provider:
    def __init__(self, config: Config):
        self.config = config

    def generate_model(self):
        weather = self._get_weather()
        calendar_entries = self._get_calendar()

        return Model(
            size=self.config.display.size,
            render=self.config.render,
            weather=weather,
            calendar_entries=calendar_entries,
            datetime=datetime.now(),
            wifi=self._get_wifi(),
        )

    def generate_config_model(self):
        """Similar to generate_model but does not fetch data from remote sources"""
        return Model(
            size=self.config.display.size,
            render=self.config.render,
            weather=None,
            calendar_entries=None,
            datetime=datetime.now(),
            wifi=None,
        )

    def _get_weather(self):
        if not self.config.email or not self.config.location:
            return None

        try:
            weather = SMHI(
                self.config.email,
                self.config.location,
            ).get_weather()
            stats = weather.statistics_today()
            return Weather(
                temperatures=Temperatures(
                    current=weather.current_weather().temperature,
                    min=stats.temperatures.min,
                    max=stats.temperatures.max,
                ),
                precipitation_mean=stats.precipitation_mean,
            )
        except Exception as e:
            logging.error(f"Could not fetch temperature: {e}")
            return None

    def _get_calendar(self) -> Optional[List[CalendarEntry]]:
        try:
            now = datetime.now(timezone.utc)
            to_date = now + timedelta(hours=18)
            google_calendar = GoogleCalendar(from_date=now, to_date=to_date)

            entries: List[CalendarEntry] = []
            for calendar in self.config.calendars:
                assert calendar.service == "google"
                for event in google_calendar.get_calendar_events(
                    google_calendar_id=calendar.calendar_id
                ):
                    entries.append(
                        CalendarEntry(event=event, directions=None, calendar=calendar)
                    )

            tz = _find_tzinfo(entries)

            def events_key(e: CalendarEntry):
                t = e.event.time
                if isinstance(t, DayRange):
                    return datetime.combine(t.start, datetime.min.time(), tzinfo=tz)
                else:
                    return t.start

            entries.sort(key=events_key)

            return self._apply_directions(entries)
        except Exception as e:
            logging.error(f"Could not fetch calendar: {e}")
            return None

    def _apply_directions(self, entries: List[CalendarEntry]) -> List[CalendarEntry]:
        if not self.config.directions or not self.config.address:
            return entries
        assert self.config.directions.service == "google"
        directions_provider = GoogleMaps(key=self.config.directions.key)

        directed_entries: List[CalendarEntry] = []
        for event, _, calendar in entries:
            directed_entries.append(
                CalendarEntry(
                    event=event,
                    directions=self._try_get_directions(event, directions_provider),
                    calendar=calendar,
                )
            )
        return directed_entries

    def _try_get_directions(
        self, event: CalendarEvent, directions_provider: GoogleMaps
    ) -> Optional[SimpleDirections]:
        assert self.config.address
        try:
            if not event.location or not isinstance(event.time, TimeRange):
                return None
            directions = directions_provider.get_directions(
                origin=self.config.address,
                destination=event.location,
                arrival_time=event.time.start,
                start_offset=timedelta(seconds=self.config.address_walk_offset)
            )

            if (
                len(directions) >= 2
                and not hasattr(directions[0].details, "line_name")
                and hasattr(directions[1].details, "line_name")
            ):
                return SimpleDirections(
                    leave_home=directions[0],
                    first_transit=directions[1],
                    arrival_time=directions[-1].arrival_time,
                )
            elif len(directions) == 1 and not hasattr(
                directions[0].details, "line_name"
            ):
                return SimpleDirections(
                    leave_home=directions[0],
                    first_transit=None,
                    arrival_time=directions[-1].arrival_time,
                )

            return None
        except Exception as e:
            logging.error(f"Could not fetch directions: {e}")
            return None

    def _get_wifi(self):
        if not self.config.wifi:
            return None
        qr_code = wifi_qrcode_generator.generator.wifi_qrcode(
            ssid=self.config.wifi.ssid,
            hidden=self.config.wifi.hidden,
            authentication_type=self.config.wifi.authentication_type,
            password=self.config.wifi.password,
        )
        qr_image = qr_code.make_image()
        buffered = BytesIO()
        qr_image.save(buffered, format="PNG")
        image_str = base64.b64encode(buffered.getvalue())
        return WifiQrCode(ssid=self.config.wifi.ssid, image_base64=image_str)


def _find_tzinfo(entries: List[CalendarEntry]):
    for entry in entries:
        event = entry.event
        if isinstance(event.time, TimeRange) and event.time.start.tzinfo:
            return event.time.start.tzinfo
    return None
