import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
addr = ('localhost', 1234)

while True:
    msg = input("Enter message: ")

    if msg == "exit":
        break

    s.sendto(msg.encode(), addr)
    data, server = s.recvfrom(1024)

    print("Server:", data.decode())

s.close()
