from collections import Counter
s = input()
freq = Counter(s)
flag = True
mid = ""
for k, val in freq.items():
    if flag and (val - 1) % 2 == 0:
        flag = False
        mid = k
    freq[k] = val // 2
prefix = ""
sumS = 99 if mid else 100
for i in freq:
    prefix += i * min(freq[i], sumS - freq[i])
    sumS -= min(freq[i], sumS - freq[i]) * 2
    if sumS == 0:
        break
print(prefix + mid + prefix[::-1])