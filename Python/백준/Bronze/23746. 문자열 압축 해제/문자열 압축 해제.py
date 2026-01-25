n = int(input())
dic = {}
ans = ''
for _ in range(n):
    val, key = input().split()
    dic[key] = val
N = input()
s, e = map(int, input().split())
for i in range(len(N)):
    ans += dic[N[i]]
print(ans[s-1:e])