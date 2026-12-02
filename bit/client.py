import socket

s = socket.socket()
s.connect(('localhost', 1234))

data = input("Enter binary data: ")

# Bit Stuffing
result = ""
count = 0

for bit in data:
    result += bit
    if bit == '1':
        count += 1
        if count == 5:
            result += '0'
            count = 0
    else:
        count = 0

print("Stuffed data:", result)

s.send(result.encode())
s.close()
