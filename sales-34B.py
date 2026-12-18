n, m = map(int, input().split())
cost = list(map(int, input().split()))
cost.sort()
ind = res = 0
while m > 0 and cost[ind] < 0:
    res += cost[ind]
    ind += 1
    m -= 1
print(abs(res))