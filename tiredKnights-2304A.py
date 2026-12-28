t = int(input())
while t > 0:
    t -= 1
    n = int(input())
    knight = list(map(int, input().split()))
    mx = max(knight)
    ind = []
    for i in range(n):
        if mx == knight[i]:
            ind.append(i)
    if n == 1:
        print(mx)
    elif n == 2:
        print(mx - 1)
    elif ind[0] == 0 or ind[-1] == (n-1):
        print(mx - 1)
    else:
        print(mx - 2)
