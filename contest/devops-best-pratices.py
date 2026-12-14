n = int(input())
from collections import defaultdict
fileSys = defaultdict(set)
while n > 0:
    n -= 1
    name, fileC = map(str, input().split())
    for _ in range(int(fileC)):
        file = input()
        fileSys[file].add(name)
corrupt = []
for i in fileSys:
    if len(fileSys[i]) > 1:
        corrupt.append(i)
print(len(corrupt))
for i in corrupt:
    print(i)