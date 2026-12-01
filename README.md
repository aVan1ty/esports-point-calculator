# Esports Match Point Calculator (Docker + Flask)

[![Python](https://img.shields.io/badge/Python-3.9-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)](Dockerfile)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A containerized Flask web application built while learning DevOps and Docker fundamentals. It takes a team name, elimination count, and match placement, then calculates total tournament match points.

## Scoring Rules

Implemented in `hitung_poin(kill, placement)` inside `app.py`:

| Placement | Placement Points |
| :--- | :--- |
| 1st | 10 |
| 2nd | 6 |
| 3rd | 5 |
| 4th | 4 |
| 5th | 3 |
| 6th and below | 0 |

Each kill adds `1` point (`total = kill + placement_points`).

## Project Structure

```text
.
├── app.py                 # Flask route handler and point calculation logic (port 5000)
├── templates/
│   └── index.html         # Form UI and match score display
├── requirements.txt       # Python dependency (Flask)
├── Dockerfile             # python:3.9-slim container definition
├── .gitignore
└── LICENSE
```

## Running with Docker

```bash
git clone https://github.com/aVan1ty/Belajar-DevOps.git
cd Belajar-DevOps
docker build -t esports-calculator .
docker run -p 5000:5000 esports-calculator
```

Open `http://localhost:5000` in a browser.

## Running Locally Without Docker

```bash
pip install -r requirements.txt
python app.py
```

`app.py` binds to `0.0.0.0:5000`.

## License

Licensed under the [MIT License](LICENSE).
