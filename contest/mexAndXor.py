# t = int(input())
# for _ in range(t):
#     n = int(input())
#     xor = 0
#     for i in range(n):
#         xor ^= i
#     if xor == n:
#         print(0)
#     elif xor == 0:
#         print(1)
#     else:
#         print(2)

# in O(1) using math

n = int(input())
while n > 0:
    n -= 1
    size = int(input())
    if size % 4 == 3:
        print(0)
    elif size == 1 or size % 4 == 0:
        print(1)
    else:
        print(2)