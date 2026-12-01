# Esports Point Calculator

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)](Dockerfile)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A containerized Flask web application that calculates tournament match points from team eliminations and final match placement.

## Scoring Rules

Implemented in `calculate_points(kills, placement)` inside `app.py`:

| Placement | Placement Points |
| :--- | :--- |
| 1st | 10 |
| 2nd | 6 |
| 3rd | 5 |
| 4th | 4 |
| 5th | 3 |
| 6th and below | 0 |

Each elimination adds `1` point (`total = kills + placement_points`).

## Project Structure

```text
.
├── app.py                 # Flask server, input validation, and point calculation logic
├── templates/
│   └── index.html         # Form UI and match score output
├── requirements.txt       # Python dependency (Flask)
├── Dockerfile             # python:3.11-slim container definition
├── .gitignore
└── LICENSE
```

## Running with Docker

```bash
git clone https://github.com/aVan1ty/esports-point-calculator.git
cd esports-point-calculator
docker build -t esports-point-calculator .
docker run -p 5000:5000 esports-point-calculator
```

Open `http://localhost:5000` in a browser.

## Running Locally Without Docker

```bash
pip install -r requirements.txt
python app.py
```

`app.py` binds to `0.0.0.0:5000` by default (configurable via `PORT` and `FLASK_DEBUG=true`).

## License

Licensed under the [MIT License](LICENSE).
