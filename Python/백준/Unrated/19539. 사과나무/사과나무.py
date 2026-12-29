def solve(N, arr):
    d, m = divmod(sum(arr), 3)
    if m: return "NO"

    cnt = 0
    for i in range(N):
        cnt += arr[i] // 2

    return "YES" if cnt >= d else "NO"

print(solve(int(input()), [*map(int,input().split())]))