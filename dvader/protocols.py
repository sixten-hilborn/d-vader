from typing import Protocol, Any
from PIL.Image import Image


class DisplayProtocol(Protocol):
    def init(self) -> int:
        return -1

    def Clear(self):
        pass

    def getbuffer(self, image: Image) -> Any:
        pass

    def display(self, image):
        pass

    def sleep(self):
        pass

    @property
    def width(self) -> int:
        return -1

    @property
    def height(self) -> int:
        return -1
