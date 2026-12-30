# Expression Target Count (Backtracking, Medium)
# https://firecode.io/problems/py/expression-target-count?ref=gh

from typing import List

class Solution:
    def find_target_sum_ways(self, nums: List[int], target: int) -> int:
        ways = {0: 1}
        for num in nums:
            new_ways = {}
            for total, count in ways.items():
                new_ways[total + num] = new_ways.get(total + num, 0) + count
                new_ways[total - num] = new_ways.get(total - num, 0) + count
            ways = new_ways
        return ways.get(target, 0)
