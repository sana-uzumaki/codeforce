n = int(input())
while n > 0:
    n -= 1
    s = input()
    size = len(s)
    if (size - 1) >= 10:
        print(s[0] + f"{size - 2}" + s[-1])
    else:
        print(s)