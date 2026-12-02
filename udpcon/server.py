import socket
import threading

def handle(data, addr):
    print("Client:", data.decode())
    s.sendto(data, addr)

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('localhost', 1234))

print("Concurrent UDP Server started...")

while True:
    data, addr = s.recvfrom(1024)
    threading.Thread(target=handle, args=(data, addr)).start()
