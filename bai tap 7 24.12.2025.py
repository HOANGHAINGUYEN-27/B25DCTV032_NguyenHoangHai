import math
N = int(input())
b = []
while N > 0:
    n = list(map(int, input().split()))
    N-=1
    a = math.gcd(n[0],n[1])
    b.append(a)
print(max(b))