t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    print(sum([x//k for x in list(map(int, input().split()))]))