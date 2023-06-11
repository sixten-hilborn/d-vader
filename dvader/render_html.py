from html2image import Html2Image
from typing import Tuple
from pathlib import Path
from .config import get_template_web_dir, get_static_web_dir
from .model import Model
import logging
import tempfile
from PIL import Image
from jinja2 import Environment, FileSystemLoader, select_autoescape


def generate_html_file(model: Model, template_filename: str, template_dir: Path = get_template_web_dir()):
    def url_for(endpoint, *, filename: Path):
        """Emulate Flask's url_for for our use cases"""
        assert endpoint == "static"
        return get_static_web_dir() / filename

    env = Environment(
        loader=FileSystemLoader(template_dir),
        autoescape=select_autoescape(),
    )
    template = env.get_template(template_filename)
    html_file = template.render(model=model, url_for=url_for)
    logging.debug(f"generated html file from template: {html_file}")
    return html_file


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
