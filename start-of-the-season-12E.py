#  using backtracking and it hits tle
# n = int(input())
# mat = [[-1 for _ in range(n)] for __ in range(n)]
# def is_safe(i, j, val):
#     l = 0
#     while l < n:
#         if mat[i][l] == val or mat[l][j] == val:
#             return False
#         l += 1
#     return True
# def check(i, j):
#     if i == n:
#         return True
#     if j == n:
#         return check(i+1, 0)
#     if i == j:
#         mat[i][j] = 0
#         return check(i, j+1)
#     if i > j:
#         return check(i, j+1)
#     for k in range(1, n):
#         if is_safe(i, j, k) and is_safe(j, i, k):
#             mat[i][j] = k
#             mat[j][i] = k
#             if check(i, j+1):
#                 return True
#             mat[i][j] = -1
#             mat[j][i] = -1
#     return False

# check(0, 0)
# for i in mat:
#     print(*i)


n = int(input())
mat = [[0] * n for _ in range(n)]

for k in range(n - 1):
    mat[n-1][k] = k + 1
    mat[k][n-1] = k + 1

    for i in range(1, n // 2):
        a = (k + i) % (n - 1)
        b = (k - i) % (n - 1)

        mat[a][b] = k + 1
        mat[b][a] = k + 1

for row in mat:
    print(*row)