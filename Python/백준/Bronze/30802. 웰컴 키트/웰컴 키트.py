n = int(input())
s = list(map(int, input().split()))
t, p = map(int, input().split())

print(sum((i + t - 1) // t for i in s))
print(n // p, n % p)