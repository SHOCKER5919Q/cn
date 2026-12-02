import socket

s = socket.socket()
s.connect(('localhost', 1234))

data = input("Enter data: ")

# Byte Stuffing
result = "#"

for ch in data:
    if ch == '~' or ch == '#':
        result += '~'
    result += ch

result += "#"

print("Stuffed data:", result)

s.send(result.encode())
s.close()
