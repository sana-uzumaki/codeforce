n = int(input())
while n > 0:
    n -= 1
    s = input()
    res = 0
    stack = []
    flag = False
    for i in s:
        if i == "(":
            if stack == []:
                res += 1
            stack.append(i)
        else:
            if stack:
                stack.pop()
            else:
                flag = True
                break
    print("YES" if res > 1 or flag else "NO")
