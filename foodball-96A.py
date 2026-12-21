# s = input()
# curW = 1
# for i in range(1,len(s)):
#     if s[i] == s[i-1]:
#         curW += 1
#     else:
#         curW = 1
#     if curW >= 7:
#         print("YES")
#         break
# else:
#     print("NO")

s = input()
res = 0
cur = 1
n = len(s)
prev = s[0]
for i in range(1,n):
    if prev == s[i]:
        cur += 1
    else:
        cur = 1
        prev = s[i]
    res = max(res, cur)
print("YES" if res >= 7 else "NO")