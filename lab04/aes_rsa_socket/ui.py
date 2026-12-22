import queue
import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad


def main():
    sock = socket.create_connection(("127.0.0.1", 12345))
    client_key = RSA.generate(2048)
    sock.recv(2048)
    sock.send(client_key.publickey().export_key(format="PEM"))
    key = PKCS1_OAEP.new(client_key).decrypt(sock.recv(2048))

    root = tk.Tk()
    root.title("AES + RSA Chat")
    log = scrolledtext.ScrolledText(root, width=60, height=20)
    log.pack(padx=10, pady=10, fill="both", expand=True)
    entry = tk.Entry(root, width=50)
    entry.pack(side="left", padx=10, pady=(0, 10), fill="x", expand=True)
    inbox = queue.Queue()

    def receive():
        try:
            while data := sock.recv(1024):
                cipher = AES.new(key, AES.MODE_CBC, data[:16])
                inbox.put("Received: " + unpad(cipher.decrypt(data[16:]), 16).decode())
        except (OSError, ValueError):
            pass
        inbox.put("Disconnected")

    def transmit(message):
        cipher = AES.new(key, AES.MODE_CBC)
        sock.send(cipher.iv + cipher.encrypt(pad(message.encode(), 16)))

    def close():
        try:
            transmit("exit")
        except OSError:
            pass
        sock.close()
        root.destroy()

    def send(event=None):
        message = entry.get()
        if message == "exit":
            close()
        elif message:
            transmit(message)
            log.insert("end", "You: " + message + "\n")
            entry.delete(0, "end")

    def poll():
        while not inbox.empty():
            log.insert("end", inbox.get() + "\n")
            log.see("end")
        root.after(100, poll)

    tk.Button(root, text="Send", command=send).pack(side="left", padx=(0, 10), pady=(0, 10))
    entry.bind("<Return>", send)
    root.protocol("WM_DELETE_WINDOW", close)
    threading.Thread(target=receive, daemon=True).start()
    poll()
    root.mainloop()


if __name__ == "__main__":
    main()
