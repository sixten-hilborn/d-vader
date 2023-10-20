import logging
from .base_provider import BaseWeatherProvider, Weather, WeatherSymbol, WeatherEntry
from ..model import Temperature
from ..config import Location
from enum import Enum
import dateutil.parser


# Reference: https://opendata.smhi.se/apidocs/metfcst/parameters.html#parameter-wsymb
class Wsymb2(Enum):
    CLEAR_SKY = 1
    NEARLY_CLEAR_SKY = 2
    VARIABLE_CLOUDINESS = 3
    HALFCLEAR_SKY = 4
    CLOUDY_SKY = 5
    OVERCAST = 6
    FOG = 7
    LIGHT_RAIN_SHOWERS = 8
    MODERATE_RAIN_SHOWERS = 9
    HEAVY_RAIN_SHOWERS = 10
    THUNDERSTORM = 11
    LIGHT_SLEET_SHOWERS = 12
    MODERATE_SLEET_SHOWERS = 13
    HEAVY_SLEET_SHOWERS = 14
    LIGHT_SNOW_SHOWERS = 15
    MODERATE_SNOW_SHOWERS = 16
    HEAVY_SNOW_SHOWERS = 17
    LIGHT_RAIN = 18
    MODERATE_RAIN = 19
    HEAVY_RAIN = 20
    THUNDER = 21
    LIGHT_SLEET = 22
    MODERATE_SLEET = 23
    HEAVY_SLEET = 24
    LIGHT_SNOWFALL = 25
    MODERATE_SNOWFALL = 26
    HEAVY_SNOWFALL = 27

    def describe(self):
        return {
            Wsymb2.CLEAR_SKY: "Clear sky",
            Wsymb2.NEARLY_CLEAR_SKY: "Nearly clear sky",
            Wsymb2.VARIABLE_CLOUDINESS: "Variable cloudiness",
            Wsymb2.HALFCLEAR_SKY: "Halfclear sky",
            Wsymb2.CLOUDY_SKY: "Cloudy sky",
            Wsymb2.OVERCAST: "Overcast",
            Wsymb2.FOG: "Fog",
            Wsymb2.LIGHT_RAIN_SHOWERS: "Light rain showers",
            Wsymb2.MODERATE_RAIN_SHOWERS: "Moderate rain showers",
            Wsymb2.HEAVY_RAIN_SHOWERS: "Heavy rain showers",
            Wsymb2.THUNDERSTORM: "Thunderstorm",
            Wsymb2.LIGHT_SLEET_SHOWERS: "Light sleet showers",
            Wsymb2.MODERATE_SLEET_SHOWERS: "Moderate sleet showers",
            Wsymb2.HEAVY_SLEET_SHOWERS: "Heavy sleet showers",
            Wsymb2.LIGHT_SNOW_SHOWERS: "Light snow showers",
            Wsymb2.MODERATE_SNOW_SHOWERS: "Moderate snow showers",
            Wsymb2.HEAVY_SNOW_SHOWERS: "Heavy snow showers",
            Wsymb2.LIGHT_RAIN: "Light rain",
            Wsymb2.MODERATE_RAIN: "Moderate rain",
            Wsymb2.HEAVY_RAIN: "Heavy rain",
            Wsymb2.THUNDER: "Thunder",
            Wsymb2.LIGHT_SLEET: "Light sleet",
            Wsymb2.MODERATE_SLEET: "Moderate sleet",
            Wsymb2.HEAVY_SLEET: "Heavy sleet",
            Wsymb2.LIGHT_SNOWFALL: "Light snowfall",
            Wsymb2.MODERATE_SNOWFALL: "Moderate snowfall",
            Wsymb2.HEAVY_SNOWFALL: "Heavy snowfall",
        }[self]

    def to_weather_symbol(self):
        return {
            Wsymb2.CLEAR_SKY: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.NEARLY_CLEAR_SKY: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.VARIABLE_CLOUDINESS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.HALFCLEAR_SKY: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.CLOUDY_SKY: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.OVERCAST: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.FOG: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.LIGHT_RAIN_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.MODERATE_RAIN_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.HEAVY_RAIN_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.THUNDERSTORM: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.LIGHT_SLEET_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.MODERATE_SLEET_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.HEAVY_SLEET_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.LIGHT_SNOW_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.MODERATE_SNOW_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.HEAVY_SNOW_SHOWERS: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.LIGHT_RAIN: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.MODERATE_RAIN: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.HEAVY_RAIN: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.THUNDER: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.LIGHT_SLEET: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.MODERATE_SLEET: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.HEAVY_SLEET: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.LIGHT_SNOWFALL: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.MODERATE_SNOWFALL: WeatherSymbol.VARIABLE_CLOUDINESS,
            Wsymb2.HEAVY_SNOWFALL: WeatherSymbol.VARIABLE_CLOUDINESS,
        }[self]


class SMHI(BaseWeatherProvider):
    def __init__(self, smhi_self_id, location: Location):
        self.smhi_self_id = smhi_self_id
        self.location = location

    def get_weather(self):
        # Reference: https://opendata.smhi.se/apidocs/metfcst/get-forecast.html#get-point-forecast

        url = (
            "https://opendata-download-metfcst.smhi.se"
            "/api/category/pmp3g/version/2/geotype/point/lon/{:.6f}/lat/{:.6f}/data.json"
        ).format(self.location.longitude, self.location.latitude)

        headers = {"User-Agent": self.smhi_self_id}

        response_data = self._get_response_json(url, headers=headers)
        logging.debug(response_data)
        weather_data = response_data["timeSeries"]
        logging.debug("get_weather() - {}".format(weather_data))

        def value(param):
            values = param["values"]
            assert len(values) == 1
            return values[0]

        weather_data_entries = []
        for data in weather_data:
            valid_time = data["validTime"]
            params = {}
            for param in data["parameters"]:
                params[param["name"]] = param

            weather_data_entries.append(
                WeatherEntry(
                    temperature=Temperature.from_celsius(value(params["t"])),
                    precipitation_min=value(params["pmin"]),
                    precipitation_max=value(params["pmax"]),
                    precipitation_mean=value(params["pmean"]),
                    symbol=Wsymb2(value(params["Wsymb2"])).to_weather_symbol(),
                    datetime=dateutil.parser.isoparse(valid_time),
                )
            )

        return Weather(entries=weather_data_entries)
