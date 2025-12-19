n = int(input())
a = 0
for i in range(1, n+1):
    a += 2 if '50' in str(i) else + 1
print(a if '50' not in str(n) else a-1)