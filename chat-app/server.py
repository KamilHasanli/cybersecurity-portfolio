import socket
import threading

clients = []

def send_message():
    while True:
        try:
            message = input()
            if not message:
                continue
            for client in clients:
                client.send(f"[SERVER]: {message}".encode())
        except:
            break

def handle_client(conn, addr):
    print(f"{addr} connected")
    while True:
        try:
            message = conn.recv(1024).decode()
            if not message:
                break
            print(f"{addr}: {message}")
            for client in clients:
                if client != conn:
                    client.send(f"{addr}: {message}".encode())
        except:
            break

    clients.remove(conn)
    conn.close()
    print(f"{addr} disconnected")

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    host = '0.0.0.0'
    port = 5000

    s.bind((host, port))
    s.listen(5)
    print(f"Server listening on port {port}...")

    send_thread = threading.Thread(target=send_message)
    send_thread.daemon = True
    send_thread.start()

    while True:
        conn, addr = s.accept()
        clients.append(conn)
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    main()