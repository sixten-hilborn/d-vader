from dvader.render_html import render_html_to_image
import unittest


class TestRenderHtml(unittest.TestCase):

    def test_render_html_to_image(self):
        image = render_html_to_image("<html></html>", (400, 300))
        self.assertEqual(image.width, 400)
        self.assertEqual(image.height, 300)
