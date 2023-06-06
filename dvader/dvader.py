from .model import test_data
from .render_html import render_html_to_image, generate_html_file
from .epd_emulator import EpdEmulator
import logging


def main():
    logging.basicConfig(level=logging.DEBUG)

    model = test_data()
    html_content = generate_html_file(model, template_filename="d-vader.html")
    image = render_html_to_image(html_content, size=(model.width, model.height))

    display = EpdEmulator(size=(model.width, model.height))
    display.init()
    display.display(display.getbuffer(image))
    # Always sleep after updating the screen to avoid unnecessary power consumption and decreased hardware lifetime
    display.sleep()


if __name__ == "__main__":
    main()
