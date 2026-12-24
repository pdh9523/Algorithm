import sys; input = sys.stdin.readline


def backtrack(now=0, visit=set()):
    global ans
    ans = max(ans, now)
    for i,(a,b) in enumerate(arr):
        if a >= now and i not in visit:
            backtrack(now+b, visit|{i})

for i in range(1, int(input())+1):
    N = int(input())
    arr = sorted([[*map(int,input().split())] for _ in range(N)])

    ans = 0
    backtrack()
    print(f"Case #{i}: {ans}")
