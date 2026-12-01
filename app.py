import os
from flask import Flask, render_template, request

app = Flask(__name__)

PLACEMENT_POINTS = {
    1: 10,
    2: 6,
    3: 5,
    4: 4,
    5: 3,
}


def calculate_points(kills: int, placement: int) -> int:
    """Calculate total match points from eliminations and placement rank."""
    return kills + PLACEMENT_POINTS.get(placement, 0)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        team_name = request.form.get("team_name", "").strip()
        try:
            kills = int(request.form.get("kills", ""))
            placement = int(request.form.get("placement", ""))
        except ValueError:
            error = "Kills and placement must be valid integers."
        else:
            if not team_name:
                error = "Team name is required."
            elif kills < 0 or placement < 1:
                error = "Kills must be 0 or higher and placement must be at least 1."
            else:
                total = calculate_points(kills, placement)
                result = f"{team_name} scored {total} points in this match."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
