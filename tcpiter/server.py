import socket

s = socket.socket()
s.bind(('localhost', 1234))
s.listen(1)

print("Server waiting...")
c, addr = s.accept()

while True:
    data = c.recv(1024).decode()
    if data == "exit":
        break
    print("Client:", data)
    c.send(data.encode())

c.close()
s.close()
