# Efficient Sorted Squares (Sorting, Easy)
# https://firecode.io/problems/py/efficient-sorted-squares?ref=gh

from typing import List

class Solution:
    def sorted_squares(self, nums: List[int]) -> List[int]:
        result = [0] * len(nums)
        left = 0
        right = len(nums) - 1
        for i in range(len(nums) - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                result[i] = nums[left] ** 2
                left += 1
            else:
                result[i] = nums[right] ** 2
                right -= 1
        return result
