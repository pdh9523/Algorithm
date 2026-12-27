N = int(input())
arr = [*map(int,input().split())]

ans = sum(arr)
for i in range(N):
    if arr[i]: break

arr = arr[i+1:] + arr[:i+1]

visit = [False] * N
for i in range(N):
    if arr[i] or visit[i]: continue

    for j in range(i, N):
        if arr[j]: break

        visit[j] = True
    ans += (j-i+1) // 2

print(ans)
