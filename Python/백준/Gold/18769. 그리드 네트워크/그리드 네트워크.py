import sys; input = sys.stdin.readline
from heapq import heappop, heappush


def solve():
    N,M = map(int,input().split())
    graph = [[] for _ in range(N*M)]

    for i in range(N):
        cost = [*map(int,input().split())]
        for j in range(M-1):
            now = i*M+j
            graph[now].append((cost[j], now+1))
            graph[now+1].append((cost[j], now))

    for i in range(N-1):
        cost = [*map(int,input().split())]
        for j in range(M):
            now = i*M+j
            graph[now].append((cost[j], now+M))
            graph[now+M].append((cost[j], now))

    hq = [(0,0)]
    ans = 0
    visit = [False] * (N*M)
    while hq:
        cost, now = heappop(hq)
        
        if visit[now]: continue
        visit[now] = True
        ans += cost

        for nxt in graph[now]:
            heappush(hq, nxt)

    return ans

for _ in range(int(input())):
    print(solve())
