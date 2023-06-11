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
