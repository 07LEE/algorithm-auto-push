n, m = map(int, input().split())
n_list = list(map(int, input().split()))
m_list = list(map(int, input().split()))
num = 0
for i in m_list:
    if i not in n_list[:m]:
        num += 1
print(num)