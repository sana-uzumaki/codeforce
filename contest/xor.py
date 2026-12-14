# from collections import defaultdict
# t = int(input())
# for _ in range(t):
#     size = int(input())
#     l = list(map(int, input().split()))
#     index = defaultdict(list)
#     res = 0
#     for i in range(size):
#         index[l[i]].append(i)
#     for i in index:
#         if len(index[i]) >= 2:
#             for j in range(len(index) - 1):
#                 seen = set()
#                 flag = True
#                 for k in range(j, len(index)):
#                     for v in range(i+1,j):
#                         if l[v] in seen:
#                             flag = False
#                             break
#                         seen.add(l[v])
#                 if not flag:
#                     break
#                 else:
#                     res += 1
#     print(res)


# this problem needs optmiziation cause it runs in more than O((n ** 3) log n)