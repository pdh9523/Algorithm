import sys; input = lambda: sys.stdin.readline().rstrip()
from collections import deque


def char_to_bit(char):
    return 1 << (ord(char.lower()) - ord("a"))

def bfs(i, j):
    q = deque([(i, j, 0)])
    visit = [[[-1] * 2**6 for _ in range(M)] for _ in range(N)]
    visit[i][j][0] = 0

    while q:
        x, y, keys = q.popleft()

        if arr[x][y] == "1":
            return visit[x][y][keys]

        for dx, dy in (1,0), (0,1), (-1,0), (0,-1):
            nx, ny = x+dx, y+dy

            if not (0 <= nx < N and 0 <= ny < M): continue

            cell = arr[nx][ny]

            if cell == "#": continue
            if cell.isupper() and not (keys & char_to_bit(cell)): continue

            nk = keys
            if cell in "abcdef":
                nk |= char_to_bit(cell)

            if visit[nx][ny][nk] != -1: continue

            visit[nx][ny][nk] = visit[x][y][keys] + 1
            q.append((nx, ny, nk))

    return -1

def search(char):
    for i in range(N):
        for j in range(M):
            if arr[i][j] == char:
                return i, j

N, M = map(int,input().split())
arr = [input() for _ in range(N)]

print(bfs(*search("0")))