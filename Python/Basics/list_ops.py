l = [34,56,67,98,12]

print(l)

l.append(45)
print(l)

l[1] = 62
print(l)

l.remove(l[-1])
print(l)

print("Max: " , max(l))
print("Min: ", min(l))

print("sum= ", sum(l))
print("len= ",len(l))
avg = sum(l)/len(l)
print("avg= ", avg)