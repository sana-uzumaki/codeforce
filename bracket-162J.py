s = input()
stack = []
flag = True
for i in s:
    if i == "(":
        stack.append("(")
    else:
        if stack:
            stack.pop()
        else:
            flag = False
            break
print("YES" if flag and stack == [] else "NO")

# this problem requires in factors