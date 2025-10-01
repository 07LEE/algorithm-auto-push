s = int(input())
m = list(map(int, input().split()))
print('high speed rail') if s <= sum(m) or s <= 240 else print('flight')