import sys; input = sys.stdin.readline; sys.setrecursionlimit(10**6)


def dfs(now):
    global seq
    if visit[now]: return
    visit[now] = (seq:=seq+1)
    for nxt in graph[now]:
        dfs(nxt)

N,M,R = map(int,input().split())
graph = [[] for _ in range(N+1)]

for _ in range(M):
    a,b = map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

for i in range(N):
    graph[i].sort()

seq = 0
visit = [0] * (N+1)
dfs(R)

for i in range(1,N+1):
    print(visit[i])
