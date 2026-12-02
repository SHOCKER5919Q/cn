import socket

s = socket.socket()
s.bind(('localhost', 1234))
s.listen(1)

print("Waiting...")
c, addr = s.accept()
d = c.recv(1024).decode()
g = "10001000000100001"

print("Received:", d)

e = input("Flip a bit? (enter position, or press Enter to skip): ")
if e:
    p = int(e)
    d = d[:p] + ('0' if d[p] == '1' else '1') + d[p+1:]
    print("Modified:", d)

t = d
for i in range(len(d)-16):
    if t[i] == '1':
        t = t[:i] + ''.join(str(int(x)^int(y)) for x,y in zip(t[i:i+17],g)) + t[i+17:]

print("No Error Detected" if '1' not in t[-16:] else "Error Detected")

c.close()
s.close()
