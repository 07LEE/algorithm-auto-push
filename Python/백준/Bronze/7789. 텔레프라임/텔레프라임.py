def is_prime(n):
    for num in range(2, int(n**1/2) + 1):
        if n % num == 0:
            return False
    return True

a, b = map(int, input().split())
print('Yes' if is_prime(a) is True and is_prime(b*1000000+a) else 'No')