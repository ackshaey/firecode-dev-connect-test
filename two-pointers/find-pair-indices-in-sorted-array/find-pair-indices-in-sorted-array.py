# Find Pair Indices in Sorted Array (Two pointers, Easy)
# https://firecode.io/problems/py/find-pair-indices-in-sorted-array?ref=gh

from typing import List

class Solution:
    def two_sum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1
        return []
