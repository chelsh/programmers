import heapq

def solution(n, s, a, b, fares):
    edges = [[] for _ in range(n+1)]
    for v, u, f in fares:
        edges[v].append((u,f))
        edges[u].append((v,f))
    
    def dijkstra(graph, start, num):
        INF = float('inf')
        dist = [INF] * (num+1)
        dist[start] = 0
        pq = [(start, 0)]

        while pq:
            v, d = heapq.heappop(pq)
            if d > dist[v]:
                continue
            for u, w in graph[v]:
                nd = d + w
                if nd < dist[u]:
                    dist[u] = nd
                    heapq.heappush(pq, (u,nd))
        return dist

    ds, da, db = dijkstra(edges, s, n), dijkstra(edges, a, n), dijkstra(edges, b, n)
    return min([ds[i]+da[i]+db[i] for i in range(1, n+1)])