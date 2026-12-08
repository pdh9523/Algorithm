import sys; input = sys.stdin.readline


def backtrack(idx=0, value=0):
    global ans
    if idx == N:
        ans += 0.99 <= value <= 1.01
        return
    backtrack(idx+1, value+(1/arr[idx]))
    backtrack(idx+1, value)

N = int(input())
arr = [*map(int,input().split())]

ans = 0
backtrack()
print(ans)