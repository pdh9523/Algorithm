import sys; input = sys.stdin.readline


arr = sorted([[*map(int,input().split())] for _ in range(int(input()))], key = lambda x: -x[1])
now = arr[0][1]

for t,s in arr:
    now = min(s, now) - t

print(max(-1, now))