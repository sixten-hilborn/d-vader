import datetime
from .base_provider import BaseCalendarProvider, CalendarEvent, TimeRange, DayRange
import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


class GoogleCalendar(BaseCalendarProvider):
    def __init__(self, from_date: datetime.datetime, to_date: datetime.datetime):
        self.from_date = from_date
        self.to_date = to_date
        self.credentials = None

    def get_google_credentials(self):
        if self.credentials:
            return self.credentials
        # The file gcal-token.json stores the user's access and refresh tokens, and is
        # created automatically when the authorization flow completes for the first
        # time.
        creds = None
        if os.path.exists("gcal-token.json"):
            creds = Credentials.from_authorized_user_file("gcal-token.json", SCOPES)
        # If there are no (valid) credentials available, let the user log in.
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
                creds = flow.run_local_server(port=0)
            # Save the credentials for the next run
            with open("gcal-token.json", "w") as token:
                token.write(creds.to_json())
        self.credentials = creds
        return self.credentials

    def get_calendar_events(self, google_calendar_id: str) -> list[CalendarEvent]:
        calendar_events = []
        with build(
            "calendar",
            "v3",
            credentials=self.get_google_credentials(),
            cache_discovery=False,
        ) as service:

            # Call the Calendar API
            events_result = (
                service.events()
                .list(
                    calendarId=google_calendar_id,
                    timeMin=to_rfc3339(self.from_date),
                    timeMax=to_rfc3339(self.to_date),
                    singleEvents=True,
                    orderBy="startTime",
                )
                .execute()
            )

            for event in events_result.get("items", []):
                # Skip private events
                if event.get("visibility") == "private":
                    continue

                if event["start"].get("date"):
                    start_date = datetime.date.fromisoformat(event["start"].get("date"))
                    end_date = datetime.date.fromisoformat(event["end"].get("date"))
                    time_range = DayRange(start=start_date, end=end_date)
                else:
                    start_time = datetime.datetime.fromisoformat(
                        event["start"].get("dateTime")
                    )
                    end_time = datetime.datetime.fromisoformat(
                        event["end"].get("dateTime")
                    )
                    time_range = TimeRange(start=start_time, end=end_time)

                summary = event["summary"]
                location = event.get("location")

                calendar_events.append(
                    CalendarEvent(
                        summary=summary,
                        time=time_range,
                        location=location,
                    )
                )

            return calendar_events


def to_rfc3339(dt: datetime.datetime):
    assert dt.utcoffset() == datetime.timedelta(), "datetime must be in UTC"
    return dt.replace(tzinfo=None).isoformat() + "Z"
