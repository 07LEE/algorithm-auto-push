a, b = map(int, input().split())
ans = 0

s = [512, 256, 128, 64, 32, 16, 8, 4, 2, 1]
S = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

for i in range(len(s)):
    if a >= s[i]:
        a -= s[i]
        S[i] += 1
    if a == 0:
        break

for i in range(len(s)):
    if b >= s[i]:
        b -= s[i]
        S[i] += 1
    if b == 0:
        break

for i in range(len(S)):
    if S[i] == 1:
        ans += s[i]

print(ans)