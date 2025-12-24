from collections import Counter
N = int(input())
n = list(map(int,input().split()))
a = Counter(n)
b =[]
for i, cnt in a.items():
    if cnt == max(a.values()):
        b.append(i)
print(max(b))
