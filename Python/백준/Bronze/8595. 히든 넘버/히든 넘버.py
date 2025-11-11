n = int(input())
w = str(input())
ans = 0
temp = ''
for char in w:
    if char.isdigit():
        temp += char
    else:
        if temp != '':
            ans += int(temp)
            temp = ''
if temp != '':
    ans += int(temp)
print(ans)