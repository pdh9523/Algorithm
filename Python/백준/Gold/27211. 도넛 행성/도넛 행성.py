import sys; input = sys.stdin.readline; sys.setrecursionlimit(10**6)


def dfs(x,y):
    if visit[x][y] or arr[x][y]: return
    visit[x][y] = True

    for dx,dy in (1,0),(0,1),(-1,0),(0,-1):
        dfs((x+dx)%N, (y+dy)%M)

N,M = map(int,input().split())
arr = [[*map(int,input().split())] for _ in range(N)]

visit = [[False] * M for _ in range(N)]

ans = 0
for i in range(N):
    for j in range(M):
        if visit[i][j] or arr[i][j]: continue
        dfs(i,j)
        ans += 1
print(ans)