import socket
import threading
import sys
from datetime import datetime

def current_time():
    return datetime.now().strftime("%H:%M:%S")

def listen(sock):
    while True:
        try:
            data = sock.recv(4096)
            if not data:
                print(f"\n[{current_time()}] Disconnected from server.")
                break
            raw = data.decode(errors='replace').strip()

            if raw.startswith("[TOPIC:"):
                topic_end = raw.index("]")
                topic = raw[7:topic_end].strip()
                message = raw[topic_end+1:].strip()
                print(f"\n  Message Received [{topic}]: {message}")
            else:
                message = raw.replace("[MSG]", "").strip()
                print(f"\n  Message Received: {message}")

            print(">> ", end="", flush=True)
        except OSError:
            break

def main():
    if len(sys.argv) < 3:
        print("Usage: python my_client_app.py <SERVER_IP> <PORT> [PUBLISHER|SUBSCRIBER] [TOPIC]")
        sys.exit(1)

    ip    = sys.argv[1]
    port  = int(sys.argv[2])
    role  = sys.argv[3].upper() if len(sys.argv) > 3 else "CLIENT"
    topic = sys.argv[4].upper() if len(sys.argv) > 4 else None

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.connect((ip, port))
    except ConnectionRefusedError:
        print(f"Could not connect to {ip}:{port}")
        sys.exit(1)

    print(f"[{current_time()}] Connected to {ip}:{port}")
    print(f"[{current_time()}] Role: {role} | Topic: {topic if topic else 'none'}")
    print("-" * 45)

    handshake = f"{role} {topic}" if topic else role
    sock.sendall(handshake.encode())

    t = threading.Thread(target=listen, args=(sock,), daemon=True)
    t.start()

    try:
        while True:
            print(">> ", end="", flush=True)
            text = input()
            if not text:
                continue
            sock.sendall(text.encode())
            if text.strip().lower() == "terminate":
                print(f"[{current_time()}] Closing connection.")
                break
    except (KeyboardInterrupt, EOFError):
        try:
            sock.sendall(b"terminate")
        except:
            pass
    finally:
        sock.close()
        print(f"[{current_time()}] Disconnected.")

if __name__ == "__main__":
    main()
