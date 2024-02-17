# Dagens Väder

App to display weather data and other interesting information on an E-paper display.

## Setup

(Optionally) create and enter a virtual environment:

```bash
python -m venv .env
source .env/Scripts/activate  # Windows
source .env/bin/activate  # Linux
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Finally start the app with:

```bash
python -m dvader
```

## Development

There is a web server (based on flask) that is very handy when working with the UI.
Start it with following command and connect to it from the browser:

```bash
python -m dvader.webserver
```

Run unit tests with:

```bash
python -m unittest
```

## Raspberry Pi config

Use [this script](https://gist.github.com/alhafoudh/b27870eb92542d3da6453b1a64652089) to install a font that supports emojis (based on [this answer](https://raspberrypi.stackexchange.com/a/104182)).
