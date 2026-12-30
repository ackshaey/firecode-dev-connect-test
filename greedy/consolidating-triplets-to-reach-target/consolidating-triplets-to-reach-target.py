# Consolidating Triplets to Reach Target (Greedy, Easy)
# https://firecode.io/problems/py/consolidating-triplets-to-reach-target?ref=gh

from typing import List

class Solution:
    def merge_triplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        best = [0, 0, 0]
        for triplet in triplets:
            if all(triplet[i] <= target[i] for i in range(3)):
                for i in range(3):
                    best[i] = max(best[i], triplet[i])
        return best == target
