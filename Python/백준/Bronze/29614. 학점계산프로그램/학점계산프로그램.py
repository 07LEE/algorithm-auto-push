S = {'A':4, 'B':3, 'C':2, 'D':1, 'F':0, '+':0.5}
s = input()
ans = 0
pl = 0
for i in range(len(s)):
    ans += S[s[i]]
    if s[i] == '+':
        pl += 1
print(ans/(len(s)-pl))