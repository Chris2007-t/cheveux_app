import json
import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

SIGNATURES_FILE = "signatures.json"


def load_signatures():
    if os.path.exists(SIGNATURES_FILE):
        with open(SIGNATURES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("count", 0)
    return 0


def save_signatures(count):
    with open(SIGNATURES_FILE, "w", encoding="utf-8") as f:
        json.dump({"count": count}, f)


@app.route("/")
def index():
    count = load_signatures()
    return render_template("index.html", count=count)


@app.route("/sign", methods=["POST"])
def sign():
    data = request.get_json()
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()

    if not name or not email:
        return jsonify({"error": "Nom et email requis"}), 400

    count = load_signatures() + 1
    save_signatures(count)

    return jsonify({"count": count, "message": "Merci pour votre signature !"})


if __name__ == "__main__":
    app.run(debug=True)
