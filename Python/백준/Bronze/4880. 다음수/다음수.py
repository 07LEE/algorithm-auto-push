import sys
input = sys.stdin.readline

while True:
    a, b, c = map(int, input().split())
    if a == b == c == 0:
        break
    elif b-a == c-b:
        print(f'AP {c+b-a}')
    else:
        print(f'GP {c//b*c}')