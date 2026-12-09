import sys; input = sys.stdin.readline; sys.setrecursionlimit(10**6)


def dfs(now):
    if visit[now]: return
    visit[now] = True
    seq.append(now)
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

visit = [False] * (N+1)
seq = []
dfs(R)
ans = [0] * (N+1)
for i, s in enumerate(seq, start=1):
    ans[s] = i

for i in range(1,N+1):
    print(ans[i])
