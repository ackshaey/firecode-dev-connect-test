# Balloon Coin Maximization Challenge (Dynamic programming, Hard)
# https://firecode.io/problems/py/balloon-coin-maximization-challenge?ref=gh

from typing import List

class Solution:
    def max_coins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)
        dp = [[0] * n for _ in range(n)]
        for width in range(2, n):
            for left in range(n - width):
                right = left + width
                for last in range(left + 1, right):
                    coins = nums[left] * nums[last] * nums[right]
                    coins += dp[left][last] + dp[last][right]
                    dp[left][right] = max(dp[left][right], coins)
        return dp[0][n - 1]
