import heapq
import sys
input = sys.stdin.readline

N = int(input())
h = []

for _ in range(N):
    x = int(input())
    if x != 0:
        heapq.heappush(h, -x)
    elif h == []:
        print(0)
    else:
        print(-heapq.heappop(h))