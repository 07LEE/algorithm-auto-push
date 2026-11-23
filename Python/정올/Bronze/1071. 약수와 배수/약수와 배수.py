k = int(input())
n = list(map(int, input().split()))
m = int(input())

a, b = 0, 0

for i in n:
    if m % i == 0:
        a += i
    if i % m == 0:
        b += i

print(a)
print(b)
