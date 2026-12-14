t = int(input())
vow = "AEIOU"

while t > 0:
    t -= 1
    s = input()
    first = 0
    last = len(s) - 1
    rev = False
    can = True
    res = []
    while first <= last:
        f = s[last] if rev else s[first]
        l = s[first] if rev else s[last]
        if l not in vow:
            res.append(l)
            if rev:
                first += 1
            else:
                last -= 1
        elif f in vow:
            res.append(f)
            if rev:
                last -= 1
            else:
                first += 1
            rev = not rev
        else:
            can = False
            break
    if can:
        print(''.join(res[::-1]))
    else:
        print(-1)