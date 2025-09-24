import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

class ChatServer:
    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Multi-Client Chat Server")

        # Chat display area
        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', width=60, height=20)
        self.chat_area.pack(padx=10, pady=10)

        # Entry + Send button
        self.entry = tk.Entry(root, width=45)
        self.entry.pack(side=tk.LEFT, padx=10, pady=10)
        self.entry.bind("<Return>", self.send_message)

        self.send_button = tk.Button(root, text="Send", command=self.send_message)
        self.send_button.pack(side=tk.LEFT, pady=10)

        # Server socket setup
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind(("127.0.0.1", 12345))
        self.server_socket.listen(5)

        self.clients = []  # list of (conn, addr)

        threading.Thread(target=self.accept_clients, daemon=True).start()

    def accept_clients(self):
        self.display_message("Server started. Waiting for clients...")
        while True:
            conn, addr = self.server_socket.accept()
            self.clients.append(conn)
            self.display_message(f"Client connected: {addr}")
            threading.Thread(target=self.handle_client, args=(conn, addr), daemon=True).start()

    def handle_client(self, conn, addr):
        while True:
            try:
                data = conn.recv(1024).decode()
                if not data:
                    break
                self.display_message(f"Client {addr}: {data}")
                self.broadcast(f"Client {addr}: {data}", conn)
            except:
                break
        conn.close()
        self.clients.remove(conn)
        self.display_message(f"Client {addr} disconnected.")

    def broadcast(self, message, sender_conn=None):
        for client in self.clients:
            if client != sender_conn:  # don't echo to sender
                try:
                    client.send(message.encode())
                except:
                    pass

    def send_message(self, event=None):
        msg = self.entry.get()
        if msg:
            self.display_message(f"Server: {msg}")
            self.broadcast(f"Server: {msg}")
            self.entry.delete(0, tk.END)

    def display_message(self, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, message + "\n")
        self.chat_area.config(state='disabled')
        self.chat_area.yview(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatServer(root)
    root.mainloop()
