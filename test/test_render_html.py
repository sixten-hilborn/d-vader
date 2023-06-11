from dvader.render_html import render_html_to_image, generate_html_file
from dvader.model import Model
from pathlib import Path
import unittest
import tempfile


class TestRenderHtml(unittest.TestCase):
    def test_generate_html_file(self):
        filename = "template.html"
        with tempfile.TemporaryDirectory() as tmpdirname:
            template_dir = Path(tmpdirname)
            with open(template_dir / filename, "w") as f:
                f.write("<body>{{ model.width }}</body>")
            html_file = generate_html_file(
                Model(width=400, height=0, weather=""),
                template_filename=filename,
                template_dir=template_dir,
            )
        self.assertEqual(html_file, "<body>400</body>")

    def test_render_html_to_image(self):
        image = render_html_to_image("<html></html>", (400, 300))
        self.assertEqual(image.width, 400)
        self.assertEqual(image.height, 300)
