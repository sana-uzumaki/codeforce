n = int(input())
s = list(input())
if n == 0:
    print(0)
elif n == 1:
    print(0)
else:
    r01 = r10 = 0
    for i in range(n):
        if i % 2 == 0:
            if s[i] == "1":
                r01 += 1
            if s[i] == "0":
                r10 += 1
        else:
            if s[i] == "1":
                r10 += 1
            if s[i] == "0":
                r01 += 1
    print(min(r01, r10))