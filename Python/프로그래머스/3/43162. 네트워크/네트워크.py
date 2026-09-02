def solution(n, computers):
    cnt = 0
    visited = [False] * n
    for i in range(n):
        if not visited[i]:
            dfs(computers, visited, i)
            cnt += 1
    return cnt

def dfs(computers, visited, comp):
    visited[comp] = True
    for i in range(len(computers)):
        if computers[comp][i] == 1 and not visited[i]:
            dfs(computers, visited, i)