from flask import Flask, render_template
from .config import get_template_web_dir, get_static_web_dir

app = Flask(
    __name__, template_folder=get_template_web_dir(), static_folder=get_static_web_dir()
)


@app.route("/")
def index():
    return render_template("d-vader.html", weather="Weather: Raining :(")


if __name__ == "__main__":
    app.run(debug=True)
