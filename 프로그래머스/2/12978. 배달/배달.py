from collections import deque

def solution(N, road, K):
    INF = float('inf')
    edges = [[None] * (N+1) for _ in range(N+1)]
    for a, b, c in road:
        if edges[a][b] == None or edges[a][b] > c:
            edges[a][b] = edges[b][a] = c
    
    q = deque([1])
    dist = [INF] * (N+1)
    dist[1] = 0
    while q:
        cur = q.popleft()
        for i, d in enumerate(edges[cur]):
            if d != None and dist[cur] + d < dist[i]:
                dist[i] = dist[cur] + d
                q.append(i)
    
    answer = 0
    for d in dist:
        if d <= K:
            answer += 1
        
    return answer