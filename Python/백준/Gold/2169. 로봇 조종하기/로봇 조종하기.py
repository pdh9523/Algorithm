import sys; input = sys.stdin.readline

N,M = map(int,input().split())
arr = [[*map(int,input().split())] for _ in range(N)]

DP = [[0] * M for _ in range(N)]
DP[0][0] = arr[0][0]

for j in range(1, M):
    DP[0][j] = DP[0][j-1] + arr[0][j]

for i in range(1, N):
    left = [0] * M
    right = [0] * M

    left[0] = DP[i-1][0] + arr[i][0]
    right[M-1] = DP[i-1][M-1] + arr[i][M-1]

    for j in range(1, M):
        left[j] = max(DP[i-1][j], left[j-1]) + arr[i][j]

    for j in range(M-2, -1, -1):
        right[j] = max(DP[i-1][j], right[j+1]) + arr[i][j]

    for j in range(M):
        DP[i][j] = max(left[j], right[j])

print(DP[N-1][M-1])
