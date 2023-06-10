from .model import test_data
from .render_html import render_html_to_image, generate_html_file
from .display_wrapper import create_default_display
import logging


def main():
    logging.basicConfig(level=logging.DEBUG)

    display = create_default_display()
    model = test_data(size=(display.width, display.height))
    html_content = generate_html_file(model, template_filename="d-vader.html")
    image = render_html_to_image(html_content, size=model.size)

    display.init()
    display.display(display.getbuffer(image))
    # Always sleep after updating the screen to avoid unnecessary power consumption and decreased hardware lifetime
    display.sleep()


if __name__ == "__main__":
    main()
