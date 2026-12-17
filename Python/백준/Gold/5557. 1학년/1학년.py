N = int(input())
start, *arr, end = map(int,input().split())

DP = [[0] * 21 for _ in range(N-1)]
DP[0][start] = 1

for i,a in enumerate(arr, start=1):
    for j in range(21):
        if j+a <= 20:
            DP[i][j+a] += DP[i-1][j]
        if j-a >= 0:
            DP[i][j-a] += DP[i-1][j]

print(DP[-1][end])