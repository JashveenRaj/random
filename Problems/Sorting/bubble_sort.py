nums = [1,8,7,3,4,-5,7,6]
n = len(nums)
for i in range(n):
    for j in range(n-i-1):
        if nums[j]>nums[j+1]:
            nums[j],nums[j+1] = nums[j+1],nums[j]
print(nums)
