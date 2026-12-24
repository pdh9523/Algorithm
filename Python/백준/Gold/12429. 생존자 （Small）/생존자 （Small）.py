import sys; input = sys.stdin.readline


def backtrack(now=0, visit=0):
    global ans
    ans = max(ans, now)
    for i,(a,b) in enumerate(arr):
        if a >= now and not ((1<<i) & visit):
            backtrack(now+b, visit | (1<<i))

for i in range(1, int(input())+1):
    N = int(input())
    arr = sorted([[*map(int,input().split())] for _ in range(N)])

    ans = 0
    backtrack()
    print(f"Case #{i}: {ans}")
