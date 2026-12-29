# Longest Equal Binary Segment (Prefix sum, Medium)
# https://firecode.io/problems/py/longest-equal-binary-segment?ref=gh

from typing import List

class Solution:
    def find_max_length(self, nums: List[int]) -> int:
        first_seen = {0: -1}
        balance = 0
        longest = 0
        for i, num in enumerate(nums):
            if num == 1:
                balance += 1
            else:
                balance -= 1
            if balance in first_seen:
                longest = max(longest, i - first_seen[balance])
            else:
                first_seen[balance] = i
        return longest
