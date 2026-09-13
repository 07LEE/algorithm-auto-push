def solution(n):
    answer = 0
    if n <= 2:
        return n
    
    p, c = 1, 2
    for _ in range (3, n+1):
        p, c = c, (p + c) % 1234567
    return c