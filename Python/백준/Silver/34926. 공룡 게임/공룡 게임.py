import sys; input = lambda: sys.stdin.readline().rstrip()

N,M = map(int,input().split())
road = input()
DP = [False] * N
DP[0] = True
for i in range(1,N):
    if road[i] == "#": continue
    DP[i] = (0 < M <= i and road[i-M] != "#" and DP[i-M]) or DP[i-1]

print("YES" if DP[-1] else "NO")