n = int(input())
h = [int(input())]
for _ in range(n-1):
    m = int(input())
    if h[-1] > m:
        h.append(m)
    else:
        while h and h[-1] <= m:
            h.pop()
        h.append(m)

print(len(h))