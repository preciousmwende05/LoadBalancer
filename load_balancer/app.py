from flask import Flask, jsonify
from consistent_hash import ConsistentHash
import requests

app = Flask(__name__)

# Create hash ring
ring = ConsistentHash()

# Add available servers
ring.add_server("server1")
ring.add_server("server2")
ring.add_server("server3")

SERVER_URLS = {
    "server1": "http://localhost:5001",
    "server2": "http://localhost:5002",
    "server3": "http://localhost:5003"
}

@app.route("/home")
def home():

    request_id = "Request1"

    server = ring.get_server(request_id)

    response = requests.get(f"{SERVER_URLS[server]}/home")

    return jsonify(response.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)