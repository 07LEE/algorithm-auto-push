import sys
input = sys.stdin.readline

q = int(input())
for _ in range(q):
    a = bin(int(input()))[2:]
    print(0 if "1" in str(a)[1:] else 1)