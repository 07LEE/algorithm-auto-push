def sol(n, q):
    rev_base = []
    while n > 0:
        n, mod = divmod(n, q)
        rev_base.append(mod)

    return rev_base[::-1]


a, b = map(int, input().split())
m = int(input())
n = []
for i in input().split():
    n.append(a**(m-1) * int(i))
    m -= 1
n = sum(n)

print(*sol(n, b))