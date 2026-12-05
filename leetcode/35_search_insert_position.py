# !code: 35, !difficulty: easy, !from: https://leetcode.com/problems/search-insert-position, https://neetcode.io/problems/search-insert-position

'''Problem:
Given a sorted array of distinct integers and a target value, return the index if the target is found.
If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

Constraints:
- 1 <= nums.length <= 10^4
- -10^4 <= nums[i] <= 10^4
- nums contains distinct values sorted in ascending order
- -10^4 <= target <= 10^4

Input: nums = [1,3,5,6], target = 5
Output: 2

Input: nums = [1,3,5,6], target = 2
Output: 1

Input: nums = [1,3,5,6], target = 7
Output: 4
'''

# solution one using binary search
# Complexity:
# O(log n) time - where n is the length of nums as we halve the search space with each iteration
# O(1) space
class Solution:
    def searchInsert(self, nums, target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            mid_num = nums[mid]

            if mid_num == target:
                return mid
            elif mid_num < target:
                left = mid + 1
            else:
                right = mid - 1

        # left will always be the insert position,
        # this happens because left always moves past elements smaller than the target,
        # stopping exactly where the target should be inserted
        return left
