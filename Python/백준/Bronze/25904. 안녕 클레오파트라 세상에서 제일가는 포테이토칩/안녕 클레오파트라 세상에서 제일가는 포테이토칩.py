import sys
input = sys.stdin.readline

n, x = map(int, input().split())
t = list(map(int, input().split()))
a = 0
while a == 0:
    for i in range(n):
        if t[i] < x:
            print(i+1)
            a = 1
            break
        else:
            x += 1
