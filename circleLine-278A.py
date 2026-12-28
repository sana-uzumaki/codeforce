n, m = map(int, input().split())
l = list(map(int, input().split()))
pref = [0] * m 
pref[0] = l[0] - 1
for i in range(1, m):
    if l[i-1] > l[i]:
        pref[i] = n - l[i-1]
    pref[i] += l[i] - l[i-1] + pref[i-1]
print(pref)
