from dvader.render_html import render_html_to_image, generate_html_file
from dvader.model import Model, Render
from datetime import datetime
from pathlib import Path
import unittest
import tempfile
import os


class TestRenderHtml(unittest.TestCase):
    def test_generate_html_file(self):
        filename = "template.html"
        with tempfile.TemporaryDirectory() as tmpdirname:
            template_dir = Path(tmpdirname)
            with open(template_dir / filename, "w") as f:
                f.write("<body>{{ model.width }}</body>")
            with generate_html_file(
                Model(
                    size=(400, 0),
                    render=Render(),
                    weather=None,
                    calendar_entries=[],
                    datetime=datetime.now(),
                    wifi=None,
                ),
                template_filename=filename,
                template_dir=template_dir,
            ) as html_file:
                self.assertEqual(html_file, "<body>400</body>")

    @unittest.skipIf(os.environ.get('CI') == 'true', "html2image currently not working in sandbox environment")
    def test_render_html_to_image(self):
        image = render_html_to_image("<html></html>", (400, 300))
        self.assertEqual(image.width, 400)
        self.assertEqual(image.height, 300)
