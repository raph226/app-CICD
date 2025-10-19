from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def index():
    message = os.environ.get("MESSAGE", "v1")
    return jsonify(status="ok", message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8888)
