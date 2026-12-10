l = [15,2,7,25,10]
l.sort()

max = l[0]
min = l[0]
length = len(l)
for i in range(length):
    if i < min:
        min = i
    if i > max:
        max = i    
print(l)
