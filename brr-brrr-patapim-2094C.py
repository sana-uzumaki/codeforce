t = int(input())
while t > 0:
    t -= 1
    n = int(input())
    l = []
    for i in range(1, n + 1):
        if i == n:
            l.extend(list(map(int, input().split())))
        else:
            l.append(list(map(int, input().split()))[0])
    s = sum(l)
    ns = ((2 * n) * (2 * n + 1)) / 2
    print(int(ns - s), * l)