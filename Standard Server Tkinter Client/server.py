import socket
import threading

def handle_client(conn, addr):
    print("Connected by", addr)
    while True:
        try:
            data = conn.recv(1024).decode()
            if not data or data.lower() == "exit":
                print("Connection closed.")
                break
            print("Client:", data)
            conn.send(f"Server received: {data}".encode())
        except:
            break
    conn.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("127.0.0.1", 12345))
    server_socket.listen(1)
    print("Server running... waiting for client.")
    while True:
        conn, addr = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()
