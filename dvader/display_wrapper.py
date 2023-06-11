from PIL.Image import Image
import contextlib
import logging
import time
from .config import get_default_resolution, get_default_display_driver_name
from .protocols import DisplayProtocol


class DisplayWrapper:
    def __init__(self, display: DisplayProtocol):
        self.display = display
        self.is_inited = False

    def init(self):
        self.display.init()
        self.is_inited = True

    def shutdown(self):
        logging.debug('Shutting down display')
        if not self.is_inited:
            self.init()
        self.display.Clear()
        self.sleep()

    def show(self, image: Image):
        self.display.display(self.display.getbuffer(image))

    def sleep(self):
        self.display.sleep()
        self.is_inited = False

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


@contextlib.contextmanager
def create_display_wrapper(display: DisplayProtocol):
    wrapper = DisplayWrapper(display)
    try:
        yield wrapper
    finally:
        # Always shutdown (clear&sleep) display to avoid burn-in effects in hardware
        wrapper.shutdown()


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
