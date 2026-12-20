numbers = [10, 20, 30, 10, 20, 40, 50, 30]
s = set()
for i in numbers:
    if i not in s:
        s.add(i)
    elif i in s:
        numbers[numbers.index(i)]=0

out = [n for n in numbers if n!=0]
print(out)