t = int(input())
while t > 0:
    t -= 1
    n = int(input())
    l = list(map(int, input().split()))
    prev1 = 0
    prev2 = float("inf")
    res1 = abs(l[0] - l[1])
    res2 = abs(l[0] - l[1])
    for i in range(2, n):
        cur = min(res1 + abs(l[i-1] - l[i]),res2 + abs(l[i-2] - l[i]))
        cur1 = min(prev1 + abs(l[i-2] - l[i]),
        prev2 + abs(l[i-3] - l[i]) if i >= 3 else float("inf")) + abs(l[i-1] - l[i])
        prev1 = res1
        prev2 = res2
        res1 = cur
        res2 = cur1
    print(min(res1, res2))
