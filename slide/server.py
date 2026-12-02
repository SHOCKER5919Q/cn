import socket, random

s = socket.socket()
s.bind(('localhost', 1234))
s.listen(1)
c, addr = s.accept()
print("Connected")

while True:
    f = c.recv(1024).decode()
    if f == "END":
        break
    if random.random() < 0.3:
        print("Frame", f, "lost")
        c.send(b"NAK")
    else:
        print("Frame", f, "received - ACK sent")
        c.send(b"ACK")

c.close()
s.close()
