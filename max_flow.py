"""Maximum Flow — Edmonds-Karp (BFS-based Ford-Fulkerson)."""
from collections import deque

def bfs(capacity, source, sink, parent, n):
    visited = [False] * n
    visited[source] = True
    q = deque([source])
    while q:
        u = q.popleft()
        for v in range(n):
            if not visited[v] and capacity[u][v] > 0:
                visited[v] = True
                parent[v] = u
                if v == sink: return True
                q.append(v)
    return False

def max_flow(capacity, source, sink):
    n = len(capacity)
    cap = [row[:] for row in capacity]
    flow = 0
    parent = [-1] * n
    while bfs(cap, source, sink, parent, n):
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, cap[u][v])
            v = u
        v = sink
        while v != source:
            u = parent[v]
            cap[u][v] -= path_flow
            cap[v][u] += path_flow
            v = u
        flow += path_flow
        parent = [-1] * n
    return flow

if __name__ == "__main__":
    cap = [[0,16,13,0,0,0],[0,0,10,12,0,0],[0,4,0,0,14,0],[0,0,9,0,0,20],[0,0,0,7,0,4],[0,0,0,0,0,0]]
    f = max_flow(cap, 0, 5)
    print(f"Max flow: {f}")
    assert f == 23
    print("All tests passed!")
