import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

class ChatServer:
    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Chat Server")

        # Chat display
        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', width=50, height=20)
        self.chat_area.pack(padx=10, pady=10)

        # Entry
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(side=tk.LEFT, padx=10, pady=10)
        self.entry.bind("<Return>", self.send_message)

        # Send button
        self.send_button = tk.Button(root, text="Send", command=self.send_message)
        self.send_button.pack(side=tk.LEFT, pady=10)

        # Start server socket
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind(("127.0.0.1", 12345))
        self.server_socket.listen(1)

        self.conn = None

        threading.Thread(target=self.accept_client, daemon=True).start()

    def accept_client(self):
        self.display_message("Server started. Waiting for client...")
        self.conn, addr = self.server_socket.accept()
        self.display_message(f"Client connected: {addr}")
        threading.Thread(target=self.receive_messages, daemon=True).start()

    def send_message(self, event=None):
        msg = self.entry.get()
        if msg and self.conn:
            self.conn.send(msg.encode())
            self.display_message(f"You: {msg}")
            self.entry.delete(0, tk.END)
            if msg.lower() == "exit":
                self.conn.close()
                self.root.destroy()

    def receive_messages(self):
        while True:
            try:
                data = self.conn.recv(1024).decode()
                if not data:
                    break
                self.display_message(f"Client: {data}")
            except:
                break

    def display_message(self, message):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, message + "\n")
        self.chat_area.config(state='disabled')
        self.chat_area.yview(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatServer(root)
    root.mainloop()
