import heapq

n = int(input("Enter number of vertices: "))
g = [[] for _ in range(n)]

m = int(input("Enter number of edges: "))
for _ in range(m):
    u, v, w = map(int, input("Enter u v weight: ").split())
    g[u].append((v, w))
    g[v].append((u, w))

src = int(input("Enter source vertex: "))

d = [float('inf')] * n
d[src] = 0
q = [(0, src)]

while q:
    dist, u = heapq.heappop(q)

    if dist > d[u]:
        continue

    for v, w in g[u]:
        if d[v] > dist + w:
            d[v] = dist + w
            heapq.heappush(q, (d[v], v))

print("Shortest distances:")
for i in range(n):
    print(src, "to", i, "=", d[i] if d[i] != float('inf') else "Unreachable")
