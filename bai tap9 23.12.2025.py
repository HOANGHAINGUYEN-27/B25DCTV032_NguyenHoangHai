def solution(n,N,J):
    so_keo_phai_chia_moi_vong = sum(n)
    so_keo_con_lai_sau_khi_chia_n_vong = J % so_keo_phai_chia_moi_vong
    if so_keo_con_lai_sau_khi_chia_n_vong == 0:
        return N

    so_keo_du = so_keo_con_lai_sau_khi_chia_n_vong
    for i in range(N):
        so_keo_phai_chia = n[i]
        if so_keo_du <= so_keo_phai_chia:
            return i+1

        so_keo_du -=so_keo_phai_chia

n = list(map(int,input().split()))
N = int(input())
J = int(input())
print(solution(n,N,J))