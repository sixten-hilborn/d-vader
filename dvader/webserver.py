from flask import Flask, render_template, Response
from .config import (
    get_template_web_dir,
    get_static_web_dir,
    load_or_default as load_or_default_config,
)
from .provider import Provider
from .model import Model, Temperature, Temperatures, Weather
from datetime import datetime


app = Flask(
    __name__, template_folder=get_template_web_dir(), static_folder=get_static_web_dir()
)


@app.route("/")
def index():
    provider = Provider(load_or_default_config())
    return render_template("d-vader.html", model=provider.generate_model())


@app.route("/styles.css")
def styles():
    provider = Provider(load_or_default_config())
    return Response(
        render_template("styles.css", model=provider.generate_config_model()),
        mimetype="text/css",
    )


@app.route("/test1")
def test1():
    config = load_or_default_config()
    test_data = Model(
        size=config.display.size,
        render=config.render,
        weather=Weather(
            temperatures=Temperatures(
                current=Temperature(0),
                min=Temperature.from_celsius(-18),
                max=Temperature.from_celsius(32),
            ),
            precipitation_mean=2.1,
        ),
        calendar_entries=[],
        datetime=datetime.now(),
        wifi=None,
    )
    return render_template("d-vader.html", model=test_data)


if __name__ == "__main__":
    app.run(debug=True)
