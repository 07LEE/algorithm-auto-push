n, d = map(int, input().split())
d1 = {"d": "q", "b": "p", "q": "d", "p": "b"}
d2 = {"d": "b", "b": "d", "q": "p", "p": "q"}

for _ in range(n):
    w = input()
    W = ""
    if d == 1:
        for i in range(len(w)):
            W += d1[w[i]]
    else:
        for i in range(len(w)):
            W += d2[w[i]]
    print(W)