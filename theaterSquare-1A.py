n, m, a = map(int, input().split())
sq = a * a
if n % a != 0 or m % a != 0:
    if n % a != 0:
        n -= (n % a)
        n += a
    if m % a != 0:
        m -= (m % a)
        m += a
if (n * m) % sq == 0:
    print((n * m) // sq)
else:
    if has < sq:
        print(1)
