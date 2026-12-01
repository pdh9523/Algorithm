import sys; input = sys.stdin.readline
from heapq import heappop, heappush


def solve():
    N,M = map(int,input().split())

    H = [[*map(int,input().split())] for _ in range(N)]
    V = [[*map(int,input().split())] for _ in range(N-1)]

    hq = [(0,0)]
    visit = [False] * (N*M)
    ans = 0

    while hq:
        cost, now = heappop(hq)

        if visit[now]: continue

        visit[now] = True
        ans += cost

        r, c = divmod(now, M)

        if c < M-1 and not visit[now+1]:
            heappush(hq, (H[r][c], now+1))

        if c > 0 and not visit[now-1]:
            heappush(hq, (H[r][c-1], now-1))

        if r < N-1 and not visit[now+M]:
            heappush(hq, (V[r][c], now+M))

        if r > 0 and not visit[now-M]:
            heappush(hq, (V[r-1][c], now-M))

    return ans

for _ in range(int(input())):
    print(solve())
