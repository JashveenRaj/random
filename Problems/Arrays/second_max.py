nums = [1,8,3,4,-5,6]
max = float("-inf")
second_max = float("-inf")

for i in nums:
    if i>max:
        max = i
    if i<max and i>second_max:
        second_max = i

print(second_max)