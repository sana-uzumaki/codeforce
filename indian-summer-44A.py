n = int(input())
seen = set()
for i in range(n):
    cur = input()
    if cur not in seen:
        seen.add(cur)
print(len(seen))