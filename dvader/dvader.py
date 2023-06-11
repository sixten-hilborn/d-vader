from .model import test_data
from .render_html import render_html_to_image, generate_html_file


def main():
    model = test_data()
    html_content = generate_html_file(model, template_filename="d-vader.html")
    print(html_content)


if __name__ == "__main__":
    main()
