nums = [3,4,2]
target = 7

#1st mwthod
output = []
for i in range(len(nums)-1):
    for j in range(len(nums)):
        if nums[i]+nums[j]==target:
            output.append(i)
            output.append(j)
print(output)

#2nd Method (Only for sorted List)
# out = []
# left = 0
# right = len(nums)-1
# while left<right:
#    current_sum = nums[left] + nums[right]
#    if current_sum == target:
#     out = [left, right]
#     break
#    elif current_sum<target:
#      left+=1
#    else:
#      right-=1

# print(out)