import socket
import threading

def handle(c):
    while True:
        data = c.recv(1024).decode()
        if not data or data == "exit":
            break
        print("Client:", data)
        c.send(data.encode())
    c.close()

s = socket.socket()
s.bind(('localhost', 1234))
s.listen(5)

print("Concurrent server started...")

while True:
    c, addr = s.accept()
    print("Connected:", addr)
    threading.Thread(target=handle, args=(c,)).start()
