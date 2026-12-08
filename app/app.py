from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return "Flask Application Running Successfully in Docker!\n", 200


@app.get("/health")
def health():
    return jsonify(status="healthy"), 200


if __name__ == "__main__":
    # Bind to all interfaces so Docker port publishing can reach Flask.
    app.run(host="0.0.0.0", port=5000)
