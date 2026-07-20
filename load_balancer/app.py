import uuid
import threading
import time

from flask import Flask, jsonify, request
from consistent_hash import ConsistentHash
import requests
import threading
import time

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

def heartbeat_monitor():

    while True:

        servers = ring.get_servers()

        for server in servers:

            try:

                response = requests.get(
                    f"{SERVER_URLS[server]}/heartbeat",
                    timeout=2
                )

                if response.status_code != 200:

                    raise Exception()

            except:

                print(f"[FAILURE] {server} is DOWN. Removing from hash ring...")

                if server in SERVER_URLS:
                 ring.remove_server(server)
                 SERVER_URLS.pop(server)
                 print(f"{server} removed successfully")
                
            print(f"[OK] {server} is alive")

        time.sleep(5)

@app.route("/home")
def home():

    request_id = str(uuid.uuid4())
    server = ring.get_server(request_id)
    
    print(f"Request ID: {request_id}")
    print(f"Forwarding to: {server}")
    
    if server is None:
     return jsonify({
        "message": "No available servers",
        "status": "failed"
    }), 503

    response = requests.get(f"{SERVER_URLS[server]}/home")

    return jsonify(response.json())

@app.route("/rep")
def replicas():

    servers = ring.get_servers()

    return jsonify({
        "message": {
            "N": len(servers),
            "replicas": servers
        },
        "status": "successful"
    })
    
@app.route("/add", methods=["POST"])
def add_server():

    data = request.get_json()

    server_name = data["server_name"]
    server_url = data["server_url"]

    ring.add_server(server_name)

    SERVER_URLS[server_name] = server_url

    return jsonify({
        "message": f"{server_name} added successfully",
        "status": "successful"
    }), 201
    

@app.route("/rm", methods=["POST"])
def remove_server():

    data = request.get_json()

    server_name = data["server_name"]

    ring.remove_server(server_name)

    SERVER_URLS.pop(server_name, None)

    return jsonify({
        "message": f"{server_name} removed successfully",
        "status": "successful"
    }), 200
    
monitor = threading.Thread(target=heartbeat_monitor)

monitor.daemon = True

monitor.start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)