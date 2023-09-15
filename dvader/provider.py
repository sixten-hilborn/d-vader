from .model import Model, Temperatures, Temperature
from .config import Config
from datetime import datetime
from .weather.smhi import SMHI


class Provider:
    def __init__(self, config: Config):
        self.config = config

    def generate_model(self):
        if self.config.email and self.config.location:
            weather = SMHI(
                self.config.email,
                self.config.location,
            ).get_weather()
            stats = weather.statistics_today()
            temperatures = Temperatures(
                current=weather.current_weather().temperature,
                min=stats.temperatures.min,
                max=stats.temperatures.max,
            )
        else:
            temperatures = None

        return Model(
            size=self.config.size, temperatures=temperatures, datetime=datetime.now()
        )
