# Counting Unique Coin Combinations (Dynamic programming, Medium)
# https://firecode.io/problems/py/counting-unique-coin-combinations?ref=gh

from typing import List

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        ways = [0] * (amount + 1)
        ways[0] = 1
        for coin in coins:
            for total in range(coin, amount + 1):
                ways[total] += ways[total - coin]
        return ways[amount]
