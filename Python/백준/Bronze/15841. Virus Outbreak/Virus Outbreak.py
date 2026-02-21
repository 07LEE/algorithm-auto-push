dp = [0] * (490 + 1)
for i in range(1, 490 + 1):
    
    if i < 3:
        dp[i] = 1
        continue

    dp[i] = dp[i - 2] + dp[i - 1]

while True:
    x = int(input())
    if x == -1:
        break
    print(f'Hour {x}: {dp[x]} cow(s) affected')