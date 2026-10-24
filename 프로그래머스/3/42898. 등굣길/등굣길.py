def solution(m, n, puddles):
    DIRS = ((1,0),(0,1))
    graph = [[0] * m for _ in range(n)]
    for i in range(len(puddles)):
        c, r = puddles[i]
        puddles[i] = (r-1, c-1)

    for i in range(m):
        if (0,i) in puddles:
            break
        graph[0][i] = 1
    for i in range(n):
        if (i,0) in puddles:
            break
        graph[i][0] = 1

    for r in range(1, n):
        for c in range(1, m):
            if (r,c) in puddles:
                continue
            graph[r][c] = (graph[r-1][c] + graph[r][c-1]) % 1000000007
            
    return graph[n-1][m-1] % 1000000007