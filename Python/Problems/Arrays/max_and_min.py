nums = [1,8,7,3,4,-5,7,6]
max = float('-inf')
min = float('inf')

for i in nums:
    if i>max:
        max = i
    if i<min:
        min = i

print("Max: ",max)
print( "Min: ",min)