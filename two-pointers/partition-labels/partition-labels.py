# Partition Labels (Two pointers, Medium)
# https://firecode.io/problems/py/partition-labels?ref=gh

from typing import List

class Solution:
    def partition_labels(self, s: str) -> List[int]:
        last = {}
        for i in range(len(s)):
            last[s[i]] = i
        sizes = []
        start = 0
        end = 0
        for i in range(len(s)):
            end = max(end, last[s[i]])
            if i == end:
                sizes.append(end - start + 1)
                start = i + 1
        return sizes
