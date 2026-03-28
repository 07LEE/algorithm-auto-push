n = int(input())
m = []
for _ in range(n):
    RM = sum(list(map(int, input().split())))
    if RM >= 512:
        m.append(RM)
print(-1 if m == [] else min(m))