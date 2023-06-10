from PIL.Image import Image
import time
from .config import get_default_resolution, get_default_display_driver_name
from .protocols import DisplayProtocol


class DisplayWrapper:
    def __init__(self, display: DisplayProtocol):
        self.display = display

    def init(self):
        self.display.init()
        self.display.Clear()

    def show(self, image: Image):
        self.display.display(self.display.getbuffer(image))

    def sleep(self):
        self.display.sleep()

    def wait_until(self, predicate):
        while not predicate():
            render = getattr(self.display, "render", None)
            if render is not None:
                if not render():
                    return False
            time.sleep(0.01)
        return True

    @property
    def size(self):
        return (self.display.width, self.display.height)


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
