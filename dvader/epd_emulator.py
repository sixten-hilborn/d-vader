import pygame
from typing import Tuple
from PIL.Image import Image


class EpdEmulator:
    def __init__(self, size: Tuple[int, int]):
        pygame.init()
        self.size = size
        self.image_to_display = None
        self.window = pygame.display.set_mode(self.size)

    def __del__(self):
        pygame.quit()

    def init(self):
        return 0

    def Clear(self):
        pass

    def getbuffer(self, image: Image):
        image = image.convert(mode='RGB')
        return pygame.image.frombuffer(
            image.tobytes(), image.size, image.mode).convert()

    def display(self, image: pygame.Surface):
        self.image_to_display = image

    def sleep(self):
        pass

    def render(self):
        running = True
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        self.window.fill("white")
        if self.image_to_display:
            self.window.blit(self.image_to_display, (0, 0))
        pygame.display.flip()
        return running

    @property
    def width(self):
        return self.size[0]

    @property
    def height(self):
        return self.size[1]
