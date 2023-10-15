from flask import Flask, render_template
from .config import get_template_web_dir, get_static_web_dir, load_or_default as load_or_default_config
from .provider import Provider
from .model import Model, Temperature, Temperatures
from datetime import datetime


app = Flask(
    __name__, template_folder=get_template_web_dir(), static_folder=get_static_web_dir()
)

TEST_SIZE = (800, 480)


@app.route("/")
def index():
    provider = Provider(load_or_default_config())
    return render_template("d-vader.html", model=provider.generate_model())


@app.route("/test1")
def test1():
    test_data = Model(
        size=TEST_SIZE,
        temperatures=Temperatures(
            current=Temperature(0),
            min=Temperature.from_celsius(-18),
            max=Temperature.from_celsius(32),
        ),
        calendar_entries=[],
        datetime=datetime.now(),
    )
    return render_template("d-vader.html", model=test_data)


if __name__ == "__main__":
    app.run(debug=True)
