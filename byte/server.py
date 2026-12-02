import socket

s = socket.socket()
s.bind(('localhost', 1234))
s.listen(1)

print("Server waiting...")
c, addr = s.accept()

data = c.recv(1024).decode()
print("Stuffed data:", data)

# Byte De-stuffing
result = ""
i = 1

while i < len(data) - 1:
    if data[i] == '~':
        i += 1
    result += data[i]
    i += 1

print("De-stuffed data:", result)

c.close()
s.close()
