from .config import load_or_default as load_or_default_config
from .provider import Provider
from .render_html import render_html_to_image, generate_html_file
from .display_wrapper import create_default_display, create_display_wrapper
import logging
from datetime import datetime


def main():
    logging.basicConfig(level=logging.DEBUG)

    config = load_or_default_config()
    with create_display_wrapper(create_default_display(config.display)) as display:
        provider = Provider(config)
        running = True
        while running:
            model = provider.generate_model()
            with generate_html_file(model, template_filename="d-vader.html") as html_content:
                image = render_html_to_image(html_content, size=model.size)

            display.init()
            display.show(image)
            # Always sleep after updating the screen to avoid unnecessary power consumption
            # and decreased hardware lifetime
            display.sleep()

            def time_changed():
                now = datetime.now()
                return (
                    model.datetime.hour != now.hour
                    or model.datetime.minute != now.minute
                )

            running = display.wait_until(time_changed)


if __name__ == "__main__":
    main()
