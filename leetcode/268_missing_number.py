# !code: 268, !difficulty: easy, !from:

'''Problem:
Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.

Follow-Up Question:
Could you implement a solution using only O(1) extra space complexity and O(n) runtime complexity?

Input: nums = [3,0,1]
Output: 2
Explanation: n = 3 since there are 3 numbers, so all numbers are in the range [0,3]. 2 is the missing number in the range since it does not appear in nums.

Input: nums = [0,1]
Output: 2
Explanation: n = 2 since there are 2 numbers, so all numbers are in the range [0,2]. 2 is the missing number in the range since it does not appear in nums.

Input: nums = [9,6,4,2,3,5,7,0,1]
Output: 8
Explanation: n = 9 since there are 9 numbers, so all numbers are in the range [0,9]. 8 is the missing number in the range since it does not appear in nums.

Constraints:
- n == nums.length
- 1 <= n <= 10^4
- 0 <= nums[i] <= n
- All the numbers of nums are unique
'''

# solution one using cyclic sort
# Complexity:
# O(n) time - where n is the length of the input list
# O(1) space
class Solution:
    def missingNumber(self, nums) -> int:
        i, n = 0, len(nums)
        # sort the numbers in place
        while i < n:
            j = nums[i]
            if nums[i] < n and nums[i] != nums[j]:
                nums[i], nums[j] = nums[j], nums[i]
            else:
                i += 1

        # find the first number missing from its index,
        # that will be our required number
        for i in range(n):
            if nums[i] != i:
                return i

        return n

# solution two using set
# Complexity:
# O(n) time - where n is the length of the input list
# O(n) space
class Solution:
    def missingNumber(self, nums):
        num_set = set(nums)
        for num in range(len(nums) + 1):
            if num not in num_set:
                return num
