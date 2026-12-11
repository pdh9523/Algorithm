MOD = 10**9+7
N,M = map(int,input().split())

DP = [0] * (N+1)
DP[0] = 1

for i in range(1,N+1):
    DP[i] += DP[i-1]
    if i >= M: DP[i] += DP[i-M]
    DP[i] %= MOD

print(DP[N])