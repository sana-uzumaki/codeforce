from collections import defaultdict
n = int(input())
t = defaultdict(list)
p = defaultdict(list)
g = defaultdict(list)
while n > 0:
    n -= 1
    start, name = list(input().split())
    if start == "0":
        t[0].append(name)
        p[0].append(name)
        g[0].append(name)
        continue
    taxi = pizza = girls = 0
    for i in range(int(start)):
        work = list(map(int,input().replace("-","")))
        prev = work[0]
        wn = len(set(work))
        if wn == 1:
            taxi += 1
        else:
            flag = False
            prev = work[0]
            for i in range(1,6):
                if prev > work[i]:
                    prev = work[i]
                else:
                    flag = True
                    break
            if flag:
                girls += 1
            else:
                pizza += 1
    t[taxi].append(name)
    p[pizza].append(name)
    g[girls].append(name)
tmx = max(t)
pmx = max(p)
gmx = max(g)
print("If you want to call a taxi, you should call: ",end="")
n = len(t[tmx])
for i in range(n):
    if (n - 1) == i:
        print(t[tmx][i] + ".",end="")
    else:
        print(t[tmx][i] + ", ",end="")
print()
print("If you want to order a pizza, you should call: ",end="")
n = len(p[pmx])
for i in range(n):
    if (n - 1) == i:
        print(p[pmx][i] + ".",end="")
    else:
        print(p[pmx][i] + ", ",end="")
print()
print("If you want to go to a cafe with a wonderful girl, you should call: ",end="")
n = len(g[gmx])
for i in range(n):
    if (n - 1) == i:
        print(g[gmx][i] + ".",end="")
    else:
        print(g[gmx][i] + ", ",end="")
print()