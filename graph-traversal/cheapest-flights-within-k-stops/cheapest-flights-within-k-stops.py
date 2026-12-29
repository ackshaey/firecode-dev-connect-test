# Cheapest Flights Within K Stops (Graph traversal, Medium)
# https://firecode.io/problems/py/cheapest-flights-within-k-stops?ref=gh

from typing import List

class Solution:
    def find_cheapest_price(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0
        for _ in range(k + 1):
            new_prices = prices[:]
            for start, end, price in flights:
                if prices[start] + price < new_prices[end]:
                    new_prices[end] = prices[start] + price
            prices = new_prices
        if prices[dst] == float("inf"):
            return -1
        return prices[dst]
