# Unique Lone Integer (Bit manipulation, Easy)
# https://firecode.io/problems/py/unique-lone-integer?ref=gh

from typing import List

class Solution:
    def single_number(self, nums: List[int]) -> int:
        result = 0
        for num in nums:
            result ^= num
        return result
