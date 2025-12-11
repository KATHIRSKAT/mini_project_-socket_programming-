import socket
import threading

clients = []

def handle_client(conn, addr):
    print(f"Connected: {addr}")
    while True:
        try:
            msg = conn.recv(1024).decode()
            if not msg:
                break
            broadcast(msg, conn)
        except:
            break

    conn.close()
    clients.remove(conn)
    print(f"Disconnected: {addr}")

def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message.encode())
            except:
                client.close()

def start_server(host="0.0.0.0", port=5000):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen()

    print(f"Server running on {host}:{port}")

    while True:
        conn, addr = server.accept()
        clients.append(conn)
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if _name_ == "_main_":
    start_server()