from collections import deque

def solution(n, computers):
    visited = [False] * n
    answer = 0
    
    for start in range(n):
        if visited[start]:
            continue
        answer += 1
        queue = deque([start])
        while queue:
            cur = queue.popleft()
            visited[cur] = True
            for nxt in range(n):
                if not visited[nxt] and computers[cur][nxt]:
                    queue.append(nxt)
        
    return answer