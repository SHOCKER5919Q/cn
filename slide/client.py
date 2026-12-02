import socket

s = socket.socket()
s.connect(('localhost', 1234))

n = int(input("Enter number of frames: "))
w = int(input("Enter window size: "))

i = 1
while i <= n:
    end = min(i + w - 1, n)
    print("\nWindow:", i, "to", end)
    for f in range(i, end + 1):
        print("Sending frame", f)
        s.send(str(f).encode())
        while s.recv(1024).decode() == "NAK":
            print("  Lost - retransmitting frame", f)
            s.send(str(f).encode())
        print("  ACK received for frame", f)
    i = end + 1

s.send(b"END")
s.close()
