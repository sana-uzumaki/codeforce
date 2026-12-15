# t = int(input())
# for _ in range(t):
#     n, replace = map(int, input().split())
#     arr = list(map(int, input().split()))
#     preM = [0] * (n)
#     preS = [0] * (n)
#     preM[0] = preS[0] = max(arr[0], replace)
#     for i in range(1, n):
#         preM[i] = max(preM[i-1], arr[i], replace)
#         preS[i] = preS[i-1] + preM[i]
#     res = []
#     for i in range(n):
#         if preM[i] <= replace:
#             res.append(replace * (i + 2))
#         else:
#             res.append(preS[i] + preM[i])
#     print(*res)

# fixed and optmized

t = int(input())
for _ in range(t):
    n, replace = map(int, input().split())
    arr = list(map(int, input().split()))
    preM = [0] * n
    preS = [0] * n
    preM[0] = arr[0]
    preS[0] = arr[0]
    res = []
    extra = 0
    for i in range(n):
        if i > 0:
            preM[i] = max(preM[i-1], arr[i])
            preS[i] = preS[i-1] + preM[i]

        extra += max(0, replace - preM[i])
        res.append(preS[i] + max(preM[i], replace + extra))
    print(*res)