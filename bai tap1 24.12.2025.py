#BAITAP1:
n = list(map(int,input().split()))
p = sorted(n)
M = int(input())
a = []
for i in range(0,len(p)):
    if i ==0:
        continue
    elif i % M ==0:
        a.append(p[i])
print(a)
print(sum(a))


