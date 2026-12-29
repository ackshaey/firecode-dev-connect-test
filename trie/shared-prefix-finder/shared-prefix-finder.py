# Shared Prefix Finder (Trie, Easy)
# https://firecode.io/problems/py/shared-prefix-finder?ref=gh

from typing import List

class Solution:
    def longest_common_prefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        first = strs[0]
        for i in range(len(first)):
            for word in strs:
                if i == len(word) or word[i] != first[i]:
                    return first[:i]
        return first
