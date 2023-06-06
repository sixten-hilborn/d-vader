# Dagens Väder

App to display weather data and other interesting information on an E-paper display.

## Setup

(Optionally) create and enter a virtual environment:

```bash
python -m venv .env
source .env/Scripts/activate  # Windows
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

Installing additional test dependencies is a prerequisite to run tests:

```bash
pip install -r test/requirements.txt
```

Run unit tests with:

```bash
python -m unittest
```
