import socket

s = socket.socket()
s.connect(('localhost', 1234))

d = input("Enter binary data: ")
g = "10001000000100001"
t = d + '0' * 16

for i in range(len(d)):
    if t[i] == '1':
        t = t[:i] + ''.join(str(int(x)^int(y)) for x,y in zip(t[i:i+17],g)) + t[i+17:]

crc = t[-16:]
msg = d + crc

print("CRC:", crc)
print("Sent:", msg)

s.send(msg.encode())
s.close()
