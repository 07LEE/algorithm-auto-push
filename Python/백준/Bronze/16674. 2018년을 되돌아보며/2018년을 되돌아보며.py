num_dic = {'2':0, '0':0, '1':0, '8':0}
n = str(input())
for i in range(len(n)):
    if n[i] in num_dic:
        num_dic[n[i]] += 1
    else:
       num_dic = False
       break

if num_dic == False:
    print(0)
elif 0 in set(num_dic.values()):
    print(1)
elif len(set(num_dic.values())) == 1:
    print(8)
else:
    print(2)