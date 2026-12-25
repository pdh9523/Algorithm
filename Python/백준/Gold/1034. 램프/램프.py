import sys; input = lambda: sys.stdin.readline().rstrip()


N,M = map(int,input().split())
arr = [input() for _ in range(N)]

K = int(input())

ans = 0
for i in range(N):
    v_cnt = 0
    for x in arr[i]:
        v_cnt += x == "0"

    if v_cnt > K or v_cnt % 2 != K%2: continue

    h_cnt = 0
    for j in range(N):
        h_cnt += arr[i] == arr[j]

    ans = max(ans, h_cnt)

print(ans)
