N,K = map(int,input().split())

left, right = 0, N//2

while left <= right:
    mid = (left+right)//2
    res = (mid + 1) * (N - mid + 1)

    if res == K:
        exit(print("YES"))

    if res < K:
        left = mid + 1
    else:
        right = mid - 1

print("NO")
