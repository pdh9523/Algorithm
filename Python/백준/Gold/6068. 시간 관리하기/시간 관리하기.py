import sys; input = sys.stdin.readline


arr = iter(sorted([[*map(int,input().split())] for _ in range(int(input()))], key = lambda x: -x[1]))

start = next(arr)
now = start[1] - start[0]

for t,s in arr:
    now = min(s, now)
    now -= t

print(now if now >= 0 else -1)