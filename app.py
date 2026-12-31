from pathlib import Path

from flask import Flask, send_from_directory

app = Flask(__name__)
PROJECT_DIR = Path(__file__).resolve().parent
MODEL_FILES = {"model.json", "metadata.json", "weights.bin"}


@app.get("/")
def index():
    return send_from_directory(PROJECT_DIR, "index.html")


@app.get("/<filename>")
def model_asset(filename):
    if filename not in MODEL_FILES:
        return "", 404
    return send_from_directory(PROJECT_DIR, filename)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
