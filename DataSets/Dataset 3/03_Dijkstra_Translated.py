import sys

def shortest_path(graph, source):
    V = len(graph)
    dist = [sys.maxsize] * V
    visited = [False] * V
    dist[source] = 0
    
    for _ in range(V - 1):
        u = min_distance(dist, visited)
        visited[u] = True
        
        for v in range(V):
            if not visited[v] and graph[u][v] != 0 and dist[u] != sys.maxsize and dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]
                
def min_distance(dist, visited):
    min_val = sys.maxsize
    min_index = -1
    for v in range(len(dist)):
        if not visited[v] and dist[v] <= min_val:
            min_val = dist[v]
            min_index = v
    return min_index