T = [4, 11, 23, 40, 60, 77, 89, 96]

n, k = map(int, input().split())
g = list(map(int, input().split()))
r = [sum((x * 100 // n) > t for t in T) + 1 for x in g]
print(*(r))