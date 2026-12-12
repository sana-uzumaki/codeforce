n = int(input())
l = list(map(int, input().split()))
res = 0
f = True
for i in range(n):
    if i == l[i]:
        res += 1
    elif f and l[l[i]] == i:
        res += 2
        f = False
if f and res != n:
    res += 1
print(res)