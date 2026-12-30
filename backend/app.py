
from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
from password_analyser import analyse_password

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR.parent / "frontend"

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@app.route("/analyse", methods=["POST"])
def analyse():

    data = request.get_json(silent=True) or {}
    password = data.get("password", "")

    if not isinstance(password, str) or not password:
        return jsonify({
            "error": "Please enter a valid password"
        }), 400

    score, strength, suggestions, entropy = analyse_password(password)

    return jsonify({
        "score": score,
        "strength": strength,
        "suggestions": suggestions,
        "entropy": round(entropy, 2),
        "length": len(password)
    })


if __name__ == "__main__":
    app.run(debug=False)

