import socket

s = socket.socket()
s.bind(('localhost', 1234))
s.listen(1)

print("Server waiting...")
c, addr = s.accept()

data = c.recv(1024).decode()
print("Stuffed data:", data)

result = ""
count = 0
i = 0

while i < len(data):
    bit = data[i]
    result += bit

    if bit == '1':
        count += 1
    else:
        count = 0

    if count == 5:
        i += 1
        count = 0

    i += 1

print("De-stuffed data:", result)

c.close()
s.close()
