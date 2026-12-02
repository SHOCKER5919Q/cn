import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('localhost', 1234))

print("UDP Server waiting...")

while True:
    data, addr = s.recvfrom(1024)

    if data.decode() == "exit":
        break

    print("Client:", data.decode())
    s.sendto(data, addr)

s.close()
