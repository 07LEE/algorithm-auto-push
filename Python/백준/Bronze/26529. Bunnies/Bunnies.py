n = int(input())
f = [1, 1, 2]
for _ in range(n):
    x = int(input())
    if (len(f)-1) >= x :
        print(f[x])
    else:
        for i in range(len(f), x+1):
            f.append(f[i-2] + f[i-1])
        print(f[x])