# Maximal Numeric Arrangement (Sorting, Medium)
# https://firecode.io/problems/py/maximal-numeric-arrangement?ref=gh

from typing import List
from functools import cmp_to_key

class Solution:
    def largest_number(self, nums: List[int]) -> str:
        def compare(a, b):
            if a + b > b + a:
                return -1
            if a + b < b + a:
                return 1
            return 0
        words = [str(num) for num in nums]
        words.sort(key=cmp_to_key(compare))
        if words[0] == "0":
            return "0"
        return "".join(words)
