t = int(input())
for _ in range(t):
    n = int(input())
    print(f"{'++++ ' * (n // 5)}{'|' * (n % 5)}")