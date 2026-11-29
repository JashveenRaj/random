# Problem

# One operation selects an index and negates its value. Apply exactly k operations; the same index may be selected repeatedly. Return the greatest possible final sum.

# class Solution {
# public:
#     int largestSumAfterKNegations(vector<int>& nums, int k);
# };

# Examples

# Example 1:

# Input: nums = [-4,-1,2], k = 1
# Output: 5
# Explanation: Negating-4 gives[4,-1,2] with sum5, the largest one-operation improvement.

# Example 2:

# Input: nums = [-2,0,3], k = 4
# Output: 5
# Explanation: Negate-2 once and negate0 three times. All four operations are used without reducing the resulting sum5.

# Constraints

#     1 <= nums.length <= 10^4 .
#     -100 <= nums[i] <= 100 .
#     1 <= k <= 10^4 .

# Contract considerations

# The output is a sum, not an array or a flip sequence. Values are small enough that all final sums fit int.
# Read the boundary condition
# Boundary reminders

# The output is a sum, not an array or a flip sequence. Values are small enough that all final sums fit int.









def solution(arr,k):
    arr.sort()

arr = [-4,-1,2]
k = 1 # output = 1

arr2 = [-2,0,3]
l = 4 # Output: 5



















#Solution
## 1\. Understand the problem

# You are given:

# - An integer array `nums`.
# - An integer `k`, representing the exact number of operations.

# In one operation, you choose any index and change the sign of its value.

# For example:

# - `5` becomes `-5`.
# - `-3` becomes `3`.
# - `0` remains `0`.

# You must perform exactly k operations and return the maximum possible sum of the array.

# Important: You can select the same index multiple times.

# ## 2\. Key observation

# Our goal is to make the sum as large as possible.

# Think about which numbers we should negate.

# - Negative numbers: Negating them makes them positive, so the sum increases.
# - Positive numbers: Negating them makes them negative, so the sum decreases.
# - Zero: Negating it does not change the sum.

# Therefore, our greedy strategy is:

# Always negate the smallest (most negative) number first.

# Why?

# Because changing `-10` into `10` increases the sum by 20, whereas changing `-2` into `2` increases it by only 4.

# So we should fix the most negative numbers first.

# ## 3\. Greedy approach (Python)

# Follow these steps:

# Step 1: Sort the array

# Sort the array in ascending order.

# This puts the most negative numbers at the beginning.

# Example:

# `nums = [-4, -1, 2]`

# After sorting:

# `[-4, -1, 2]`

# Step 2: Negate negative numbers

# Traverse the array from left to right.

# Whenever you find a negative number:

# - Negate it.
# - Decrease `k` by 1.
# - Stop when there are no negative numbers or `k` becomes zero.

# Example:

# `[-4, -1, 2]`, `k = 1`

# Negate `-4`:

# `[4, -1, 2]`

# Now `k = 0`.

# Step 3: Handle remaining operations

# This is the most important part of the problem.

# What if we still have operations remaining?

# Remember, we must perform exactly `k` operations.

# There are two cases:

# - If the array contains zero, we can negate zero any number of times without changing the sum.
# - If there is no zero, we should repeatedly negate the smallest absolute value.

# Why the smallest absolute value?

# Suppose the array is:

# `[1, 3, 5]`

# If we have one operation remaining:

# - Negating 1 gives `[-1, 3, 5]`, sum = 7.
# - Negating 3 gives `[1, -3, 5]`, sum = 3.
# - Negating 5 gives `[1, 3, -5]`, sum = -1.

# Clearly, negating the smallest number causes the least damage.

# Also, negating the same number twice restores its original value.

# Therefore:

# - If remaining `k` is even, the sum doesn't change.
# - If remaining `k` is odd, negate the smallest absolute value once.

# ## 4\. Dry run

# Let's take Example 1:

# `nums = [-4, -1, 2]`

# `k = 1`

# | Step | Array | k |
# | --- | --- | --- |
# | Initial | \[-4, -1, 2\] | 1 |
# | Sort | \[-4, -1, 2\] | 1 |
# | Negate -4 | \[4, -1, 2\] | 0 |

# Final sum:

# $$
# 4 + (-1) + 2 = 5
# $$

# Answer = 5Now Example 2:

# `nums = [-2, 0, 3]`

# `k = 4`

# | Step | Operation | Array | k |
# | --- | --- | --- | --- |
# | Initial | — | \[-2, 0, 3\] | 4 |
# | 1 | Negate -2 | \[2, 0, 3\] | 3 |
# | 2 | Negate 0 | \[2, 0, 3\] | 2 |
# | 3 | Negate 0 | \[2, 0, 3\] | 1 |
# | 4 | Negate 0 | \[2, 0, 3\] | 0 |

# Final sum:

# $$
# 2 + 0 + 3 = 5
# $$

# Answer = 5## 5\. Python approach (without code)

# Your algorithm should do the following:

# 1. Sort `nums` in ascending order.
# 2. Iterate through the array.
# 3. If the current number is negative and `k > 0`:
#    - Multiply it by `-1`.
#    - Decrease `k`.
# 4. After this, if `k` is still greater than zero:
#    - Find the minimum absolute value in the array.
#    - If `k` is odd, negate that minimum absolute value.
#    - If `k` is even, do nothing.
# 5. Calculate and return the sum of the array.

# ## 6\. Complexity analysis

# | Operation | Time complexity |
# | --- | --- |
# | Sorting | $O(n\log n)$ |
# | Traversing array | $O(n)$ |
# | Finding minimum absolute value | $O(n)$ |
# | Calculating sum | $O(n)$ |

# - Time complexity: $O(n\log n)$
# - Space complexity: $O(1)$ auxiliary space if sorting in place (ignoring sorting implementation details).

# ## 7\. Interview takeaway

# Remember this greedy pattern:

# Convert negative numbers into positive numbers first, starting with the most negative. If operations remain, repeatedly flip the number with the smallest absolute value.

# The most important trick is understanding that operations must be used exactly `k` times, not at most `k` times.

# That is why we use the parity of the remaining operations (odd or even).