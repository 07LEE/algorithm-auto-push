a, b, k = map(int, input().split())
print((k-a)//b +1 if (k-a)%b == 0 and (k-a)//b >= 0 else 'X')