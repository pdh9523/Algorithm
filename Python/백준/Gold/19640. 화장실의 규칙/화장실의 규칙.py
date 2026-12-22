import sys; input = sys.stdin.readline
from heapq import heappop, heappush
from collections import deque


N,M,K = map(int,input().split())

q = [deque() for _ in range(M)]
for i in range(N):
    a,b = map(int,input().split())
    q[i%M].append((-a, -b, i%M, i==K))

hq = []
for i in range(M):
    if q[i]:
        heappush(hq, q[i].popleft())

ans = 0
while True:
    a,b,c,d = heappop(hq)
    if d: break
    ans += 1
    if q[c]:
        heappush(hq, q[c].popleft())

print(ans)
