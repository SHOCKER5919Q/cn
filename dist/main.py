n = int(input("Enter number of routers: "))

print("Enter cost matrix (999 for no connection):")
d = [list(map(int, input().split())) for _ in range(n)]

for i in range(n):
    d[i][i] = 0

while True:
    old = [row[:] for row in d]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                d[i][j] = min(d[i][j], old[i][k] + old[k][j])

    if d == old:
        break

for i in range(n):
    print("\nRouting table for Router", i)
    print("Destination\tCost")
    for j in range(n):
        print(j, "\t\t", d[i][j])
