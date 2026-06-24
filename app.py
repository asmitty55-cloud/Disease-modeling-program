from flask import Flask, jsonify, request, send_from_directory
import os
import json

app = Flask(__name__)

MODEL_DIR = os.path.join("data", "models")


def load_model(name):
    path = os.path.join(MODEL_DIR, f"{name}.json")

    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)

    return {"timeline": []}


# ---------------------------
# ROUTES
# ---------------------------

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/crop")
def crop():
    return send_from_directory(".", "crop.html")

@app.route("/model")
def model():
    return send_from_directory(".", "model.html")

@app.route("/api/model")
def api_model():

    model = request.args.get("model")

    return jsonify(load_model(model))


@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(".", path)


if __name__ == "__main__":
    app.run(debug=True)