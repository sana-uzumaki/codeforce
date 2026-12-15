# t = int(input())
# from math import gcd
# for _ in range(t):
#     a, b = map(int, input().split())
#     if a == b:
#         print(-1)
#         continue
#     x = 2
#     while gcd(a, x) == gcd(b, x):
#         x += 1
#     print(x)


# optimized code


from math import gcd

limit = 31623
is_prime = [True] * (limit + 1)
primes = []

for i in range(2, limit + 1):
    if is_prime[i]:
        primes.append(i)
        for j in range(i * i, limit + 1, i):
            is_prime[j] = False

t = int(input())

for _ in range(t):
    a, b = map(int, input().split())

    if a == b:
        print(-1)
        continue

    g = gcd(a, b)
    u = a // g
    v = b // g

    ans = float('inf')

    for n in (u, v):
        for p in primes:
            if p * p > n:
                break

            if n % p == 0:
                e = 0
                while g % p == 0:
                    g //= p
                    e += 1

                ans = min(ans, p ** (e + 1))

                while n % p == 0:
                    n //= p

        if n > 1:
            e = 0
            while g % n == 0:
                g //= n
                e += 1

            ans = min(ans, n ** (e + 1))

    print(ans)
