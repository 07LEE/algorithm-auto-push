n, m, s = map(int, input().split())
print(int(min((m+1) * (100-n) * s * 0.01, m*s)))