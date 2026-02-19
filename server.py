import socket, threading

HOST = "0.0.0.0"
PORT = 5000
clients = []

def handle_client(conn):
    while True:
        try:
            data = conn.recv(4096)
            if not data:
                break
            for c in clients:
                if c != conn:
                    c.send(data)
        except:
            break
    clients.remove(conn)
    conn.close()

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen()
print("Server started")

while True:
    conn, addr = s.accept()
    clients.append(conn)
    threading.Thread(target=handle_client, args=(conn,), daemon=True).start()