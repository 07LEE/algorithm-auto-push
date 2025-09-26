n = int(input())
a = list(map(int, input().split()))
odd = []
even = []

for i in a:
    odd.append(i) if i%2 == 1 else even.append(i)

if len(odd) - len(even) != 1 and len(odd) - len(even) != 0:
    print("0")
else:
    print('1')