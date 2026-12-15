n, m = map(int, input().split())
import heapq
from collections import defaultdict
graph = defaultdict(list)
for _ in range(m):
    u, v, weight = map(int, input().split())
    graph[u].append((v, weight))
    graph[v].append((u, weight))
path = [float("inf")] * (n + 1)
path[1] = 0
dir = [(1, 0)]
while dir:
    cur, d = heapq.heappop(dir)
    if d > path[cur]:
        continue
    for v, w in graph[cur]:
        new_d = d + w
        if path[v] > new_d:
            path[v] = new_d
            heapq.heappush(dir, (v, new_d))
for i in range(2, n + 1):
    if path[i] == float("inf"):
        print(-1)
    else:
        print(path[i])