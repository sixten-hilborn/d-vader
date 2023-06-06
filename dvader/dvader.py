from jinja2 import Environment, FileSystemLoader, select_autoescape
from .config import get_template_web_dir, get_static_web_dir
from .model import test_data


def main():
    env = Environment(
        loader=FileSystemLoader(get_template_web_dir()),
        autoescape=select_autoescape(),
    )
    template = env.get_template("d-vader.html")
    print(template.render(model=test_data(), url_for=url_for))


def url_for(endpoint, *, filename=None):
    """Emulate Flask's url_for for our use cases"""
    assert endpoint == "static"
    return get_static_web_dir() / filename


if __name__ == "__main__":
    main()
