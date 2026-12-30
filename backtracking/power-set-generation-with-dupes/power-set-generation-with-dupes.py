# Power Set Generation With Dupes (Backtracking, Medium)
# https://firecode.io/problems/py/power-set-generation-with-dupes?ref=gh

from typing import List

class Solution:
    def subsets_with_dup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        path = []
        def backtrack(start):
            result.append(path[:])
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()
        backtrack(0)
        return result
