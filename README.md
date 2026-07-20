# Distributed Load Balancer using Consistent Hashing

## Project Overview

This project implements a distributed load balancer using the Consistent Hashing algorithm. The system distributes incoming client requests across multiple backend servers while ensuring efficient request routing, fault tolerance, and scalability.

Unlike traditional hashing techniques that require remapping almost all requests whenever a server is added or removed, Consistent Hashing minimizes data movement by only redistributing requests that belong to the affected server. Virtual nodes are used to achieve a more balanced distribution of requests across the available servers.

The project is developed using Python, Flask, Docker, and Docker Compose as part of a Distributed Systems implementation.

---

# Project Objectives

The project aims to:

- Implement a Consistent Hashing algorithm for request routing.
- Distribute requests evenly across multiple backend servers.
- Support dynamic addition and removal of server replicas.
- Detect failed servers automatically through heartbeat monitoring.
- Maintain high availability by redirecting requests to healthy servers.
- Containerize backend servers using Docker.
- Simplify deployment using Docker Compose.

---

# Features

- Consistent Hashing Load Balancer
- Virtual Nodes for improved load distribution
- Dynamic Request Routing
- Multiple Backend Server Replicas
- Automatic Health Monitoring (Heartbeat)
- Automatic Failure Detection
- Dynamic Replica Addition
- Dynamic Replica Removal
- Docker Containerization
- Docker Compose Deployment
- REST API Endpoints

---

# How the Load Balancer Works
1. A client sends a request to the load balancer.
2. A unique request ID is generated using UUID.
3. The request ID is hashed using the MD5 hashing algorithm.
4. The hash value is mapped onto the Consistent Hash Ring.
5. The nearest server clockwise on the ring is selected.
6. The request is forwarded to that server.
7. The server processes the request and returns the response.

# Project Structure

```
LoadBalancer/
│
├── docker-compose.yml
│
├── server/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── load_balancer/
│   ├── app.py
│   ├── consistent_hash.py
│   └── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

# Technologies Used

- Python 3.12
- Flask
- Docker
- Docker Compose
- Requests Library
- Hashlib
- UUID
- Threading

---

# System Architecture

```
                Client
                   │
                   ▼
         Load Balancer (Flask)
                   │
      Consistent Hash Ring
                   │
     ┌────────┬────────┬────────┐
     ▼        ▼        ▼
 Server1   Server2   Server3
```
The load balancer receives client requests, computes a hash using the request ID, determines the responsible server from the hash ring, and forwards the request to that backend server.
---



---


---

# Acknowledgements

This project was developed as part of a Distributed Systems coursework to demonstrate the implementation of Consistent Hashing, distributed request routing, fault tolerance, Docker containerization, and scalable backend service management.
