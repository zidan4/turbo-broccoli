import socket
import threading
import os, requests

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind(('localhost', 12345))
sock.listen(1)

while True:
    conn, addr = sock.accept()
    print(f"Connection from {addr}")

    def handle_client(conn):
        while True:
            data = conn.recv(1024)
            
            if not data:
                break
            print(f"Received: {data.decode()}")
            conn.sendall(data)  # Echo back the received data
        conn.close()

    client_thread = threading.Thread(target=handle_client, args=(conn,))
    client_thread.start()


    