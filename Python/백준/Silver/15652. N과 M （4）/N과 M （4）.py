n, m = map(int, input().split(" "))
l = []

def dfs(a):
    if len(l) == m:
        print(' '.join(map(str, l)))
        return
    for i in range(a, n + 1):
        l.append(i)
        dfs(i)
        l.pop()

dfs(1)