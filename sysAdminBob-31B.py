s = input()
fl = False
if "@" not in s:
    fl = True
s = s.split("@")
if "" in s or fl:
    print("No solution")
else:
    flag = True
    for i in s[1:-1]:
        if len(i) == 1:
            flag = False
            break
    if not flag:
        print("No solution")
    else:
        sn = len(s)
        res = [s[0]]
        for i in range(1, sn):
            if i == sn - 1:
                res[-1] += "@" + s[i]
                continue
            mid = len(s[i]) // 2
            res[-1] += "@" + s[i][:mid]
            res.append(s[i][mid:])
        print(",".join(res))
