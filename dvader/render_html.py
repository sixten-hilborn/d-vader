from html2image import Html2Image
from typing import Tuple
from pathlib import Path
import logging
import tempfile
from PIL import Image


def render_html_to_image(html: str, size: Tuple[int, int]):
    with tempfile.TemporaryDirectory() as tmpdirname:
        logging.debug(f"created temporary directory {tmpdirname}")
        output = render_html_to_file(
            html=html,
            output_path=Path(tmpdirname),
            size=size,
        )
        logging.debug(f"screenshot as {output}")
        return Image.open(output).convert(mode='1')


def render_html_to_file(html: str, output_path, size: Tuple[int, int]):
    hti = Html2Image(
        custom_flags=["--hide-scrollbars"],
        output_path=output_path,
    )  # override flags to prohibit the library from adding the --default-background-color flag
    hti.size = size
    logging.debug(f'saving screenshot to {output_path}')
    [path] = hti.screenshot(html_str=html)
    return Path(path)
