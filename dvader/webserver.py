from flask import Flask, render_template
from .config import Config, get_template_web_dir, get_static_web_dir, get_default_resolution
from .provider import Provider


app = Flask(
    __name__, template_folder=get_template_web_dir(), static_folder=get_static_web_dir()
)


@app.route("/")
def index():
    provider = Provider(Config(size=get_default_resolution()))
    return render_template("d-vader.html", model=provider.generate_model())


if __name__ == "__main__":
    app.run(debug=True)
