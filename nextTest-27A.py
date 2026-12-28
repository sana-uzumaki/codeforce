n = int(input())
s = list(map(int, input().split()))

for i in range(1, n + 2):
    if i not in s:
        print(i)
        break
