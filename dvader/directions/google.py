from .base_provider import (
    BaseDirectionsProvider,
    Directions,
    WalkingDetails,
    TransitDetails,
)
import googlemaps
import datetime
import logging


class GoogleMaps(BaseDirectionsProvider):
    def __init__(self, key: str):
        self.gmaps = googlemaps.Client(key=key)

    def get_directions(
        self,
        origin: str,
        destination: str,
        arrival_time: datetime.datetime,
        start_offset: datetime.timedelta,
    ) -> list[Directions]:
        directions_result = self.gmaps.directions(  # type: ignore
            origin=origin,
            destination=destination,
            mode="transit",
            arrival_time=arrival_time,
        )
        if len(directions_result) == 0:
            # no route / already there
            return []

        legs = directions_result[0]["legs"][0]

        directions_list = []
        if "departure_time" not in legs:
            steps = legs.get("steps")
            if len(steps) == 1 and steps[0]["travel_mode"] == "WALKING":
                directions_list.append(
                    Directions(
                        departure_time=arrival_time
                        - datetime.timedelta(seconds=steps[0]["duration"]["value"])
                        - start_offset,
                        arrival_time=arrival_time,
                        details=WalkingDetails(),
                    )
                )
            return directions_list
        start_time = (
            datetime.datetime.fromtimestamp(legs["departure_time"]["value"])
            - start_offset
        )
        for step in legs["steps"]:
            mode = step["travel_mode"]
            if mode == "WALKING":
                directions_list.append(
                    Directions(
                        departure_time=start_time,
                        arrival_time=start_time
                        + datetime.timedelta(seconds=step["duration"]["value"]),
                        details=WalkingDetails(),
                    )
                )
            elif mode == "TRANSIT":
                transit_details = step["transit_details"]
                departure_time = datetime.datetime.fromtimestamp(
                    transit_details["departure_time"]["value"]
                )
                transit_arrival_time = datetime.datetime.fromtimestamp(
                    transit_details["arrival_time"]["value"]
                )
                line = transit_details["line"]
                vehicle = line["vehicle"]
                icon_url = "https:" + vehicle.get("local_icon", vehicle["icon"])
                line_name = line.get("short_name") or line["name"].split(" ")[0]
                directions_list.append(
                    Directions(
                        departure_time=departure_time,
                        arrival_time=transit_arrival_time,
                        details=TransitDetails(
                            line_name=line_name,
                            destination_name=transit_details["headsign"],
                            icon_url=icon_url,
                        ),
                    )
                )
                start_time = transit_arrival_time
            else:
                logging.warn(f"Unknown or unsupported travel mode: {mode}")

        return directions_list
