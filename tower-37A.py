n = int(input())
from collections import Counter
freq = Counter(list(map(int, input().split())))
print(max(freq.values()), len(freq))