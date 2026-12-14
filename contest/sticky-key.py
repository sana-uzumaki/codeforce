t = int(input())
for _ in range(t):
    size = int(input())
    s = input()
    res = 0
    seen = set()
    for i in range(size):
        if i not in seen and s[i] == s[i+1]:
            res += 1
        if s[i] == s[i+1]:
            seen.add(i+1)
    print(res)
