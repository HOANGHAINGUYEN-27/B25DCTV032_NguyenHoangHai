def solution(n,N,M):
    min_sum = float('inf')
    max_sum = float('-inf')
    for i in range(N-M+1):
        tong = 0
        for j in range(i,i+M):
            tong += n[j]
        if tong < min_sum:
            min_sum = tong
        if tong > max_sum:
            max_sum = tong
    return max_sum - min_sum


n = list(map(int,input().split()))
N = int(input())
M = int(input())
print(solution(n,N,M))