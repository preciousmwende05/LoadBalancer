from flask import Flask, jsonify
import os

app = Flask(__name__)

SERVER_ID = os.environ.get("SERVER_ID", "Unknown")

@app.route("/home")
def home():
    return jsonify({
        "message": f"Hello from Server: {SERVER_ID}",
        "status": "successful"
    }), 200

@app.route("/heartbeat")
def heartbeat():
    return "", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)