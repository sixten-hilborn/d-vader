from html2image import Html2Image
from typing import Tuple, Optional
from pathlib import Path
from .config import get_template_web_dir, get_static_web_dir
from .model import Model
import os
import logging
import tempfile
from PIL import Image
from jinja2 import Environment, FileSystemLoader, select_autoescape
from contextlib import contextmanager


@contextmanager
def generate_html_file(model: Model, template_filename: str, template_dir: Path = get_template_web_dir()):
    env = Environment(
        loader=FileSystemLoader(template_dir),
        autoescape=select_autoescape(),
    )

    tempfiles = []

    def url_for(endpoint, filename: Optional[Path] = None):
        """Emulate Flask's url_for for our use cases"""

        if endpoint == 'styles':
            template = env.get_template('styles.css')
            temp_filename = get_static_web_dir() / 'styles-rendered.css'
            with open(temp_filename, 'w') as f:
                f.write(template.render(model=model, url_for=url_for))
            tempfiles.append(temp_filename)
            return temp_filename

        assert endpoint == "static" and filename is not None
        return get_static_web_dir() / filename

    try:
        template = env.get_template(template_filename)
        html_file = template.render(model=model, url_for=url_for)
        logging.debug(f"generated html file from template: {html_file}")
        yield html_file
    finally:
        if tempfiles:
            logging.debug(f"removing temporary files: {tempfiles}")
            for filename in tempfiles:
                os.remove(filename)


def render_html_to_image(html: str, size: Tuple[int, int]):
    with tempfile.TemporaryDirectory() as tmpdirname:
        logging.debug(f"created temporary directory {tmpdirname}")
        output = render_html_to_file(
            html=html,
            output_path=Path(tmpdirname),
            size=size,
        )
        logging.debug(f"screenshot as {output}")
        return Image.open(output).convert(mode="1")


def render_html_to_file(html: str, output_path, size: Tuple[int, int]):
    hti = Html2Image(
        custom_flags=["--hide-scrollbars"],
        output_path=output_path,
    )  # override flags to prohibit the library from adding the --default-background-color flag
    hti.size = size
    logging.debug(f"saving screenshot to {output_path}")
    [path] = hti.screenshot(html_str=html)
    return Path(path)
