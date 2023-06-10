from .config import get_default_resolution, get_default_display_driver_name
from .protocols import DisplayProtocol


def create_default_display(
    display_driver_name=get_default_display_driver_name(), size=get_default_resolution()
) -> DisplayProtocol:
    try:
        import epaper

        display = epaper.epaper(display_driver_name).EPD()
        assert (display.width, display.height) == size
        return display
    except ModuleNotFoundError:
        from .epd_emulator import EpdEmulator

        return EpdEmulator(size=size)
