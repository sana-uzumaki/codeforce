n = int(input())
num = list(map(int, input().split()))
odd = even = oddI = evenI = 0
for ind, val in enumerate(num):
    if val % 2 == 0:
        even += 1
        evenI = ind
    else:
        odd += 1
        oddI = ind
    if even >= 2 and odd == 1:
        print(oddI + 1)
        break
    if odd >= 2 and even == 1:
        print(evenI + 1)
        break