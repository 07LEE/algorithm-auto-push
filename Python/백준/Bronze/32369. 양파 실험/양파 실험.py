n, a, b = map(int, input().split())
A, B = 1, 1

for _ in range(n):
    A += a
    B += b
    if A == B:
        B -= 1
    if B > A:
        A, B = B, A
print(A, B)