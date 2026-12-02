import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
addr = ('localhost', 1234)

while True:
    msg = input("Enter message: ")
    s.sendto(msg.encode(), addr)

    if msg == "exit":
        break

    data, server = s.recvfrom(1024)
    print("Server:", data.decode())

s.close()
