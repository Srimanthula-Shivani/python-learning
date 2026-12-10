

#program2

inp = input().split(",")

l =[int(a) for a in inp]
s = set(l)
new = list(s)
print(new)

#program1

new = []
for i in l:
    if i in new:
        continue
    else:
        new.append(i)
print(new)

