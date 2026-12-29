# The Next Permutation (Two pointers, Medium)
# https://firecode.io/problems/py/the-next-permutation?ref=gh

from typing import List

class Solution:
    def next_permutation(self, nums: List[int]) -> None:
        k = len(nums) - 2
        while k >= 0 and nums[k] >= nums[k + 1]:
            k -= 1
        if k >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[k]:
                j -= 1
            nums[k], nums[j] = nums[j], nums[k]
        left, right = k + 1, len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        return nums
