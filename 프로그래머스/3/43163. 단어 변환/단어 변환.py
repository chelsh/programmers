def solution(begin, target, words):
	if target not in words:
		return 0
	words.append(begin)
	l = len(words)
	INF = float('inf')

	edges = [[] for _ in range(l)]
	for i in range(l):
		for j in range(l):
			diff = 0
			for k in range(len(begin)):
				if words[i][k] != words[j][k]:
					diff += 1
			if diff == 1:
				edges[i].append(j)

	s, t = l-1, words.index(target)

	def dfs(cur, visited, count):
		if cur == t:
			return count
		best = INF
		for e in edges[cur]:
			if not visited[e]:
				visited[e] = True
				best = min(best, dfs(e, visited, count + 1))
				visited[e] = False
		return best

	visit = [False for _ in range(l)]
	visit[s] = True
	answer = dfs(s, visit, 0)
	return 0 if answer == INF else answer

print(solution("hit",	"cog",	["hot", "dot", "dog", "lot", "log", "cog"]))