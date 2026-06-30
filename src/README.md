# IS3208 Middleware Architectures - Assignment 01

## 📖 Project Overview
This project implements a lightweight **Publish/Subscribe (Pub/Sub) Middleware Architecture** using Python socket programming. It demonstrates asynchronous message passing between distributed clients through a central server. The system supports multiple concurrent client connections, role-based message routing (Publishers vs. Subscribers), and topic-based message filtering, ensuring that subscribers only receive data relevant to their specific interests (e.g., SPORTS, HEALTH).

## Run Instructions- LAS products


### Task 1 - Basic Client Server

Terminal 1:
    python my_server_app.py 5000

Terminal 2:
    python my_client_app.py 127.0.0.1 5000

Type any text in the client. Type "terminate" to exit.

---

### Task 2 - Publishers and Subscribers

Terminal 1:
    python my_server_app.py 5000

Terminal 2:
    python my_client_app.py 127.0.0.1 5000 PUBLISHER

Terminal 3:
    python my_client_app.py 127.0.0.1 5000 SUBSCRIBER

Terminal 4:
    python my_client_app.py 127.0.0.1 5000 SUBSCRIBER

---

### Task 3 - Topic Based Filtering

Terminal 1:
    python my_server_app.py 5000

Terminal 2:
    python my_client_app.py 127.0.0.1 5000 PUBLISHER HEALTH

Terminal 3:
    python my_client_app.py 127.0.0.1 5000 PUBLISHER SPORTS

Terminal 4:
    python my_client_app.py 127.0.0.1 5000 SUBSCRIBER HEALTH

Terminal 5:
    python my_client_app.py 127.0.0.1 5000 SUBSCRIBER SPORTS
