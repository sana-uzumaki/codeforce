t = int(input())
while t > 0:
    t -= 1
    s = input()
    n = len(s)
    if n == 1:
        print(1)
    elif s[-1] == "L":
        print(-1)
    else:
        res = 1
        for i in range(n - 1, -1, -1):
            if s[i] == "S":
                res = (res * 2)
            res += 1
        print(res)
