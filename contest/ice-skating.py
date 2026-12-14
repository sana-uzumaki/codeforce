# def checkSnow(grid, r, c, k):
#     snow = []
#     for i in range(r, r + k):
#         for j in range(c, c + k):

#             if grid[i][j] == "X":
#                 return False

#             if grid[i][j] == ".":
#                 snow.append((i, j))
#     snow.sort()
#     for i in range(1, len(snow)):
#         if snow[i][1] < snow[i - 1][1]:
#             return False

#     return True
# def helper():
#     n, m = map(int, input().split())
#     grid = [list(input().strip()) for _ in range(n)]
#     for k in range(min(n,m), 0, -1):
#         for i in range(n - k + 1):
#             for j in range(m - k + 1):
#                 if checkSnow(grid, i, j, k):
#                     return k
#     return -1
# val = helper()
# print(val if val != -1 else 0)


# final optmized code
from array import array

def helper():
    n, m = map(int, input().split())
    rows = [input().strip().encode() for _ in range(n)]

    X, DOT = 88, 46

    W = m + 1
    pref = [0] * ((n + 1) * W)
    for i in range(n):
        row = rows[i]
        base = (i + 1) * W
        pbase = i * W
        run = 0
        for j in range(m):
            if row[j] == X:
                run += 1
            pref[base + j + 1] = pref[pbase + j + 1] + run

    INF = 4001
    size = n * m
    next_snow = array('h', [INF]) * size
    prev_snow = array('h', [-1]) * size

    for i in range(n):
        row = rows[i]
        base = i * m
        nxt = INF
        for j in range(m - 1, -1, -1):
            if row[j] == DOT:
                nxt = j
            next_snow[base + j] = nxt
        prv = -1
        for j in range(m):
            if row[j] == DOT:
                prv = j
            prev_snow[base + j] = prv

    def feasible(i, j, k):
        a = pref[(i + k) * W + (j + k)]
        b = pref[i * W + (j + k)]
        c = pref[(i + k) * W + j]
        d = pref[i * W + j]
        if a - b - c + d > 0:
            return False
        jk = j + k - 1
        last = -1
        base = i * m
        for r in range(k):
            f = next_snow[base + j]
            l = prev_snow[base + jk]
            base += m
            if f > jk:
                continue
            if f < last:
                return False
            last = l
        return True

    lo, hi, ans = 1, min(n, m), 0
    while lo <= hi:
        mid = (lo + hi) // 2
        found = False
        for i in range(n - mid + 1):
            for j in range(m - mid + 1):
                if feasible(i, j, mid):
                    found = True
                    break
            if found:
                break
        if found:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans

val = helper()
print(val)