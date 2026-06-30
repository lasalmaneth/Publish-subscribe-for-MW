import socket
import threading
import sys
from datetime import datetime

clients = {}
clients_lock = threading.Lock()

def current_time():
    return datetime.now().strftime("%H:%M:%S")

def log(msg):
    print(f"[{current_time()}] SERVER | {msg}")

def send_to_subscribers(msg, topic):
    with clients_lock:
        if topic:
            targets = [c for c, d in clients.items() if d["role"] == "SUBSCRIBER" and d["topic"] == topic]
        else:
            targets = [c for c, d in clients.items() if d["role"] == "SUBSCRIBER"]

    data = f"[TOPIC: {topic}] {msg}".encode() if topic else f"[MSG] {msg}".encode()

    for c in targets:
        try:
            c.sendall(data)
        except:
            pass

def handle_client(conn, addr):
    log(f"New connection: {addr}")

    with clients_lock:
        clients[conn] = {"role": "UNKNOWN", "topic": None, "addr": addr}

    try:
        first_msg = conn.recv(1024).decode(errors="replace").strip()
        parts = first_msg.split()

        role = parts[0].upper() if parts else "UNKNOWN"
        topic = parts[1].upper() if len(parts) > 1 else None

        with clients_lock:
            clients[conn]["role"] = role
            clients[conn]["topic"] = topic

        log(f"{addr} joined as {role} | topic: {topic}")

        while True:
            data = conn.recv(4096)
            if not data:
                break

            msg = data.decode(errors="replace").strip()
            log(f"Message Received from {addr} [{role}][{topic}]: {msg}")

            if msg.lower() == "terminate":
                log(f"{addr} disconnected.")
                break

            if role == "PUBLISHER":
                send_to_subscribers(msg, topic)

    except (ConnectionResetError, BrokenPipeError):
        log(f"Lost connection: {addr}")
    except Exception as e:
        log(f"Error ({addr}): {e}")
    finally:
        with clients_lock:
            clients.pop(conn, None)
        conn.close()
        log(f"Closed: {addr}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python my_server_app.py <PORT>")
        sys.exit(1)

    port = int(sys.argv[1])
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", port))
    server.listen()

    log(f"Started on port {port}")

    try:
        while True:
            conn, addr = server.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()
    except KeyboardInterrupt:
        log("Shutting down.")
    finally:
        server.close()

if __name__ == "__main__":
    main()
